#!/usr/bin/env python3
"""Turn a brand's library/LIBRARY.md into the LIBRARY block a studio page reads.

Part of the on-brand skill. Standard library only (Pillow is used to shrink big images if it's installed).

    python3 embed_library.py library/LIBRARY.md                      # print the block
    python3 embed_library.py library/LIBRARY.md --into templates/studio.html   # replace the block in a studio
    python3 embed_library.py library/LIBRARY.md --only logo,photo-1 --into piece-studio.html   # just what this piece uses
    python3 embed_library.py library/LIBRARY.md --max-width 1600     # shrink images wider than this (needs Pillow)
    python3 embed_library.py library/LIBRARY.md --fonts assets/fonts.css --weights 400,500 --into studio.html   # fonts too

LIBRARY.md holds one table. Paths are relative to the LIBRARY.md file:

    | id | file | name | kind | on | use |
    | --- | --- | --- | --- | --- | --- |
    | logo | ../assets/logo-navy.svg | Logo | logo | light | Once per piece, bottom right. |
    | wave | ascii/wave.txt | Wave | ascii | | Interior parts only. |

kind is logo, photo, pattern, ascii, icon or audio. A .txt file goes in as text (ASCII drawn as characters);
an image of any kind goes in as an image (ASCII exported as PNG or WebP included). audio is music
for templates/video-studio.html: an .mp3 or .m4a, embedded as it is.
on lists the pairing ids the item may sit on, separated by commas; leave it empty for all.
An optional tint column (text, accent or dark) has one-color art recolored to each pairing in the video studio
(dark: only on pairings marked dark).
The studio replaces everything between /* LIBRARY START */ and /* LIBRARY END */, and with --fonts,
between /* FONTS START */ and /* FONTS END */: each @font-face in the CSS file with its font file embedded.
"""

import argparse
import base64
import io
import json
import mimetypes
import re
import sys
from pathlib import Path

KINDS = {"logo", "photo", "pattern", "ascii", "icon", "audio"}
START, END = "/* LIBRARY START */", "/* LIBRARY END */"
FSTART, FEND = "/* FONTS START */", "/* FONTS END */"


def fonts_block(css_path, weights=None):
    """Every @font-face in a CSS file, with its url() files embedded. weights limits which ones go in."""
    css = css_path.read_text(encoding="utf-8")
    out, problems, total = [], [], 0
    for face in re.findall(r"@font-face\s*{[^}]*}", css):
        w = re.search(r"font-weight:\s*([0-9]+)", face)
        if weights and w and w.group(1) not in weights:
            continue

        def inline(m):
            nonlocal total
            ref = m.group(1).strip("'\"")
            f = (css_path.parent / ref).resolve()
            if not f.is_file():
                problems.append(f"font file not found: {ref}")
                return m.group(0)
            data = f.read_bytes()
            total += len(data)
            mime = "font/woff2" if f.suffix == ".woff2" else "font/woff" if f.suffix == ".woff" else "font/ttf"
            return f"url(data:{mime};base64,{base64.b64encode(data).decode()})"

        out.append(re.sub(r"url\(([^)]+)\)", inline, face))
    return f"{FSTART}\n" + "\n".join(out) + f"\n{FEND}", len(out), problems, total


def replace_between(html, a, b, block, name):
    if a not in html or b not in html:
        sys.exit(f"{name} has no {a} ... {b} markers.")
    pre, rest = html.split(a, 1)
    return pre + block + rest.split(b, 1)[1]


def rows(md_text):
    """The rows of the first table that has an id and a file column."""
    head, out = None, []
    for line in md_text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            if head and out:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if head is None:
            low = [c.lower() for c in cells]
            if "id" in low and "file" in low:
                head = low
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        out.append(dict(zip(head, cells + [""] * (len(head) - len(cells)))))
    if head is None:
        sys.exit("No table with id and file columns found in LIBRARY.md.")
    return out


def shrink(data, mime, max_w):
    if not max_w or mime == "image/svg+xml":
        return data, mime
    try:
        from PIL import Image
    except ImportError:
        return data, mime
    im = Image.open(io.BytesIO(data))
    if im.width <= max_w:
        return data, mime
    im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    if mime == "image/webp":
        im.save(buf, "WEBP", quality=88, method=6)
    elif mime == "image/png" and im.mode in ("RGBA", "LA", "P"):
        im.save(buf, "PNG", optimize=True)
    else:
        im.convert("RGB").save(buf, "JPEG", quality=85)
        mime = "image/jpeg"
    return buf.getvalue(), mime


def build(md_path, only=None, max_w=None):
    base = md_path.parent
    items, problems, total = [], [], 0
    for r in rows(md_path.read_text(encoding="utf-8")):
        iid = r.get("id", "")
        if not iid or (only and iid not in only):
            continue
        kind = r.get("kind", "").lower()
        if kind not in KINDS:
            problems.append(f"{iid}: kind '{kind}' isn't one of {', '.join(sorted(KINDS))}.")
            continue
        path = (base / r.get("file", "")).resolve()
        if not path.is_file():
            problems.append(f"{iid}: file not found: {r.get('file')}")
            continue
        item = {"id": iid, "name": r.get("name") or iid, "kind": kind}
        on = [x.strip() for x in r.get("on", "").split(",") if x.strip()]
        if on:
            item["on"] = on
        if r.get("use"):
            item["use"] = r["use"]
        if r.get("tint", "").lower() in ("text", "accent", "dark"):
            item["tint"] = r["tint"].lower()
        if path.suffix.lower() == ".txt":
            item["text"] = path.read_text(encoding="utf-8").rstrip("\n")
            total += len(item["text"])
        else:
            mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            data, mime = shrink(path.read_bytes(), mime, max_w)
            item["src"] = f"data:{mime};base64," + base64.b64encode(data).decode()
            total += len(item["src"])
            if kind == "audio" and len(data) > 2_500_000:
                problems.append(f"{iid}: {len(data) // 1000} KB of sound. Trim it to the longest video it's for, or save it as a 128 kbps MP3.")
            elif kind != "audio" and len(data) > 400_000:
                problems.append(f"{iid}: {len(data) // 1000} KB. Shrink it to the size it's drawn at (try --max-width), or save photos as JPEG.")
        items.append(item)
    if only:
        missing = sorted(set(only) - {i["id"] for i in items})
        problems += [f"{m}: not in LIBRARY.md" for m in missing]
    # "</" is escaped so text in the library can't close the page's <script> tag
    lines = ",\n".join("  " + json.dumps(i, ensure_ascii=False).replace("</", "<\\/") for i in items)
    return f"{START}\nvar LIBRARY = [\n{lines}\n];\n{END}", items, problems, total


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("library", type=Path, help="path to library/LIBRARY.md")
    ap.add_argument("--into", type=Path, help="studio HTML file to update in place")
    ap.add_argument("--only", help="comma-separated ids to include (default: all)")
    ap.add_argument("--max-width", type=int, help="shrink images wider than this many pixels (needs Pillow)")
    ap.add_argument("--fonts", type=Path, help="a CSS file of @font-face rules whose fonts to embed (needs --into)")
    ap.add_argument("--weights", help="comma-separated font weights to keep, e.g. 400,500 (default: all)")
    a = ap.parse_args()
    only = {x.strip() for x in a.only.split(",")} if a.only else None
    block, items, problems, total = build(a.library, only, a.max_width)
    if a.into:
        html = replace_between(a.into.read_text(encoding="utf-8"), START, END, block, a.into)
        said = [f"Wrote {len(items)} library items into {a.into} ({total // 1000} KB embedded)."]
        if a.fonts:
            weights = {x.strip() for x in a.weights.split(",")} if a.weights else None
            fblock, n, fprob, ftotal = fonts_block(a.fonts, weights)
            html = replace_between(html, FSTART, FEND, fblock, a.into)
            problems += fprob
            total += ftotal
            said.append(f"Wrote {n} font faces into {a.into} ({ftotal // 1000} KB).")
        a.into.write_text(html, encoding="utf-8")   # write before printing, so a closed pipe can't skip it
        print("\n".join(said))
    else:
        print(block)
    for p in problems:
        print("problem: " + p, file=sys.stderr)
    if total > 1_500_000:
        print(f"problem: {total // 1000} KB embedded in all. Use --only for the items this piece needs.", file=sys.stderr)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
