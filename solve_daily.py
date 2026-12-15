#!/usr/bin/env python3
"""
Host orchestrator for botifler:
1. Optionally runs daily games (austins_powers & typing_race) via main.py.
2. Launches solver_worker.py inside Docker, sends each extracted exercise to `agy -p`,
   returns the structured solution, and documents any failed exercises with probable cause.
"""

import argparse
import ast
import base64
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

BASE_DIR = "/home/anomalia/botifler"
KNOWLEDGE_RULES = os.path.join(BASE_DIR, "knowledge", "rules.md")
COURSES_CFG = os.path.join(BASE_DIR, "knowledge", "courses.json")
STATE_DIR = os.path.join(BASE_DIR, "state")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
FAILED_JSON = os.path.join(STATE_DIR, "failed_exercises.json")
BLACKLIST_JSON = os.path.join(STATE_DIR, "course_blacklist.json")
CURRENT_SCREENSHOT = os.path.join(STATE_DIR, "current_exercise.png")
FAILED_MD = os.path.join(LOGS_DIR, "failed_exercises.md")

DEFAULT_MODEL = os.environ.get("AGY_MODEL", "gemini-4-hydrogen-low")


def load_json_file(path: str, default):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return default


def save_json_file(path: str, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_rules() -> str:
    if os.path.exists(KNOWLEDGE_RULES):
        with open(KNOWLEDGE_RULES, "r", encoding="utf-8") as f:
            return f.read()
    return ""


def call_agy(prompt: str, schema: dict, model: str = DEFAULT_MODEL, extra_dirs: list | None = None) -> dict:
    cmd = [
        "/home/anomalia/.local/bin/agy",
        "-p",
        prompt,
        "--model",
        model,
        "--effort",
        "low",
        "--output-format",
        "json",
        "--json-schema",
        json.dumps(schema),
    ]
    for d in extra_dirs or []:
        cmd.extend(["--add-dir", d])
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if res.returncode != 0:
        raise RuntimeError(f"agy failed ({res.returncode}): {res.stderr.strip()}")
    data = json.loads(res.stdout)
    return data.get("structured_output") or {}


def save_screenshot_if_present(ev: dict) -> str | None:
    b64 = ev.get("screenshot_b64")
    if not b64:
        return None
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(CURRENT_SCREENSHOT, "wb") as f:
        f.write(base64.b64decode(b64))
    return CURRENT_SCREENSHOT


def is_valid_python_syntax(code: str, ex: dict) -> tuple[bool, str]:
    url = ex.get("exercise_url", "").lower()
    cname = ex.get("course_name", "").lower()
    if "/python" not in url and "python" not in cname:
        return True, ""
    try:
        ast.parse(code)
        return True, ""
    except SyntaxError as e:
        return False, f"SyntaxError en código generado: {e}"


def solve_with_agy(ex: dict, rules: str, model: str) -> dict:
    theory_txt = ""
    if ex.get("theory_sheets"):
        sheets = [f"### {s['title']}\n{s['content']}" for s in ex["theory_sheets"][:4]]
        theory_txt = "\n\nFICHAS DE TEORÍA DEL CAPÍTULO:\n" + "\n\n".join(sheets)

    retry_txt = ""
    if ex.get("attempt", 0) > 0 and ex.get("previous_error"):
        retry_txt = f"\n\nINTENTO ANTERIOR FALLÓ CON ESTE ERROR:\n{ex['previous_error']}\nCorrige la solución teniendo en cuenta este error."

    screenshot_path = save_screenshot_if_present(ex)
    visual_info = ex.get("visual_info") or {}
    visual_txt = ""
    extra_dirs = None
    if screenshot_path:
        extra_dirs = [STATE_DIR]
        where = []
        if visual_info.get("in_statement"):
            where.append("enunciado")
        if visual_info.get("in_answers"):
            where.append("respuestas")
        where_txt = " y ".join(where) if where else "enunciado o respuestas"
        visual_txt = (
            f"\n\nSOPORTE VISUAL: Este ejercicio contiene imágenes o diagramas en {where_txt}. "
            f"Lee la captura en {screenshot_path} con `read_file` antes de responder."
        )

    kind = ex["kind"]
    if kind == "code":
        schema = {
            "type": "object",
            "properties": {"code": {"type": "string"}},
            "required": ["code"],
            "additionalProperties": False,
        }
        prompt = (
            f"{rules}\n\n"
            f"Curso: {ex['course_name']}\n"
            f"URL: {ex['exercise_url']}\n"
            f"Código inicial del editor:\n{ex.get('starter_code', '')}\n\n"
            f"Enunciado:\n{ex['statement']}"
            f"{theory_txt}{visual_txt}{retry_txt}"
        )
        out = call_agy(prompt, schema, model, extra_dirs=extra_dirs)
        ok_syn, syn_err = is_valid_python_syntax(out["code"], ex)
        if not ok_syn:
            return {"action": "retry", "reason": syn_err}
        return {"action": "submit", "code": out["code"]}

    if kind == "test_card":
        schema = {
            "type": "object",
            "properties": {
                "radio_ids": {"type": "array", "items": {"type": "string"}},
                "reason": {"type": "string"},
            },
            "required": ["radio_ids", "reason"],
            "additionalProperties": False,
        }
        opts_txt = "\n".join(
            f"- id={o['id']} (grupo={o.get('name', 'default')}): {o['label']}"
            + (f" [imagen: {o.get('img_alt') or o.get('img_src', 'sí')}]" if o.get("has_image") else "")
            for o in ex.get("options", [])
        )
        prompt = (
            f"{rules}\n\n"
            f"Curso: {ex['course_name']}\n"
            f"Enunciado:\n{ex['statement']}\n\n"
            f"Opciones (elige un id por cada grupo distinto):\n{opts_txt}"
            f"{theory_txt}{visual_txt}{retry_txt}"
        )
        out = call_agy(prompt, schema, model, extra_dirs=extra_dirs)
        return {"action": "submit", "radio_ids": out["radio_ids"]}

    if kind == "input_card":
        schema = {
            "type": "object",
            "properties": {"inputs": {"type": "array", "items": {"type": "string"}}},
            "required": ["inputs"],
            "additionalProperties": False,
        }
        inp_txt = "\n".join(
            f"- Campo {i+1}: id={inp['id']} name={inp['name']} placeholder={inp['placeholder']}"
            for i, inp in enumerate(ex.get("inputs", []))
        )
        prompt = (
            f"{rules}\n\n"
            f"Curso: {ex['course_name']}\n"
            f"Enunciado:\n{ex['statement']}\n\n"
            f"Campos a rellenar en orden:\n{inp_txt}"
            f"{theory_txt}{visual_txt}{retry_txt}"
        )
        out = call_agy(prompt, schema, model, extra_dirs=extra_dirs)
        return {"action": "submit", "inputs": out["inputs"]}

    return {"action": "skip", "reason": f"Tipo no soportado: {kind}"}


def update_course_blacklist(ev: dict, ts: str, max_course_failures: int) -> bool:
    """Incrementa el contador de fallos del curso y lo pone en blacklist al alcanzar el umbral."""
    cid_key = str(ev["course_id"])
    blacklist_db = load_json_file(BLACKLIST_JSON, {})
    entry = blacklist_db.get(cid_key, {
        "course_id": ev["course_id"],
        "course_name": ev["course_name"],
        "failure_count": 0,
        "blacklisted": False,
        "blacklisted_at": None,
        "last_failure_at": None,
        "recent_failures": [],
    })
    entry["course_name"] = ev["course_name"]
    entry["failure_count"] = entry.get("failure_count", 0) + 1
    entry["last_failure_at"] = ts
    recent = entry.get("recent_failures", [])
    recent.append({
        "url": ev["exercise_url"],
        "timestamp": ts,
        "error": (ev.get("error") or "")[:200],
    })
    entry["recent_failures"] = recent[-10:]

    newly_blacklisted = False
    if entry["failure_count"] >= max_course_failures and not entry.get("blacklisted"):
        entry["blacklisted"] = True
        entry["blacklisted_at"] = ts
        newly_blacklisted = True

    blacklist_db[cid_key] = entry
    save_json_file(BLACKLIST_JSON, blacklist_db)
    return newly_blacklisted


def unblock_course(target: str):
    blacklist_db = load_json_file(BLACKLIST_JSON, {})
    if not blacklist_db:
        print("[host] No hay cursos en course_blacklist.json.")
        return
    keys = list(blacklist_db.keys()) if target == "all" else [str(target)]
    for k in keys:
        if k in blacklist_db:
            blacklist_db[k]["failure_count"] = 0
            blacklist_db[k]["blacklisted"] = False
            blacklist_db[k]["blacklisted_at"] = None
            print(f"[host] Curso desbloqueado: {k} ({blacklist_db[k].get('course_name', '')})")
        else:
            print(f"[host] Curso {k} no encontrado en course_blacklist.json.")
    save_json_file(BLACKLIST_JSON, blacklist_db)


def record_failure(ev: dict, model: str, max_course_failures: int):
    os.makedirs(STATE_DIR, exist_ok=True)
    os.makedirs(LOGS_DIR, exist_ok=True)

    cause = "Desconocida"
    try:
        schema = {
            "type": "object",
            "properties": {"probable_cause": {"type": "string"}},
            "required": ["probable_cause"],
            "additionalProperties": False,
        }
        diag = call_agy(
            f"Resume en 1 frase clara la posible causa por la que falló este ejercicio de CodeLearn.\n"
            f"URL: {ev['exercise_url']}\nTipo: {ev['kind']}\n"
            f"Error: {ev.get('error', '')}\nEnunciado: {ev.get('statement', '')[:500]}",
            schema,
            model,
        )
        cause = diag.get("probable_cause", cause)
    except Exception as e:
        cause = f"Error diagnosticando: {e}"

    failed_db = load_json_file(FAILED_JSON, {})
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    failed_db[ev["exercise_url"]] = {
        "timestamp": ts,
        "course_id": ev.get("course_id"),
        "course_name": ev["course_name"],
        "kind": ev["kind"],
        "error": ev.get("error", ""),
        "probable_cause": cause,
    }
    save_json_file(FAILED_JSON, failed_db)

    newly_blacklisted = update_course_blacklist(ev, ts, max_course_failures)
    if newly_blacklisted:
        print(
            f"[host] CURSO EN BLACKLIST ({max_course_failures} fallos): "
            f"{ev['course_name']} (id={ev['course_id']}). Revisa logs/failed_exercises.md para desbloquearlo.",
            flush=True,
        )

    entry = (
        f"## {ts} — {ev['course_name']}\n"
        f"- **URL:** {ev['exercise_url']}\n"
        f"- **Tipo:** `{ev['kind']}`\n"
        f"- **Error:** {ev.get('error', '')}\n"
        f"- **Posible causa:** {cause}\n"
    )
    if newly_blacklisted:
        entry += f"- **BLACKLIST:** Curso `id={ev['course_id']}` excluido automáticamente al alcanzar {max_course_failures} fallos.\n"
    entry += "\n"
    with open(FAILED_MD, "a", encoding="utf-8") as f:
        f.write(entry)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-daily-games", action="store_true", help="No ejecutar austins_powers/typing_race")
    parser.add_argument("--max-exercises", type=int, default=10)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--unblock-course", help="Desbloquea un course_id de la blacklist (o 'all') y sale")
    args = parser.parse_args()

    os.makedirs(STATE_DIR, exist_ok=True)
    os.makedirs(LOGS_DIR, exist_ok=True)
    if not os.path.exists(FAILED_JSON):
        save_json_file(FAILED_JSON, {})
    if not os.path.exists(BLACKLIST_JSON):
        save_json_file(BLACKLIST_JSON, {})

    if args.unblock_course:
        unblock_course(args.unblock_course)
        return

    courses_cfg = load_json_file(COURSES_CFG, {})
    max_course_failures = courses_cfg.get("max_course_failures", 5)

    if not args.skip_daily_games:
        print("[host] Ejecutando tareas diarias base (main.py)...", flush=True)
        subprocess.run(
            ["docker", "compose", "run", "--rm", "bot"],
            cwd=BASE_DIR,
            check=False,
        )

    rules = load_rules()
    docker_cmd = [
        "docker", "run", "-i", "--rm",
        "--env-file", os.path.join(BASE_DIR, ".env"),
        "-v", f"{BASE_DIR}:/app/host_botifler:ro",
        "-e", "PYTHONUNBUFFERED=1",
        "--shm-size=2gb",
        "--entrypoint", "python",
        "botifler:latest",
        "-u", "/app/host_botifler/solver_worker.py",
        "--config", "/app/host_botifler/knowledge/courses.json",
        "--failed", "/app/host_botifler/state/failed_exercises.json",
        "--blacklist", "/app/host_botifler/state/course_blacklist.json",
        "--max-exercises", str(args.max_exercises),
    ]

    print("[host] Iniciando solver_worker...", flush=True)
    proc = subprocess.Popen(
        docker_cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        bufsize=1,
    )

    try:
        for line in proc.stdout:
            line = line.strip()
            if not line:
                continue
            ev = json.loads(line)
            etype = ev.get("event")

            if etype == "solve":
                print(f"[host] Resolviendo ({ev['kind']}): {ev['exercise_url']} [intento {ev['attempt']+1}]", flush=True)
                try:
                    reply = solve_with_agy(ev, rules, args.model)
                except Exception as e:
                    print(f"[host] Error llamando a agy: {e}", flush=True)
                    reply = {"action": "skip", "reason": str(e)}
                proc.stdin.write(json.dumps(reply, ensure_ascii=False) + "\n")
                proc.stdin.flush()

            elif etype == "solved":
                print(f"[host] SUPERADO: {ev['exercise_url']} ({ev.get('detail', '')})", flush=True)

            elif etype == "failed":
                print(f"[host] FALLIDO: {ev['exercise_url']} -> documentando...", flush=True)
                record_failure(ev, args.model, max_course_failures)

            elif etype == "no_more":
                print("[host] CodeLearn indicó límite diario (no-more). Fin de ejecución.", flush=True)
                break

            elif etype == "done":
                print(f"[host] Finalizado. Ejercicios resueltos hoy: {ev.get('solved_count', 0)}", flush=True)
                break
    finally:
        if proc.stdin:
            proc.stdin.close()
        proc.wait(timeout=15)


if __name__ == "__main__":
    main()
