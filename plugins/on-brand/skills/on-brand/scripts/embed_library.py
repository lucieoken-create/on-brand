#!/usr/bin/env python3
"""Turn a brand's library/LIBRARY.md into the LIBRARY block a studio page reads.

Part of the on-brand skill. Standard library only (Pillow is used to shrink big images if it's installed).

    python3 embed_library.py library/LIBRARY.md                      # print the block
    python3 embed_library.py library/LIBRARY.md --into templates/studio.html   # replace the block in a studio
    python3 embed_library.py library/LIBRARY.md --only logo,photo-1 --into piece-studio.html   # just what this piece uses
    python3 embed_library.py library/LIBRARY.md --max-width 1600     # shrink images wider than this (needs Pillow)

LIBRARY.md holds one table. Paths are relative to the LIBRARY.md file:

    | id | file | name | kind | on | use |
    | --- | --- | --- | --- | --- | --- |
    | logo | ../assets/logo-navy.svg | Logo | logo | light | Once per piece, bottom right. |
    | wave | ascii/wave.txt | Wave | ascii | | Interior parts only. |

kind is logo, photo, pattern, ascii or icon. ascii pieces are .txt files and go in as text.
on lists the pairing ids the item may sit on, separated by commas; leave it empty for all.
The studio replaces everything between /* LIBRARY START */ and /* LIBRARY END */.
"""

import argparse
import base64
import io
import json
import mimetypes
import re
import sys
from pathlib import Path

KINDS = {"logo", "photo", "pattern", "ascii", "icon"}
START, END = "/* LIBRARY START */", "/* LIBRARY END */"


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
    if mime == "image/png" and im.mode in ("RGBA", "LA", "P"):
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
        if kind == "ascii":
            item["text"] = path.read_text(encoding="utf-8").rstrip("\n")
            total += len(item["text"])
        else:
            mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            data, mime = shrink(path.read_bytes(), mime, max_w)
            item["src"] = f"data:{mime};base64," + base64.b64encode(data).decode()
            total += len(item["src"])
            if len(data) > 400_000:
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
    a = ap.parse_args()
    only = {x.strip() for x in a.only.split(",")} if a.only else None
    block, items, problems, total = build(a.library, only, a.max_width)
    if a.into:
        html = a.into.read_text(encoding="utf-8")
        if START not in html or END not in html:
            sys.exit(f"{a.into} has no {START} ... {END} markers.")
        pre, rest = html.split(START, 1)
        post = rest.split(END, 1)[1]
        a.into.write_text(pre + block + post, encoding="utf-8")
        print(f"Wrote {len(items)} library items into {a.into} ({total // 1000} KB embedded).")
    else:
        print(block)
    for p in problems:
        print("problem: " + p, file=sys.stderr)
    if total > 1_500_000:
        print(f"problem: {total // 1000} KB embedded in all. Use --only for the items this piece needs.", file=sys.stderr)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
