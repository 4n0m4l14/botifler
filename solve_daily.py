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
import re
import subprocess
import sys
from datetime import datetime, timezone

BASE_DIR = "/home/anomalia/botifler"
KNOWLEDGE_RULES = os.path.join(BASE_DIR, "knowledge", "rules.md")
LORE_DIR = os.path.join(BASE_DIR, "knowledge", "lore")
COURSES_CFG = os.path.join(BASE_DIR, "knowledge", "courses.json")
STATE_DIR = os.path.join(BASE_DIR, "state")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
FAILED_JSON = os.path.join(STATE_DIR, "failed_exercises.json")
BLACKLIST_JSON = os.path.join(STATE_DIR, "course_blacklist.json")
CURRENT_SCREENSHOT = os.path.join(STATE_DIR, "current_exercise.png")
FAILED_MD = os.path.join(LOGS_DIR, "failed_exercises.md")
ACTIVITY_LOG = os.path.join(LOGS_DIR, "activity.log")
HISTORY_JSONL = os.path.join(LOGS_DIR, "history.jsonl")

DEFAULT_MODEL = os.environ.get("AGY_MODEL", "gemini-4-hydrogen-low")


def utc_now_str() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def utc_iso_str() -> str:
    return datetime.now(timezone.utc).isoformat()


def log_activity(tag: str, message: str):
    """Escribe una línea con timestamp en logs/activity.log."""
    os.makedirs(LOGS_DIR, exist_ok=True)
    with open(ACTIVITY_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{utc_now_str()}] [{tag}] {message}\n")


def append_history(record: dict):
    """Añade un registro JSON estructurado en logs/history.jsonl."""
    os.makedirs(LOGS_DIR, exist_ok=True)
    with open(HISTORY_JSONL, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def save_theory_to_lore(ev: dict) -> str:
    """Guarda una ficha de teoría en knowledge/lore/ sin duplicar URLs ya registradas."""
    os.makedirs(LORE_DIR, exist_ok=True)
    cid = ev.get("course_id", "unknown")
    cname = ev.get("course_name", f"curso_{cid}")
    slug = re.sub(r"[^a-z0-9]+", "_", cname.lower()).strip("_")[:50]
    lore_path = os.path.join(LORE_DIR, f"{cid}_{slug}.md")

    url = ev.get("exercise_url", "")
    title = ev.get("title") or "Ficha de teoría"
    content = (ev.get("content") or "").strip()

    if os.path.exists(lore_path):
        with open(lore_path, "r", encoding="utf-8") as f:
            existing = f.read()
        if url and url in existing:
            return lore_path
    else:
        with open(lore_path, "w", encoding="utf-8") as f:
            f.write(f"# Lore de la aventura: {cname} (id={cid})\n\n")

    entry = f"## {title}\n- **URL:** {url}\n- **Guardado:** {utc_now_str()}\n\n{content}\n\n---\n\n"
    with open(lore_path, "a", encoding="utf-8") as f:
        f.write(entry)
    return lore_path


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
    res = subprocess.run(
        cmd,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=90,
        start_new_session=True,
    )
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


def run_solver(
    max_exercises: int = 10,
    model: str = DEFAULT_MODEL,
    course_limits: dict[int, int] | None = None,
) -> dict:
    """Ejecuta solver_worker en Docker, orquesta con agy y devuelve el resumen de la sesión."""
    os.makedirs(STATE_DIR, exist_ok=True)
    os.makedirs(LOGS_DIR, exist_ok=True)
    if not os.path.exists(FAILED_JSON):
        save_json_file(FAILED_JSON, {})
    if not os.path.exists(BLACKLIST_JSON):
        save_json_file(BLACKLIST_JSON, {})

    courses_cfg = load_json_file(COURSES_CFG, {})
    max_course_failures = courses_cfg.get("max_course_failures", 5)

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
        "--max-exercises", str(max_exercises),
    ]
    if course_limits:
        docker_cmd.extend(["--course-limits", json.dumps({str(k): int(v) for k, v in course_limits.items()})])

    print("[host] Iniciando solver_worker...", flush=True)
    session_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    session_stats = {
        "session_id": session_id,
        "solved": 0,
        "failed": 0,
        "connected_at": None,
        "end_reason": "interrupted",
        "exercises": [],
    }
    log_activity("INICIO", f"Iniciando solver_worker (sesión {session_id}, max_exercises={max_exercises})")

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

            if etype == "connected":
                session_stats["connected_at"] = utc_iso_str()
                user = ev.get("user") or "desconocido"
                print(f"[host] Conectado a CodeLearn ({user})", flush=True)
                log_activity("CONEXIÓN", f"Conectado a CodeLearn (usuario: {user})")
                append_history({
                    "type": "connected",
                    "session_id": session_id,
                    "timestamp": session_stats["connected_at"],
                    "user": user,
                })

            elif etype == "already_completed":
                cname = ev.get("course_name", "")
                print(
                    f"[host] YA COMPLETADO (no cuenta) [{cname}]: {ev['exercise_url']} -> reenviado y avanzando",
                    flush=True,
                )
                log_activity(
                    "YA_COMPLETADO",
                    f'Aventura: "{cname}" | Ejercicio: {ev["exercise_url"]} | Reenviado sin espera (no cuenta como intento)',
                )

            elif etype == "theory_card":
                cname = ev.get("course_name", "")
                lore_path = save_theory_to_lore(ev)
                print(
                    f"[host] TEORÍA (no cuenta) [{cname}]: {ev['exercise_url']} -> guardada en {lore_path}",
                    flush=True,
                )
                log_activity(
                    "TEORÍA",
                    f'Aventura: "{cname}" | Ficha: {ev["exercise_url"]} | Guardada en lore: {lore_path}',
                )

            elif etype == "solve":
                cname = ev.get("course_name", "")
                print(
                    f"[host] Resolviendo ({ev['kind']}) [{cname}]: {ev['exercise_url']} [intento {ev['attempt']+1}]",
                    flush=True,
                )
                log_activity(
                    "INTENTO",
                    f'Aventura: "{cname}" | Ejercicio: {ev["exercise_url"]} | Tipo: {ev["kind"]} | Intento: {ev["attempt"]+1}',
                )
                try:
                    reply = solve_with_agy(ev, rules, model)
                except Exception as e:
                    print(f"[host] Error llamando a agy: {e}", flush=True)
                    reply = {"action": "skip", "reason": str(e)}
                proc.stdin.write(json.dumps(reply, ensure_ascii=False) + "\n")
                proc.stdin.flush()

            elif etype == "solved":
                session_stats["solved"] += 1
                cname = ev.get("course_name", "")
                attempts = ev.get("attempts", 1)
                print(f"[host] SUPERADO [{cname}]: {ev['exercise_url']} ({ev.get('detail', '')})", flush=True)
                log_activity(
                    "COMPLETADO",
                    f'Aventura: "{cname}" | Ejercicio: {ev["exercise_url"]} | Tipo: {ev.get("kind", "")} | Intentos: {attempts}',
                )
                ex_rec = {
                    "status": "completed",
                    "course_id": ev.get("course_id"),
                    "course_name": cname,
                    "exercise_url": ev["exercise_url"],
                    "kind": ev.get("kind", ""),
                    "attempts": attempts,
                    "statement_preview": ev.get("statement_preview", ""),
                    "action_summary": ev.get("action_summary", ""),
                    "detail": ev.get("detail", ""),
                }
                session_stats["exercises"].append(ex_rec)
                append_history({
                    "type": "exercise",
                    "session_id": session_id,
                    "timestamp": utc_iso_str(),
                    **ex_rec,
                })

            elif etype == "failed":
                session_stats["failed"] += 1
                cname = ev.get("course_name", "")
                attempts = ev.get("attempts", 1)
                err_short = (ev.get("error") or "").replace("\n", " ")[:200]
                print(f"[host] FALLIDO [{cname}]: {ev['exercise_url']} -> documentando...", flush=True)
                log_activity(
                    "FALLIDO",
                    f'Aventura: "{cname}" | Ejercicio: {ev["exercise_url"]} | Tipo: {ev.get("kind", "")} | Intentos: {attempts} | Error: {err_short}',
                )
                ex_rec = {
                    "status": "failed",
                    "course_id": ev.get("course_id"),
                    "course_name": cname,
                    "exercise_url": ev["exercise_url"],
                    "kind": ev.get("kind", ""),
                    "attempts": attempts,
                    "statement_preview": (ev.get("statement") or "")[:200],
                    "action_summary": ev.get("action_summary", ""),
                    "error": err_short,
                }
                session_stats["exercises"].append(ex_rec)
                append_history({
                    "type": "exercise",
                    "session_id": session_id,
                    "timestamp": utc_iso_str(),
                    **ex_rec,
                })
                record_failure(ev, model, max_course_failures)

            elif etype == "error":
                session_stats["end_reason"] = f"error: {ev.get('error', '')}"
                print(f"[host] ERROR en worker: {ev.get('error', '')}", flush=True)
                log_activity("ERROR", ev.get("error", "Error desconocido en worker"))

            elif etype == "no_more":
                session_stats["end_reason"] = "no_more"
                print("[host] CodeLearn indicó límite diario (no-more). Fin de ejecución.", flush=True)
                log_activity("LÍMITE", "CodeLearn indicó límite diario (no-more).")
                break

            elif etype == "done":
                session_stats["end_reason"] = "done"
                print(f"[host] Finalizado. Ejercicios resueltos hoy: {ev.get('solved_count', 0)}", flush=True)
                break
    finally:
        if proc.stdin:
            proc.stdin.close()
        proc.wait(timeout=15)
        log_activity(
            "FIN",
            f"Sesión {session_id} finalizada ({session_stats['end_reason']}). "
            f"Completados: {session_stats['solved']} | Fallidos: {session_stats['failed']}",
        )
        append_history({
            "type": "session_end",
            "session_id": session_id,
            "timestamp": utc_iso_str(),
            "connected_at": session_stats["connected_at"],
            "solved_count": session_stats["solved"],
            "failed_count": session_stats["failed"],
            "end_reason": session_stats["end_reason"],
        })
    return session_stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-daily-games", action="store_true", help="No ejecutar austins_powers/typing_race")
    parser.add_argument("--max-exercises", type=int, default=10)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--course-limits", default=None, help="JSON dict {course_id: max_exercises}")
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

    if not args.skip_daily_games:
        print("[host] Ejecutando tareas diarias base (main.py)...", flush=True)
        subprocess.run(
            ["docker", "compose", "run", "--rm", "bot"],
            cwd=BASE_DIR,
            check=False,
        )

    parsed_limits = None
    if args.course_limits:
        parsed_limits = {int(k): int(v) for k, v in json.loads(args.course_limits).items()}

    run_solver(
        max_exercises=args.max_exercises,
        model=args.model,
        course_limits=parsed_limits,
    )


if __name__ == "__main__":
    main()
