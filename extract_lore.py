#!/usr/bin/env python3
"""
Extrae todas las fichas de teoría desbloqueadas hasta la fecha desde la sección
general (/theory) de CodeLearn para las aventuras que el bot puede hacer
(habilitadas y no en blacklist) y las guarda en knowledge/lore/.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time

import solve_daily

BASE_DIR = solve_daily.BASE_DIR
COURSES_CFG = solve_daily.COURSES_CFG
BLACKLIST_JSON = solve_daily.BLACKLIST_JSON


def run_worker():
    from shutil import which
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.firefox.options import Options
    from selenium.webdriver.firefox.service import Service as FirefoxService
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait

    with open("/app/host_botifler/knowledge/courses.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)

    blacklist_path = "/app/host_botifler/state/course_blacklist.json"
    blacklisted = set()
    if os.path.exists(blacklist_path):
        with open(blacklist_path, "r", encoding="utf-8") as f:
            bdata = json.load(f)
        blacklisted = {
            int(cid) for cid, entry in bdata.items()
            if isinstance(entry, dict) and entry.get("blacklisted")
        }

    active_courses = [
        c for c in sorted(cfg.get("courses", []), key=lambda x: x.get("priority", 999))
        if c.get("enabled", True) and c["id"] not in blacklisted
    ]

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    system_driver = which("geckodriver") or "/usr/local/bin/geckodriver"
    driver = webdriver.Firefox(service=FirefoxService(executable_path=system_driver), options=options)

    try:
        driver.get("https://fun.codelearn.es")
        wait = WebDriverWait(driver, 15)
        u = wait.until(EC.presence_of_element_located((By.ID, "pc_email")))
        p = driver.find_element(By.ID, "pc_password")
        u.send_keys(os.environ["BOT_USER"])
        p.send_keys(os.environ["BOT_PASSWORD"])
        driver.find_element(By.TAG_NAME, "button").click()
        wait.until(EC.staleness_of(u))
        time.sleep(2)

        driver.get("https://fun.codelearn.es/theory")
        time.sleep(2)

        for course in active_courses:
            cid = course["id"]
            cname = course["name"]
            exists = driver.execute_script(f"return Boolean(document.querySelector('#course_{cid}'));")
            if not exists:
                print(f"[lore] Curso {cid} ({cname}) no aparece en /theory", file=sys.stderr, flush=True)
                continue

            # Expandir curso para cargar sus fichas desbloqueadas
            driver.execute_script(f"""
                const btn = document.querySelector('#course_{cid} a[data-action="collapse"]');
                if (btn) btn.click();
            """)

            # Esperar a que desaparezca el spinner de carga
            for _ in range(16):
                loading = driver.execute_script(f"""
                    const cc = document.querySelector('#course_content_{cid}');
                    return cc ? Boolean(cc.querySelector('.icon-spinner')) : true;
                """)
                if not loading:
                    break
                time.sleep(0.3)

            card_titles = driver.execute_script(f"""
                const cc = document.querySelector('#course_content_{cid}');
                if (!cc) return [];
                return Array.from(cc.querySelectorAll('a[href*="#content_div"]'))
                    .map(a => (a.innerText || '').trim());
            """)

            print(f"[lore] {cname} (id={cid}): {len(card_titles)} fichas desbloqueadas", file=sys.stderr, flush=True)
            prev_text = driver.execute_script("const d = document.querySelector('#content_div'); return d ? d.innerText : '';")

            for idx, title in enumerate(card_titles):
                driver.execute_script(f"""
                    const links = document.querySelectorAll('#course_content_{cid} a[href*="#content_div"]');
                    if (links[{idx}]) links[{idx}].click();
                """)

                content = ""
                for _ in range(15):
                    cur = driver.execute_script("const d = document.querySelector('#content_div'); return d ? d.innerText : '';")
                    if cur and cur != prev_text:
                        content = cur
                        break
                    time.sleep(0.25)
                if not content:
                    content = driver.execute_script("const d = document.querySelector('#content_div'); return d ? d.innerText : '';")
                prev_text = content

                slug_t = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")[:60]
                payload = {
                    "course_id": cid,
                    "course_name": cname,
                    "title": title or f"Ficha {idx+1}",
                    "exercise_url": f"https://fun.codelearn.es/theory#course_{cid}_{slug_t}",
                    "content": content.strip(),
                }
                print(json.dumps(payload, ensure_ascii=False), flush=True)
    finally:
        driver.quit()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", action="store_true", help="Uso interno dentro de Docker")
    args = parser.parse_args()

    if args.worker:
        run_worker()
        return

    docker_cmd = [
        "docker", "run", "--rm",
        "--env-file", os.path.join(BASE_DIR, ".env"),
        "-v", f"{BASE_DIR}:/app/host_botifler:ro",
        "-e", "PYTHONUNBUFFERED=1",
        "--shm-size=2gb",
        "--entrypoint", "python",
        "botifler:latest",
        "-u", "/app/host_botifler/extract_lore.py",
        "--worker",
    ]
    print("[*] Extrayendo fichas de teoría desbloqueadas desde /theory...", flush=True)
    proc = subprocess.Popen(docker_cmd, stdout=subprocess.PIPE, text=True, bufsize=1)

    total_cards = 0
    courses_seen = set()
    for line in proc.stdout:
        line = line.strip()
        if not line:
            continue
        ev = json.loads(line)
        solve_daily.save_theory_to_lore(ev)
        total_cards += 1
        courses_seen.add(ev["course_name"])

    rc = proc.wait()
    if rc != 0:
        print(f"[!] El extractor salió con código {rc}", file=sys.stderr)
        sys.exit(rc)

    print(f"[*] Extracción completada: {total_cards} fichas de {len(courses_seen)} aventuras guardadas en {solve_daily.LORE_DIR}")


if __name__ == "__main__":
    main()
