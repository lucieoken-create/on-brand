#!/usr/bin/env python3
"""Measure a page as a browser renders it, at desktop and phone width.

Part of the on-brand skill. Needs Playwright with a browser
(`pip install playwright && playwright install chromium`). Without it, paste
scripts/measure_page.js into any browser tool instead: it returns the same JSON.

    python3 measure_page.py https://example.com
    python3 measure_page.py https://example.com/about --shots shots/
    python3 measure_page.py path/to/page.html --widths 1440 390

Prints JSON with one entry per width: the content edges, each section's height,
background, padding and columns, type sizes as shares of the screen, buttons,
images and the spacing values that recur. --shots also saves a full-page
screenshot per width, which is what the rebuild test in reference/test.md compares.
"""

import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="A URL (https://...) or a path to a saved HTML file")
    ap.add_argument("--widths", type=int, nargs="+", default=[1440, 390], help="Window widths to measure at")
    ap.add_argument("--shots", help="Folder to save a full-page PNG per width")
    ap.add_argument("--wait", type=int, default=1500, help="Milliseconds to wait after load, for fonts and animations")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(json.dumps({"error": "Playwright isn't installed here.",
                          "next": "Install it (pip install playwright && playwright install chromium), "
                                  "or paste scripts/measure_page.js into a browser tool, "
                                  "or fall back to scripts/extract_site.py (static CSS only)."}, indent=2))
        sys.exit(2)

    src = args.source
    url = src if src.startswith(("http://", "https://", "file://")) else Path(src).resolve().as_uri()
    script = (HERE / "measure_page.js").read_text()
    if args.shots:
        os.makedirs(args.shots, exist_ok=True)

    results = []
    with sync_playwright() as p:
        exe = os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE")
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        for w in args.widths:
            page = browser.new_page(viewport={"width": w, "height": 900 if w > 600 else 844})
            try:
                page.goto(url, wait_until="networkidle", timeout=45000)
            except Exception as e:  # slow trackers can stop networkidle; the page is usually usable
                if not page.url or page.url == "about:blank":
                    results.append({"width": w, "error": str(e)})
                    page.close()
                    continue
            page.wait_for_timeout(args.wait)
            if page.url.startswith("chrome-error://"):
                results.append({"width": w, "error": "The page didn't load (blocked or offline). Try a browser tool, or extract_site.py."})
                page.close()
                continue
            try:
                data = page.evaluate(script)
            except Exception as e:
                data = {"error": f"Measuring failed: {e}"}
            if args.shots:
                shot = Path(args.shots) / f"page-{w}.png"
                page.screenshot(path=str(shot), full_page=True)
                data["screenshot"] = str(shot)
            results.append({"width": w, **data})
            page.close()
        browser.close()

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
