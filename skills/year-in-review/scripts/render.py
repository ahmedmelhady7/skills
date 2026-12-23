#!/usr/bin/env python3
"""Turn recap.json into a story page and one 1080x1920 PNG per card.

    python3 render.py work/recap.json --out year-in-review-2026

Writes index.html (self-contained, opens offline), 01-<scene>.png and so on, and
overview.png with every card on one sheet. Needs Chrome, Chromium, Edge or Brave;
set CHROME to its path if it is not found.
"""
import argparse
import base64
import concurrent.futures
import glob
import json
import math
import os
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
SCENE_DATA = {
    "sunburst": ["days"], "dots": ["inner", "outer"], "towers": ["values"], "slabs": ["items"],
    "clock": ["hours"], "rings": ["n"], "tally": ["n"], "sparks": ["groups"], "arches": ["values"],
    "summary": ["stats", "days"],
}


def find_browser():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser"]
    paths = [os.environ.get("CHROME"), *map(shutil.which, names),
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
             "/opt/pw-browsers/chromium",
             *glob.glob(os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"))]
    for path in paths:
        if path and os.path.isfile(path):
            return path
    sys.exit("No Chrome-based browser found. Install one or set CHROME to its path. index.html is ready either way.")


def check(recap):
    for key in ("name", "year", "cards"):
        if key not in recap:
            sys.exit(f"recap.json needs {key!r}")
    for i, card in enumerate(recap["cards"], 1):
        scene = card.get("scene")
        if scene not in SCENE_DATA:
            sys.exit(f"Card {i}: unknown scene {scene!r}. Use one of: {', '.join(SCENE_DATA)}")
        missing = [k for k in SCENE_DATA[scene] if k not in card.get("data", {})]
        if missing or not card.get("headline") or not card.get("source"):
            sys.exit(f"Card {i} ({scene}): needs headline, source and data.{', data.'.join(missing or SCENE_DATA[scene])}")


def shoot(browser, url, target, width, height):
    with tempfile.TemporaryDirectory() as profile:  # a fresh profile lets browsers run side by side
        subprocess.run([browser, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--disable-background-networking", "--disable-component-update",
                        "--force-device-scale-factor=1", "--allow-file-access-from-files",
                        f"--user-data-dir={profile}", f"--window-size={width},{height}",
                        "--virtual-time-budget=3000", f"--screenshot={target}", url],
                       capture_output=True, timeout=60)
    if not target.exists():
        sys.exit(f"The browser did not write {target}")
    size = struct.unpack(">II", target.read_bytes()[16:24])
    if size != (width, height):
        print(f"warning: {target.name} is {size[0]}x{size[1]}, expected {width}x{height}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recap")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    recap = json.loads(pathlib.Path(args.recap).read_text())
    check(recap)
    out = pathlib.Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    font = base64.b64encode((ASSETS / "anybody.woff2").read_bytes()).decode()
    # "</" would end the script element early if a title contained it
    data = json.dumps(recap, ensure_ascii=False).replace("</", "<\\/")
    page = out / "index.html"
    page.write_text((ASSETS / "story.html").read_text().replace("__FONT__", font).replace("__RECAP__", data))

    browser, url = find_browser(), page.as_uri()
    rows, columns = math.ceil(len(recap["cards"]) / 5), 5
    sheet = (math.ceil((columns * 1080 + (columns + 1) * 60) * .3), math.ceil((rows * 1920 + (rows + 1) * 60) * .3))
    jobs = [(f"{url}?card={i}", out / f"{i:02}-{card['scene']}.png", 1080, 1920)
            for i, card in enumerate(recap["cards"], 1)] + [(f"{url}?sheet", out / "overview.png", *sheet)]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda job: shoot(browser, *job), jobs))
    print(f"{len(recap['cards'])} cards -> {out}")


if __name__ == "__main__":
    main()
