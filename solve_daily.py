#!/usr/bin/env python3
"""
Host orchestrator for botifler:
1. Optionally runs daily games (austins_powers & typing_race) via main.py.
2. Launches solver_worker.py inside Docker, sends each extracted exercise to `agy -p`,
   returns the structured solution, and documents any failed exercises with probable cause.
"""

import argparse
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
FAILED_MD = os.path.join(LOGS_DIR, "failed_exercises.md")

DEFAULT_MODEL = os.environ.get("AGY_MODEL", "gemini-4-hydrogen-low")


def load_rules() -> str:
    if os.path.exists(KNOWLEDGE_RULES):
        with open(KNOWLEDGE_RULES, "r", encoding="utf-8") as f:
            return f.read()
    return ""


def call_agy(prompt: str, schema: dict, model: str = DEFAULT_MODEL) -> dict:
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
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if res.returncode != 0:
        raise RuntimeError(f"agy failed ({res.returncode}): {res.stderr.strip()}")
    data = json.loads(res.stdout)
    return data.get("structured_output") or {}


def solve_with_agy(ex: dict, rules: str, model: str) -> dict:
    theory_txt = ""
    if ex.get("theory_sheets"):
        sheets = [f"### {s['title']}\n{s['content']}" for s in ex["theory_sheets"][:4]]
        theory_txt = "\n\nFICHAS DE TEORÍA DEL CAPÍTULO:\n" + "\n\n".join(sheets)

    retry_txt = ""
    if ex.get("attempt", 0) > 0 and ex.get("previous_error"):
        retry_txt = f"\n\nINTENTO ANTERIOR FALLÓ CON ESTE ERROR:\n{ex['previous_error']}\nCorrige la solución teniendo en cuenta este error."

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
            f"{theory_txt}{retry_txt}"
        )
        out = call_agy(prompt, schema, model)
        return {"action": "submit", "code": out["code"]}

    if kind == "test_card":
        schema = {
            "type": "object",
            "properties": {"radio_id": {"type": "string"}, "reason": {"type": "string"}},
            "required": ["radio_id", "reason"],
            "additionalProperties": False,
        }
        opts_txt = "\n".join(f"- id={o['id']}: {o['label']}" for o in ex.get("options", []))
        prompt = (
            f"{rules}\n\n"
            f"Curso: {ex['course_name']}\n"
            f"Enunciado:\n{ex['statement']}\n\n"
            f"Opciones:\n{opts_txt}"
            f"{theory_txt}{retry_txt}"
        )
        out = call_agy(prompt, schema, model)
        return {"action": "submit", "radio_id": out["radio_id"]}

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
            f"{theory_txt}{retry_txt}"
        )
        out = call_agy(prompt, schema, model)
        return {"action": "submit", "inputs": out["inputs"]}

    return {"action": "skip", "reason": f"Tipo no soportado: {kind}"}


def record_failure(ev: dict, model: str):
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

    failed_db = {}
    if os.path.exists(FAILED_JSON):
        with open(FAILED_JSON, "r", encoding="utf-8") as f:
            failed_db = json.load(f)

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    failed_db[ev["exercise_url"]] = {
        "timestamp": ts,
        "course_name": ev["course_name"],
        "kind": ev["kind"],
        "error": ev.get("error", ""),
        "probable_cause": cause,
    }
    with open(FAILED_JSON, "w", encoding="utf-8") as f:
        json.dump(failed_db, f, ensure_ascii=False, indent=2)

    entry = (
        f"## {ts} — {ev['course_name']}\n"
        f"- **URL:** {ev['exercise_url']}\n"
        f"- **Tipo:** `{ev['kind']}`\n"
        f"- **Error:** {ev.get('error', '')}\n"
        f"- **Posible causa:** {cause}\n\n"
    )
    with open(FAILED_MD, "a", encoding="utf-8") as f:
        f.write(entry)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-daily-games", action="store_true", help="No ejecutar austins_powers/typing_race")
    parser.add_argument("--max-exercises", type=int, default=10)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    args = parser.parse_args()

    os.makedirs(STATE_DIR, exist_ok=True)
    os.makedirs(LOGS_DIR, exist_ok=True)
    if not os.path.exists(FAILED_JSON):
        with open(FAILED_JSON, "w", encoding="utf-8") as f:
            json.dump({}, f)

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
                record_failure(ev, args.model)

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
