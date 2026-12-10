#!/usr/bin/env python3
"""Render a video studio to a standard MP4 (H.264 video, AAC sound) outside the browser.

Part of the on-brand skill. It opens the studio page in a headless browser, draws every frame
with the studio's own renderer, mixes the sound the same way the page does, and hands both to
ffmpeg. Use it when the person's browser can't make an MP4 with sound (Firefox, Chrome on Linux,
older Safari), when they send back a saved edits file, or to make every shape in one go.

Needs Playwright with a browser (`pip install playwright && playwright install chromium`)
and ffmpeg on the PATH. Set PLAYWRIGHT_CHROMIUM_EXECUTABLE to use a browser that's already installed.

    python3 render_video.py templates/video-studio.html
    python3 render_video.py my-video-studio.html --edits my-video-edits.json --out promo.mp4
    python3 render_video.py my-video-studio.html --edits edits.json --shapes wide story --out-dir renders/
    python3 render_video.py my-video-studio.html --check          # list crowded scenes per shape, render nothing

The frames come from the same render(ctx, spec, t) the preview uses, so the file matches what the
person saw. Photos and music they added themselves stay in their browser and aren't in an edits
file: the render uses the library pick in their place and says so.
"""

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FPS = 30


def fail(msg, next_step):
    print(json.dumps({"error": msg, "next": next_step}, indent=2))
    sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("studio", type=Path, help="the video studio .html file")
    ap.add_argument("--edits", type=Path, help="a saved edits file from the studio (Save edits)")
    ap.add_argument("--shapes", nargs="+", help="shape ids to render, e.g. wide square portrait story (default: the one in the edits)")
    ap.add_argument("--out", type=Path, help="output file, when rendering one shape")
    ap.add_argument("--out-dir", type=Path, default=Path("."), help="folder for the files (default: here)")
    ap.add_argument("--crf", type=int, default=18, help="H.264 quality, lower is better (default 18)")
    ap.add_argument("--jpeg", action="store_true", help="pass frames as JPEG instead of PNG: faster, very slightly softer")
    ap.add_argument("--check", action="store_true", help="report crowded scenes on each shape and stop")
    a = ap.parse_args()

    if not a.studio.is_file():
        fail(f"No file at {a.studio}.", "Point this at the studio .html file.")
    if not a.check and not shutil.which("ffmpeg"):
        fail("ffmpeg isn't installed here.", "Install ffmpeg (brew install ffmpeg, apt install ffmpeg or winget install ffmpeg), "
             "or export from the studio in Chrome, Edge or Safari on a computer.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("Playwright isn't installed here.", "pip install playwright && playwright install chromium, "
             "or export from the studio in Chrome, Edge or Safari on a computer.")

    edits = json.loads(a.edits.read_text(encoding="utf-8")) if a.edits else None
    if edits is not None and not isinstance(edits, dict):
        fail("That edits file isn't one the studio saved.", "Use the file from the studio's Save edits button.")

    results = []
    with sync_playwright() as p:
        exe = os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE")
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(a.studio.resolve().as_uri())
        try:
            page.wait_for_function("window.__video && window.__video.ready", timeout=20000)
            page.evaluate("window.__video.ready")
        except Exception:
            fail("The studio didn't start in the headless browser." + (f" First error: {errors[0]}" if errors else ""),
                 "Open it in a browser to see what's wrong, or check that it's a video studio from templates/video-studio.html.")
        if edits:
            before = json.dumps(edits.get("spec", edits))
            ok = page.evaluate("o => window.__video.load(o)", edits)
            if not ok:
                fail("The studio couldn't open that edits file.", "Check it was saved from this same studio (same piece).")
            after = page.evaluate("JSON.stringify(window.__video.spec())")
            if before != after:
                results.append({"note": "Some picks in the edits weren't in this studio's library (own photos or music stay in the browser that added them), so the library default was used."})
        shapes = a.shapes or [page.evaluate("window.__video.spec().shape")]

        for shape in shapes:
            if not page.evaluate("k => window.__video.setShape(k)", shape):
                results.append({"shape": shape, "error": "Not a shape in this studio."})
                continue
            crowded = page.evaluate("k => window.__video.crowding(k)", shape)
            names = page.evaluate("window.__video.spec().scenes.map(s => s.name)")
            warn = [f"{names[i]}: {'; '.join(c)}" for i, c in enumerate(crowded) if c]
            if a.check:
                results.append({"shape": shape, "crowded": warn})
                continue
            dur = page.evaluate("window.__video.duration()")
            size = page.evaluate("window.__video.size()")
            n = round(dur * FPS)
            out = a.out if (a.out and len(shapes) == 1) else a.out_dir / (page.evaluate("window.__video.name()") + ".mp4")
            out.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory() as tmp:
                wav = None
                b64 = page.evaluate("window.__video.wav()")
                if b64:
                    wav = Path(tmp) / "sound.wav"
                    wav.write_bytes(base64.b64decode(b64))
                cmd = ["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS),
                       "-c:v", "mjpeg" if a.jpeg else "png", "-i", "-"]
                if wav:
                    cmd += ["-i", str(wav)]
                cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
                        "-r", str(FPS), "-movflags", "+faststart"]
                if wav:
                    cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
                cmd.append(str(out))
                ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
                kind = "'image/jpeg'" if a.jpeg else "'image/png'"
                for f in range(n):
                    data = page.evaluate(f"window.__video.frame({f / FPS}, {kind})")
                    ff.stdin.write(base64.b64decode(data.split(",", 1)[1]))
                    if f % 60 == 0:
                        print(f"{shape}: frame {f + 1} of {n}", file=sys.stderr)
                ff.stdin.close()
                if ff.wait() != 0:
                    results.append({"shape": shape, "error": "ffmpeg stopped with an error (see above)."})
                    continue
            results.append({"shape": shape, "file": str(out), "size": f"{size['w']}x{size['h']}", "seconds": round(dur, 2),
                            "sound": bool(b64), "crowded": warn})
        browser.close()
    print(json.dumps(results, indent=2))
    sys.exit(1 if any("error" in r for r in results) else 0)


if __name__ == "__main__":
    main()
