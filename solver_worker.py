#!/usr/bin/env python3
"""
Selenium worker that runs inside the botifler Docker container.
Communicates with the host orchestrator (solve_daily.py) via JSON lines on stdout/stdin.
Debug logs go to stderr so stdout remains strictly JSONL.
"""

import argparse
import json
import os
import random
import re
import sys
import time
from shutil import which

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def log(msg: str):
    print(f"[worker] {msg}", file=sys.stderr, flush=True)


def ipc_send(payload: dict):
    print(json.dumps(payload, ensure_ascii=False), flush=True)


def ipc_recv() -> dict:
    line = sys.stdin.readline()
    if not line:
        return {"action": "abort"}
    return json.loads(line.strip())


def setup_driver() -> webdriver.Firefox:
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    system_driver = which("geckodriver") or "/usr/local/bin/geckodriver"
    service = FirefoxService(executable_path=system_driver)
    return webdriver.Firefox(service=service, options=options)


def login(driver: webdriver.Firefox):
    user = os.environ["BOT_USER"]
    password = os.environ["BOT_PASSWORD"]
    driver.get("https://fun.codelearn.es")
    wait = WebDriverWait(driver, 15)
    u = wait.until(EC.presence_of_element_located((By.ID, "pc_email")))
    p = driver.find_element(By.ID, "pc_password")
    u.clear()
    u.send_keys(user)
    p.clear()
    p.send_keys(password)
    driver.find_element(By.TAG_NAME, "button").click()
    wait.until(EC.staleness_of(u))
    time.sleep(2)
    log("Login completado.")


def is_no_more(driver: webdriver.Firefox) -> bool:
    url = driver.current_url.lower()
    if "no-more" in url or "no_more" in url:
        return True
    try:
        body_text = driver.execute_script("return (document.body.innerText || '').toLowerCase();")
        markers = [
            "no puedes hacer más ejercicios",
            "has alcanzado el límite diario",
            "vuelve mañana para seguir",
            "no-more",
        ]
        return any(m in body_text for m in markers)
    except Exception:
        return False


def extract_clean_statement(driver: webdriver.Firefox) -> str:
    return driver.execute_script("""
        function visibleText(node) {
            if (node.nodeType === Node.TEXT_NODE) return node.nodeValue;
            if (node.nodeType !== Node.ELEMENT_NODE) return "";
            if (node.id && node.id.startsWith("card_help_")) return "";
            const st = window.getComputedStyle(node);
            if (
                st.display === "none" ||
                st.visibility === "hidden" ||
                st.opacity === "0" ||
                st.fontSize === "0px" ||
                (node.offsetWidth === 0 && node.offsetHeight === 0)
            ) {
                return "";
            }
            let out = "";
            for (const ch of node.childNodes) out += visibleText(ch);
            if (["P", "DIV", "BR", "LI", "PRE", "TR", "H1", "H2", "H3", "H4"].includes(node.tagName)) {
                out += "\\n";
            }
            return out;
        }
        const el = document.querySelector(".card-statement, .statement, #statement, .page-content");
        if (!el) return "";
        return visibleText(el)
            .split("\\n")
            .map(l => l.trim())
            .filter(Boolean)
            .join("\\n");
    """)


def extract_theory_sheets(driver: webdriver.Firefox) -> list:
    return driver.execute_script("""
        const sheets = [];
        for (const el of document.querySelectorAll('[id^="card_help_"]')) {
            const titleEl = el.querySelector("h1, h2, h3, h4, .modal-title, .widget-title");
            const title = titleEl ? titleEl.innerText.trim() : el.id;
            const text = (el.textContent || "").replace(/\\s+/g, " ").trim();
            if (text) {
                sheets.push({id: el.id, title: title, content: text.slice(0, 1200)});
            }
        }
        return sheets;
    """)


def click_empezar_if_present(driver: webdriver.Firefox):
    btns = driver.find_elements(By.XPATH, "//button[contains(., 'Empezar')]")
    for b in btns:
        if b.is_displayed():
            driver.execute_script("arguments[0].click();", b)
            time.sleep(1.5)
            break


def human_type_codemirror(driver: webdriver.Firefox, code: str):
    driver.execute_script("""
        const cmEl = document.querySelector(".CodeMirror");
        if (cmEl && cmEl.CodeMirror) {
            cmEl.CodeMirror.setValue("");
            cmEl.CodeMirror.focus();
        }
    """)
    time.sleep(0.2)
    # Type in small chunks/chars via CodeMirror replaceRange to trigger change events naturally
    # without CodeMirror auto-indent corrupting Python indentation.
    for ch in code:
        driver.execute_script("""
            const cmEl = document.querySelector(".CodeMirror");
            if (cmEl && cmEl.CodeMirror) {
                const cm = cmEl.CodeMirror;
                cm.replaceRange(arguments[0], cm.getCursor());
            }
        """, ch)
        time.sleep(random.uniform(0.004, 0.014))
    driver.execute_script("""
        const cmEl = document.querySelector(".CodeMirror");
        if (cmEl && cmEl.CodeMirror) cmEl.CodeMirror.save();
    """)


def human_type_input(el, text: str):
    el.click()
    el.clear()
    for ch in text:
        el.send_keys(ch)
        time.sleep(random.uniform(0.03, 0.08))


def confirm_send_modal(driver: webdriver.Firefox):
    for b in driver.find_elements(By.CSS_SELECTOR, ".modal button, .modal a.btn"):
        if b.is_displayed():
            txt = b.text.strip().lower()
            if any(w in txt for w in ["enviar", "sí", "si", "confirm", "aceptar"]):
                driver.execute_script("arguments[0].click();", b)
                return True
    return False


def collect_feedback(driver: webdriver.Firefox) -> str:
    selectors = ".modal.in, .modal.show, .alert, .toast, #console, .output, .feedback, .result"
    parts = []
    for el in driver.find_elements(By.CSS_SELECTOR, selectors):
        if el.is_displayed():
            t = " ".join(el.text.split())
            if t and t not in parts:
                parts.append(t)
    return " | ".join(parts)[:600]


def is_success_feedback(fb: str) -> bool:
    low = (fb or "").lower()
    markers = [
        "¡ejercicio guardado!",
        "ejercicio guardado",
        "puntos obtenidos",
        "ya has completado",
        "ejercicio superado",
        "¡correcto!",
        "respuesta correcta",
    ]
    return any(m in low for m in markers)


def is_turtle_exercise(starter: str, statement: str, course_name: str) -> bool:
    if "¡a todo caparazón!" in (course_name or "").lower():
        return True
    combined = f"{starter}\n{statement}".lower()
    return any(kw in combined for kw in ["import turtle", "from turtle", "turtle."])


def inspect_visual_elements(driver: webdriver.Firefox) -> dict:
    return driver.execute_script("""
        const roots = Array.from(
            document.querySelectorAll(".card-statement, .statement, #statement, .page-content")
        );
        const scanRoots = roots.length ? roots : [document.body];
        const seen = new Set();
        let inStatement = false;
        let inAnswers = false;
        let imageCount = 0;

        for (const root of scanRoots) {
            for (const el of root.querySelectorAll("img, svg, canvas, video, picture")) {
                if (seen.has(el)) continue;
                seen.add(el);
                if (el.closest('[id^="card_help_"]')) continue;
                const st = window.getComputedStyle(el);
                if (st.display === "none" || st.visibility === "hidden" || st.opacity === "0") continue;

                const r = el.getBoundingClientRect();
                const isLoadingImg = el.tagName === "IMG" && !el.complete && Boolean(el.getAttribute("src"));
                if (!isLoadingImg && (r.width <= 24 || r.height <= 24)) continue;

                imageCount++;
                if (el.closest(".answers, .answer-container, .answer, label, [class*='answer'], [class*='option']")) {
                    inAnswers = true;
                } else {
                    inStatement = true;
                }
            }
            for (const el of root.querySelectorAll("*")) {
                if (el.closest('[id^="card_help_"]')) continue;
                const bg = window.getComputedStyle(el).backgroundImage;
                if (!bg || bg === "none" || !bg.includes("url(")) continue;
                const r = el.getBoundingClientRect();
                if (r.width <= 24 || r.height <= 24) continue;
                imageCount++;
                if (el.closest(".answers, .answer-container, .answer, label, [class*='answer'], [class*='option']")) {
                    inAnswers = true;
                } else {
                    inStatement = true;
                }
            }
        }
        return {
            has_visual: imageCount > 0,
            in_statement: inStatement,
            in_answers: inAnswers,
            image_count: imageCount
        };
    """)


def has_visual_elements(driver: webdriver.Firefox) -> bool:
    return bool(inspect_visual_elements(driver).get("has_visual"))


def is_theory_card(driver: webdriver.Firefox) -> tuple[bool, str]:
    url = driver.current_url.lower()
    theory_url_markers = ["/theory", "/card_help", "/help_card", "/explanation", "/tutorial"]
    if any(m in url for m in theory_url_markers):
        return True, "URL de ficha de teoría"

    res = driver.execute_script("""
        const hasSaveBtn = Array.from(document.querySelectorAll("#save_btn")).some(el => el.offsetParent !== null);
        const hasCm = document.querySelectorAll(".CodeMirror").length > 0;
        const hasRadios = document.querySelectorAll("input[type=radio]").length > 0;
        const pc = document.querySelector(".page-content") || document.body;
        const hasExerciseInputs = Array.from(pc.querySelectorAll("input[type=text], input[type=number]"))
            .some(i => i.id !== "opinion" && i.id !== "input-course-search" && i.offsetParent !== null);
        const hasHelpCard = document.querySelectorAll('[id^="card_help_"], .theory, .card-theory, .card-help').length > 0;
        return {hasSaveBtn, hasCm, hasRadios, hasExerciseInputs, hasHelpCard};
    """)
    if not res["hasSaveBtn"] and not res["hasCm"]:
        if res["hasHelpCard"] or (not res["hasRadios"] and not res["hasExerciseInputs"]):
            return True, "Página sin botón de envío ni editor (ficha de teoría/lectura)"
    return False, ""


def capture_exercise_screenshot_b64(driver: webdriver.Firefox) -> str:
    try:
        el = driver.find_element(By.CSS_SELECTOR, ".page-content")
        return el.screenshot_as_base64
    except Exception:
        return driver.get_screenshot_as_base64()


def detect_exercise(driver: webdriver.Firefox, unsupported_keywords: list) -> dict:
    url = driver.current_url
    if any(kw in url.lower() for kw in unsupported_keywords):
        return {"kind": "unsupported", "reason": "URL de tipo visual/bloques excluido"}

    theory_flag, theory_reason = is_theory_card(driver)
    if theory_flag:
        return {"kind": "theory_card", "reason": theory_reason}

    has_cm = len(driver.find_elements(By.CSS_SELECTOR, ".CodeMirror")) > 0
    radios = driver.find_elements(By.CSS_SELECTOR, "input[type=radio]")
    if has_cm:
        click_empezar_if_present(driver)
        starter = driver.execute_script("""
            const cmEl = document.querySelector(".CodeMirror");
            return (cmEl && cmEl.CodeMirror) ? cmEl.CodeMirror.getValue() : "";
        """)
        return {"kind": "code", "starter_code": starter}

    if radios:
        options = []
        for r in radios:
            rid = r.get_attribute("id") or ""
            rname = r.get_attribute("name") or "default"
            meta = driver.execute_script("""
                const el = arguments[0];
                const p = el.closest("label, .answer-container, .answer, li, tr") || el.closest("div");
                const lbl = p ? p.innerText.replace(/\\s+/g, " ").trim() : "";
                const media = p ? p.querySelector("img, svg, canvas") : null;
                const isImg = media && media.tagName === "IMG";
                return {
                    label: lbl,
                    has_image: Boolean(media),
                    img_alt: isImg ? (media.alt || "") : (media ? media.tagName.toLowerCase() : ""),
                    img_src: isImg ? (media.getAttribute("src") || "") : ""
                };
            """, r)
            options.append({
                "id": rid,
                "name": rname,
                "label": meta["label"],
                "has_image": meta["has_image"],
                "img_alt": meta["img_alt"],
                "img_src": meta["img_src"],
            })
        return {"kind": "test_card", "options": options}

    # Check for text/number inputs inside main content
    inputs = driver.execute_script("""
        const pc = document.querySelector(".page-content") || document.body;
        const out = [];
        for (const inp of pc.querySelectorAll("input[type=text], input[type=number]")) {
            if (inp.id === "opinion" || inp.id === "input-course-search") continue;
            if (inp.offsetParent === null) continue;
            out.push({
                id: inp.id || "",
                name: inp.name || "",
                placeholder: inp.placeholder || ""
            });
        }
        return out;
    """)
    has_canvas = len(driver.find_elements(By.CSS_SELECTOR, ".page-content canvas")) > 0
    if inputs and not has_canvas:
        return {"kind": "input_card", "inputs": inputs}

    return {"kind": "unsupported", "reason": "Tipo de ejercicio sin editor CodeMirror, test ni inputs de texto"}


def wait_for_grading(driver: webdriver.Firefox, timeout: int = 25) -> str:
    deadline = time.time() + timeout
    while time.time() < deadline:
        fb = collect_feedback(driver)
        low = fb.lower()
        if "corrección en proceso" in low or "corrigiendo" in low:
            time.sleep(1.5)
            continue
        if fb:
            return fb
        time.sleep(1.0)
    return collect_feedback(driver)


def check_completed(
    driver: webdriver.Firefox,
    chapter_url: str,
    exercise_url: str,
    initial_fb: str = "",
) -> tuple[bool, str]:
    if initial_fb and is_success_feedback(initial_fb):
        return True, initial_fb
    driver.get(chapter_url)
    time.sleep(2)
    if is_no_more(driver):
        return True, "no_more"
    new_url = driver.current_url
    if new_url != exercise_url:
        return True, f"Avanzó a {new_url}"
    driver.get(exercise_url)
    time.sleep(1.5)
    fb = collect_feedback(driver)
    if is_success_feedback(fb):
        return True, fb
    return False, fb


def submit_and_verify(
    driver: webdriver.Firefox,
    ch_url: str,
    ex_url: str,
    grading_timeout: int,
) -> tuple[bool, str, str]:
    save_btn = driver.find_element(By.ID, "save_btn")
    driver.execute_script("arguments[0].click();", save_btn)
    time.sleep(1.5)
    confirm_send_modal(driver)
    fb = wait_for_grading(driver, timeout=grading_timeout)
    ok, detail = check_completed(driver, ch_url, ex_url, initial_fb=fb)
    return ok, detail, fb


def load_blacklisted_course_ids(path: str | None) -> set[int]:
    if not path or not os.path.exists(path):
        return set()
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {
        int(cid)
        for cid, entry in data.items()
        if isinstance(entry, dict) and entry.get("blacklisted")
    }


def select_and_verify_radios(driver: webdriver.Firefox, radio_ids: list[str], options: list[dict]) -> tuple[bool, str]:
    if not radio_ids:
        return False, "No se recibió ningún radio_id"
    for rid in radio_ids:
        driver.execute_script(
            'const r = document.querySelector(\'input[type="radio"][id="\' + arguments[0] + \'"]\'); if (r) r.click();',
            str(rid),
        )
    time.sleep(0.3)
    expected_groups = {o.get("name") or "default" for o in options}
    missing = driver.execute_script("""
        const groups = arguments[0];
        const missing = [];
        for (const g of groups) {
            const sel = g === "default"
                ? 'input[type="radio"]:checked'
                : 'input[type="radio"][name="' + g + '"]:checked';
            if (!document.querySelector(sel)) missing.push(g);
        }
        return missing;
    """, list(expected_groups))
    if missing:
        return False, f"Faltan grupos de radio por marcar: {missing}"
    return True, ""


def is_already_completed(driver: webdriver.Firefox) -> bool:
    """Detecta si el ejercicio actual ya estaba completado previamente."""
    fb = collect_feedback(driver)
    if "ya has completado" in fb.lower():
        return True
    try:
        return bool(driver.execute_script("""
            const pc = document.querySelector(".page-content") || document.body;
            const txt = (pc.innerText || "").toLowerCase();
            return txt.includes("ya has completado");
        """))
    except Exception:
        return False


def resubmit_without_wait(driver: webdriver.Firefox):
    """Vuelve a enviar un ejercicio ya hecho sin esperar tiempo mínimo."""
    try:
        btns = driver.find_elements(By.ID, "save_btn")
        for b in btns:
            if b.is_displayed():
                driver.execute_script("arguments[0].click();", b)
                time.sleep(1.2)
                confirm_send_modal(driver)
                time.sleep(1.5)
                break
    except Exception as e:
        log(f"Aviso reenviando ejercicio ya completado: {e}")


def click_next_exercise(driver: webdriver.Firefox) -> bool:
    """Hace clic en 'Siguiente ejercicio' (o equivalente) y devuelve True si cambió la URL."""
    prev_url = driver.current_url
    try:
        clicked = driver.execute_script("""
            const candidates = Array.from(document.querySelectorAll("a, button"));
            for (const el of candidates) {
                if (el.offsetParent === null) continue;
                const txt = (el.innerText || el.textContent || "").trim().toLowerCase();
                if (txt.includes("siguiente ejercicio") || txt === "siguiente" || txt === "continuar") {
                    el.click();
                    return true;
                }
            }
            return false;
        """)
    except Exception:
        return False
    if not clicked:
        return False
    time.sleep(2)
    return driver.current_url != prev_url


def extract_theory_page(driver: webdriver.Firefox) -> tuple[str, str]:
    """Extrae título y contenido de una ficha de teoría para guardarlo en el lore."""
    try:
        data = driver.execute_script("""
            const pc = document.querySelector(".page-content") || document.body;
            const titleEl = pc.querySelector("h1, h2, h3, .card-title, .widget-title");
            const title = titleEl ? titleEl.innerText.trim() : document.title;
            const clone = pc.cloneNode(true);
            for (const sel of ["script", "style", "nav", ".breadcrumb", ".btn", "button"]) {
                clone.querySelectorAll(sel).forEach(n => n.remove());
            }
            const content = (clone.innerText || "").replace(/\\n{3,}/g, "\\n\\n").trim();
            return {title: title || "Ficha de teoría", content: content.slice(0, 6000)};
        """)
        return data.get("title", "Ficha de teoría"), data.get("content", "")
    except Exception:
        return "Ficha de teoría", ""


def summarize_action(kind: str, reply: dict, options: list | None = None) -> str:
    """Resume qué acción o respuesta se ha enviado en un ejercicio."""
    if kind == "code":
        code = (reply.get("code") or "").strip()
        lines = code.splitlines()
        preview = " | ".join(l.strip() for l in lines[:3] if l.strip())
        if len(lines) > 3:
            preview += f" ... ({len(lines)} líneas)"
        return f"Código enviado: {preview[:220]}"
    if kind == "test_card":
        rids = reply.get("radio_ids") or ([reply["radio_id"]] if "radio_id" in reply else [])
        opt_map = {str(o.get("id")): o.get("label", "") for o in (options or [])}
        chosen = [f"{rid} ({opt_map[str(rid)][:60]})" if str(rid) in opt_map else str(rid) for rid in rids]
        return f"Opciones seleccionadas: {', '.join(chosen)}"
    if kind == "input_card":
        vals = [str(v) for v in reply.get("inputs", [])]
        return f"Respuestas introducidas: {', '.join(vals)}"
    return f"Acción: {reply.get('action', '')}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--failed", required=True)
    parser.add_argument("--blacklist", default=None)
    parser.add_argument("--max-exercises", type=int, default=10)
    parser.add_argument("--course-limits", default=None, help="JSON dict {course_id: max_exercises}")
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    if os.path.exists(args.failed):
        with open(args.failed, "r", encoding="utf-8") as f:
            failed_urls = set(json.load(f).keys())
    else:
        failed_urls = set()

    blacklisted_cids = load_blacklisted_course_ids(args.blacklist)
    course_limits = None
    if args.course_limits:
        raw_limits = json.loads(args.course_limits)
        course_limits = {int(k): int(v) for k, v in raw_limits.items() if int(v) > 0}
        max_ex = sum(course_limits.values())
    else:
        max_ex = min(args.max_exercises, cfg.get("max_exercises_per_run", 10))
    max_retries = cfg.get("max_retries_per_exercise", 1)
    max_course_failures = cfg.get("max_course_failures", 5)
    min_code_seconds = float(cfg.get("min_code_seconds", 60))
    unsupported_kw = cfg.get("unsupported_url_keywords", [])

    driver = setup_driver()
    solved_count = 0

    try:
        login(driver)
        ipc_send({"event": "connected", "user": os.environ.get("BOT_USER", "")})

        for course in sorted(cfg["courses"], key=lambda c: c["priority"]):
            if solved_count >= max_ex:
                break

            cid = course["id"]
            cname = course["name"]
            if course_limits is not None:
                if cid not in course_limits:
                    continue
                course_target = course_limits[cid]
            else:
                course_target = max_ex
                if not course.get("enabled", True):
                    log(f"Saltando curso deshabilitado: {cname} (id={cid})")
                    continue
                if cid in blacklisted_cids:
                    log(f"Saltando curso en blacklist: {cname} (id={cid})")
                    continue

            course_solved = 0
            course_failures_in_run = 0
            driver.get(f"https://fun.codelearn.es/course/{cid}")
            time.sleep(2)
            if is_no_more(driver):
                ipc_send({"event": "no_more", "course_id": cid})
                return

            chapter_urls = driver.execute_script("""
                const out = [];
                const seen = new Set();
                for (const a of document.querySelectorAll("a[href*='/chapter/']")) {
                    if (!seen.has(a.href)) {
                        seen.add(a.href);
                        out.push(a.href);
                    }
                }
                return out;
            """)

            for ch_url in chapter_urls:
                if solved_count >= max_ex or course_solved >= course_target:
                    break
                if course_failures_in_run >= min(3, max_course_failures):
                    log(f"Circuit breaker: {course_failures_in_run} fallos seguidos en {cname}, saltando al siguiente curso.")
                    break

                driver.get(ch_url)
                time.sleep(2)

                info = None
                ex_url = None
                for _step in range(30):
                    if is_no_more(driver):
                        ipc_send({"event": "no_more", "course_id": cid, "chapter_url": ch_url})
                        return

                    cur_url = driver.current_url
                    if "/chapter/" in cur_url or "/course/" in cur_url or cur_url in failed_urls:
                        break

                    if is_already_completed(driver):
                        log(f"Ejercicio ya completado (no cuenta): {cur_url} -> reenviando sin espera y pasando al siguiente...")
                        ipc_send({
                            "event": "already_completed",
                            "course_id": cid,
                            "course_name": cname,
                            "exercise_url": cur_url,
                        })
                        resubmit_without_wait(driver)
                        if not click_next_exercise(driver):
                            break
                        continue

                    cand_info = detect_exercise(driver, unsupported_kw)
                    if cand_info["kind"] == "theory_card":
                        title, content = extract_theory_page(driver)
                        log(f"Ficha de teoría (no cuenta como ejercicio): {cur_url} -> guardando en lore...")
                        ipc_send({
                            "event": "theory_card",
                            "course_id": cid,
                            "course_name": cname,
                            "exercise_url": cur_url,
                            "title": title,
                            "content": content,
                        })
                        if not click_next_exercise(driver):
                            break
                        continue

                    info = cand_info
                    ex_url = cur_url
                    break

                if not ex_url or not info:
                    continue

                exercise_opened_at = time.monotonic()

                if info["kind"] == "unsupported":
                    log(f"Saltando no soportado: {ex_url} ({info['reason']})")
                    continue

                statement = extract_clean_statement(driver)
                if is_turtle_exercise(info.get("starter_code", ""), statement, cname):
                    log(f"Saltando ejercicio de Turtle: {ex_url}")
                    continue

                theory = extract_theory_sheets(driver)
                visual_info = inspect_visual_elements(driver)
                if any(o.get("has_image") for o in info.get("options", [])):
                    visual_info["has_visual"] = True
                    visual_info["in_answers"] = True
                screenshot_b64 = capture_exercise_screenshot_b64(driver) if visual_info["has_visual"] else None

                attempt = 0
                last_error = ""
                last_action_summary = ""
                succeeded = False

                while attempt <= max_retries:
                    solve_payload = {
                        "event": "solve",
                        "course_id": cid,
                        "course_name": cname,
                        "chapter_url": ch_url,
                        "exercise_url": ex_url,
                        "kind": info["kind"],
                        "statement": statement,
                        "theory_sheets": theory,
                        "starter_code": info.get("starter_code", ""),
                        "options": info.get("options", []),
                        "inputs": info.get("inputs", []),
                        "visual_info": visual_info,
                        "attempt": attempt,
                        "previous_error": last_error,
                    }
                    if screenshot_b64:
                        solve_payload["screenshot_b64"] = screenshot_b64
                    ipc_send(solve_payload)

                    reply = ipc_recv()
                    if reply.get("action") == "abort":
                        return
                    if reply.get("action") == "retry":
                        last_error = reply.get("reason", "Error de validación local")
                        attempt += 1
                        continue
                    if reply.get("action") == "skip":
                        last_error = reply.get("reason", "Saltado por el orquestador")
                        break

                    if info["kind"] == "code":
                        last_action_summary = summarize_action("code", reply)
                        human_type_codemirror(driver, reply["code"])
                        time.sleep(0.5)
                        exec_btns = driver.find_elements(By.ID, "execute-btn")
                        if exec_btns and exec_btns[0].is_displayed():
                            driver.execute_script("arguments[0].click();", exec_btns[0])
                            time.sleep(3)
                            exec_fb = collect_feedback(driver)
                            if any(w in exec_fb.lower() for w in ["error", "traceback", "failed", "incorrect", "fallo"]):
                                last_error = exec_fb
                                attempt += 1
                                continue

                        if min_code_seconds > 0:
                            target_elapsed = random.uniform(min_code_seconds, min_code_seconds + 6)
                            elapsed = time.monotonic() - exercise_opened_at
                            if elapsed < target_elapsed:
                                wait_s = target_elapsed - elapsed
                                log(f"Esperando {wait_s:.1f}s para cumplir el tiempo mínimo (~{int(min_code_seconds)}s) antes de enviar...")
                                time.sleep(wait_s)

                        ok, detail, fb = submit_and_verify(driver, ch_url, ex_url, grading_timeout=25)
                        if ok:
                            succeeded = True
                            solved_count += 1
                            course_solved += 1
                            course_failures_in_run = 0
                            ipc_send({
                                "event": "solved",
                                "course_id": cid,
                                "course_name": cname,
                                "kind": info["kind"],
                                "exercise_url": ex_url,
                                "statement_preview": statement[:200],
                                "action_summary": last_action_summary,
                                "attempts": attempt + 1,
                                "detail": detail,
                            })
                            if detail == "no_more":
                                ipc_send({"event": "no_more", "course_id": cid, "chapter_url": ch_url})
                                return
                            break
                        last_error = fb or detail or "No superado tras enviar"
                        attempt += 1

                    elif info["kind"] == "test_card":
                        last_action_summary = summarize_action("test_card", reply, info.get("options", []))
                        radio_ids = reply.get("radio_ids") or ([reply["radio_id"]] if "radio_id" in reply else [])
                        sel_ok, sel_err = select_and_verify_radios(driver, radio_ids, info.get("options", []))
                        if not sel_ok:
                            last_error = sel_err
                            attempt += 1
                            continue

                        ok, detail, fb = submit_and_verify(driver, ch_url, ex_url, grading_timeout=15)
                        if ok:
                            succeeded = True
                            solved_count += 1
                            course_solved += 1
                            course_failures_in_run = 0
                            ipc_send({
                                "event": "solved",
                                "course_id": cid,
                                "course_name": cname,
                                "kind": info["kind"],
                                "exercise_url": ex_url,
                                "statement_preview": statement[:200],
                                "action_summary": last_action_summary,
                                "attempts": attempt + 1,
                                "detail": detail,
                            })
                            if detail == "no_more":
                                ipc_send({"event": "no_more", "course_id": cid, "chapter_url": ch_url})
                                return
                            break
                        # No reintentar test_card tras rechazo del servidor para no perder puntos extra
                        last_error = fb or detail or "Respuesta incorrecta"
                        break

                    elif info["kind"] == "input_card":
                        last_action_summary = summarize_action("input_card", reply)
                        answers = reply.get("inputs", [])
                        input_els = driver.execute_script("""
                            const pc = document.querySelector(".page-content") || document.body;
                            return Array.from(pc.querySelectorAll("input[type=text], input[type=number]"))
                                .filter(i => i.id !== "opinion" && i.id !== "input-course-search" && i.offsetParent !== null);
                        """)
                        if len(answers) != len(input_els) or any(str(a).strip() == "" for a in answers):
                            last_error = f"Número o contenido de respuestas inválido ({len(answers)} vs {len(input_els)} campos)"
                            attempt += 1
                            continue

                        for el, val in zip(input_els, answers):
                            human_type_input(el, str(val))
                        time.sleep(0.4)
                        ok, detail, fb = submit_and_verify(driver, ch_url, ex_url, grading_timeout=15)
                        if ok:
                            succeeded = True
                            solved_count += 1
                            course_solved += 1
                            course_failures_in_run = 0
                            ipc_send({
                                "event": "solved",
                                "course_id": cid,
                                "course_name": cname,
                                "kind": info["kind"],
                                "exercise_url": ex_url,
                                "statement_preview": statement[:200],
                                "action_summary": last_action_summary,
                                "attempts": attempt + 1,
                                "detail": detail,
                            })
                            if detail == "no_more":
                                ipc_send({"event": "no_more", "course_id": cid, "chapter_url": ch_url})
                                return
                            break
                        last_error = fb or detail or "Respuesta incorrecta"
                        attempt += 1

                if not succeeded:
                    failed_urls.add(ex_url)
                    course_failures_in_run += 1
                    ipc_send({
                        "event": "failed",
                        "course_id": cid,
                        "course_name": cname,
                        "chapter_url": ch_url,
                        "exercise_url": ex_url,
                        "kind": info["kind"],
                        "attempts": attempt + 1 if info["kind"] == "test_card" else attempt,
                        "statement": statement[:1000],
                        "action_summary": last_action_summary,
                        "error": last_error,
                    })

        ipc_send({"event": "done", "solved_count": solved_count})
    except Exception as e:
        ipc_send({"event": "error", "error": str(e)})
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
