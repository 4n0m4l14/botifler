#!/usr/bin/env python3
"""
Ejecutor interactivo bajo demanda para botifler.
Permite elegir entre Austin's Powers, Typing Race y cualquiera de las aventuras
configuradas, indicar cuántos hacer de cada uno, avisa si termina prematuramente
y genera un informe detallado con los ejercicios realizados y qué se hizo en ellos.
"""

import json
import os
import subprocess
import sys
from datetime import datetime, timezone

import solve_daily

BASE_DIR = solve_daily.BASE_DIR
COURSES_CFG = solve_daily.COURSES_CFG
BLACKLIST_JSON = solve_daily.BLACKLIST_JSON
REPORTS_DIR = os.path.join(solve_daily.LOGS_DIR, "reports")


def load_courses() -> list[dict]:
    cfg = solve_daily.load_json_file(COURSES_CFG, {})
    return sorted(cfg.get("courses", []), key=lambda c: c.get("priority", 999))


def ask_positive_int(prompt: str, default: int = 1) -> int:
    while True:
        raw = input(f"{prompt} [{default}]: ").strip()
        if not raw:
            return default
        try:
            val = int(raw)
            if val > 0:
                return val
            print("Por favor, introduce un número mayor que 0.")
        except ValueError:
            print("Entrada no válida. Introduce un número entero.")


def run_games(austins_runs: int, typing_runs: int) -> dict:
    """Ejecuta Austin's Powers y/o Typing Race en Docker usando main.py del host."""
    docker_cmd = [
        "docker", "run", "--rm",
        "--env-file", os.path.join(BASE_DIR, ".env"),
        "-v", f"{BASE_DIR}:/app/host_botifler:ro",
        "-e", "PYTHONUNBUFFERED=1",
        "--shm-size=2gb",
        "--entrypoint", "python",
        "botifler:latest",
        "-u", "/app/host_botifler/main.py",
        "--austins-runs", str(austins_runs),
        "--typing-runs", str(typing_runs),
    ]
    solve_daily.log_activity(
        "INTERACTIVO",
        f"Iniciando juegos bajo demanda (Austins={austins_runs}, Typing={typing_runs})",
    )
    proc = subprocess.Popen(
        docker_cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    report = {
        "austins_requested": austins_runs,
        "austins_completed": 0,
        "typing_requested": typing_runs,
        "typing_completed": 0,
        "premature": False,
        "error": None,
    }
    try:
        for line in proc.stdout:
            clean = line.rstrip("\n")
            if clean.startswith("__BOTIFLER_GAMES_REPORT__:"):
                payload = clean.split(":", 1)[1]
                report = json.loads(payload)
            else:
                print(clean, flush=True)
    finally:
        rc = proc.wait()
        if rc != 0 and not report.get("premature"):
            report["premature"] = True
            report["error"] = f"El contenedor de juegos salió con código {rc}"

    solve_daily.log_activity(
        "INTERACTIVO",
        f"Juegos finalizados: Austins {report['austins_completed']}/{austins_runs}, "
        f"Typing {report['typing_completed']}/{typing_runs}",
    )
    return report


def evaluate_premature(
    games_report: dict | None,
    solver_stats: dict | None,
    requested_exercises: int,
    interrupted: bool,
) -> tuple[bool, list[str]]:
    reasons = []
    if interrupted:
        reasons.append("Ejecución interrumpida manualmente por el usuario.")
    if games_report:
        if games_report.get("premature"):
            reasons.append(games_report.get("error") or "Los minijuegos terminaron prematuramente.")
        if games_report["austins_completed"] < games_report["austins_requested"]:
            reasons.append(
                f"Austin's Powers completó {games_report['austins_completed']} de "
                f"{games_report['austins_requested']} partidas solicitadas."
            )
        if games_report["typing_completed"] < games_report["typing_requested"]:
            reasons.append(
                f"Typing Race completó {games_report['typing_completed']} de "
                f"{games_report['typing_requested']} partidas solicitadas."
            )
    if solver_stats:
        end_reason = solver_stats.get("end_reason", "unknown")
        if end_reason == "no_more":
            reasons.append("CodeLearn indicó límite diario alcanzado (no-more).")
        elif end_reason != "done":
            reasons.append(f"El resolvedor de ejercicios terminó con estado: {end_reason}.")
        solved = solver_stats.get("solved", 0)
        if requested_exercises > 0 and solved < requested_exercises:
            reasons.append(
                f"Solo se completaron {solved} de {requested_exercises} ejercicios solicitados "
                f"(por límite diario, falta de ejercicios disponibles o fallos)."
            )
    return (len(reasons) > 0), reasons


def generate_report(
    started_at: str,
    games_report: dict | None,
    solver_stats: dict | None,
    course_limits: dict[int, int],
    course_names: dict[int, str],
    premature: bool,
    reasons: list[str],
) -> str:
    os.makedirs(REPORTS_DIR, exist_ok=True)
    ts_file = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report_path = os.path.join(REPORTS_DIR, f"report_{ts_file}.md")
    finished_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    lines = [
        f"# Informe de ejecución bajo demanda — Botifler",
        f"- **Inicio:** {started_at}",
        f"- **Fin:** {finished_at}",
        f"- **Estado:** {'TERMINACIÓN PREMATURA' if premature else 'COMPLETADO CON ÉXITO'}",
        "",
    ]

    if premature and reasons:
        lines.append("## Motivos de terminación prematura")
        for r in reasons:
            lines.append(f"- {r}")
        lines.append("")

    if games_report:
        lines.append("## Minijuegos diarios")
        if games_report["austins_requested"] > 0:
            lines.append(
                f"- **Austin's Powers:** {games_report['austins_completed']}/"
                f"{games_report['austins_requested']} partidas completadas"
            )
        if games_report["typing_requested"] > 0:
            lines.append(
                f"- **Typing Race:** {games_report['typing_completed']}/"
                f"{games_report['typing_requested']} partidas completadas (10 rondas por partida)"
            )
        lines.append("")

    if course_limits:
        lines.append("## Aventuras solicitadas")
        for cid, qty in course_limits.items():
            lines.append(f"- **{course_names.get(cid, f'Curso {cid}')}** (`id={cid}`): {qty} ejercicios solicitados")
        lines.append("")

    if solver_stats is not None:
        exercises = solver_stats.get("exercises", [])
        lines.append(
            f"## Ejercicios realizados ({solver_stats.get('solved', 0)} completados, "
            f"{solver_stats.get('failed', 0)} fallidos)"
        )
        if not exercises:
            lines.append("- No se llegó a intentar ningún ejercicio.")
        else:
            for idx, ex in enumerate(exercises, 1):
                status_txt = "COMPLETADO" if ex["status"] == "completed" else "FALLIDO"
                lines.append(f"### {idx}. [{status_txt}] {ex.get('course_name', '')}")
                lines.append(f"- **URL:** {ex.get('exercise_url', '')}")
                lines.append(f"- **Tipo:** `{ex.get('kind', '')}` | **Intentos:** {ex.get('attempts', 1)}")
                if ex.get("statement_preview"):
                    preview = ex["statement_preview"].replace("\n", " ").strip()
                    lines.append(f"- **Enunciado:** {preview}")
                if ex.get("action_summary"):
                    lines.append(f"- **Qué se hizo:** {ex['action_summary']}")
                if ex.get("detail"):
                    lines.append(f"- **Resultado:** {ex['detail']}")
                if ex.get("error"):
                    lines.append(f"- **Error:** {ex['error']}")
                lines.append("")

    content = "\n".join(lines)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(content)
    return report_path


def main():
    courses = load_courses()
    blacklist_db = solve_daily.load_json_file(BLACKLIST_JSON, {})
    course_names = {c["id"]: c["name"] for c in courses}

    print("================================================================")
    print("  BOTIFLER - EJECUCIÓN BAJO DEMANDA")
    print("================================================================")
    print("¿Qué tipo de ejercicios quieres hacer? (puedes elegir varios separados por coma, ej: A, T, 1, 3)")
    print("  [A] Austin's Powers (sumas)")
    print("  [T] Typing Race (mecanografía, 10 rondas por partida)")
    print("\nAventuras / Temarios disponibles:")
    for idx, c in enumerate(courses, 1):
        flags = []
        if not c.get("enabled", True):
            flags.append("deshabilitado por defecto")
        if blacklist_db.get(str(c["id"]), {}).get("blacklisted"):
            flags.append("en blacklist")
        flag_txt = f"  [{', '.join(flags)}]" if flags else ""
        print(f"  [{idx}] {c['name']} (id={c['id']}){flag_txt}")
    print("  [Q] Salir")

    raw_sel = input("\nSelección: ").strip()
    if not raw_sel or raw_sel.upper() == "Q":
        print("Saliendo sin ejecutar nada.")
        return

    tokens = [t.strip().upper() for t in raw_sel.replace(" ", ",").split(",") if t.strip()]
    austins_runs = 0
    typing_runs = 0
    course_limits: dict[int, int] = {}

    for tok in tokens:
        if tok == "A":
            austins_runs = ask_positive_int("¿Cuántas partidas de Austin's Powers quieres hacer?", default=1)
        elif tok == "T":
            typing_runs = ask_positive_int("¿Cuántas partidas de Typing Race quieres hacer?", default=1)
        elif tok.isdigit() and 1 <= int(tok) <= len(courses):
            course = courses[int(tok) - 1]
            qty = ask_positive_int(f'¿Cuántos ejercicios de "{course["name"]}" quieres hacer?', default=3)
            course_limits[course["id"]] = course_limits.get(course["id"], 0) + qty
        else:
            print(f"[!] Opción ignorada por no ser válida: {tok}")

    if austins_runs == 0 and typing_runs == 0 and not course_limits:
        print("No se seleccionó ninguna tarea válida. Saliendo.")
        return

    started_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    games_report = None
    solver_stats = None
    interrupted = False
    requested_exercises = sum(course_limits.values())

    try:
        if austins_runs > 0 or typing_runs > 0:
            print("\n[*] Ejecutando minijuegos seleccionados...")
            games_report = run_games(austins_runs, typing_runs)

        if course_limits:
            print("\n[*] Ejecutando resolvedor de aventuras seleccionadas...")
            solver_stats = solve_daily.run_solver(
                max_exercises=requested_exercises,
                course_limits=course_limits,
            )
    except KeyboardInterrupt:
        interrupted = True
        print("\n[!] Ejecución interrumpida por el usuario (Ctrl+C).")

    premature, reasons = evaluate_premature(games_report, solver_stats, requested_exercises, interrupted)
    report_path = generate_report(
        started_at=started_at,
        games_report=games_report,
        solver_stats=solver_stats,
        course_limits=course_limits,
        course_names=course_names,
        premature=premature,
        reasons=reasons,
    )

    print("\n================================================================")
    if premature:
        print("  AVISO: LA EJECUCIÓN TERMINÓ PREMATURAMENTE")
        for r in reasons:
            print(f"   - {r}")
    else:
        print("  EJECUCIÓN COMPLETADA SEGÚN LO SOLICITADO")
    print(f"  Informe generado en: {report_path}")
    print("================================================================")


if __name__ == "__main__":
    main()
