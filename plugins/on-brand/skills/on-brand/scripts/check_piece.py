#!/usr/bin/env python3
"""Check an HTML piece against a brand's DESIGN.md.

Part of the on-brand skill. Standard library only. Runs beside contrast.py.

    python3 check_piece.py piece.html --design DESIGN.md
    python3 check_piece.py piece.html --design DESIGN.md --json

Reads the colors, fonts, type sizes, corner radii, spacing and omitted sections
from DESIGN.md's front matter, then reads the piece's CSS (its <style> blocks,
inline styles and linked local stylesheets) and lists what doesn't fit:

  problem  colors not in the palette, fonts not in the system, shadows or
           gradients the system leaves out, text pairs that fail contrast,
           emoji in headings
  check    corner radii, type sizes and spacing values that appear nowhere
           in DESIGN.md (front matter or text), half-pixel values

It reads code, not the drawn page, so it can't see alignment, crowding or
whether a piece feels like the brand. Look at the piece too. Exit code 1 when
there are problems, so it can gate a build.
"""

import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contrast import ratio  # noqa: E402

GENERIC_FONTS = {"serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui", "ui-sans-serif",
                 "ui-serif", "ui-monospace", "inherit", "initial", "unset", "-apple-system",
                 "blinkmacsystemfont", "segoe ui", "helvetica", "arial", "helvetica neue", "emoji",
                 "apple color emoji", "segoe ui emoji", "noto color emoji"}
HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RGB_RE = re.compile(r"rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)(?:[\s,/]+([\d.]+%?))?\s*\)", re.I)
PX_RE = re.compile(r"(-?\d+(?:\.\d+)?)px")
RULE_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
NEAR = 10  # RGB distance under which two colors count as the same


# ---------- DESIGN.md ----------

def read_design(path):
    text = open(path, encoding="utf-8").read()
    front = text.split("---")[1] if text.startswith("---") else text
    d = {"colors": {}, "fonts": set(), "sizes": set(), "radii": set(), "spacing": set(), "omitted": set()}
    section = None
    for raw in front.splitlines():
        line = raw.split(" #")[0].rstrip() if not raw.strip().startswith("#") else ""
        top = re.match(r"^([\w-]+):\s*(.*)$", raw)
        if top and not raw.startswith((" ", "\t")):
            section = top.group(1)
        om = re.match(r"^#?\s*-\s*section:\s*([\w&-]+)", raw.strip().lstrip("#").strip()) if "section:" in raw else None
        if om:
            d["omitted"].add(om.group(1).lower())
        if not line or not raw.startswith((" ", "\t")):
            continue
        kv = re.match(r"^\s+([\w-]+):\s*[\"']?([^\"']*)[\"']?\s*$", line)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if section == "colors" and HEX_RE.fullmatch(val):
            d["colors"][key] = norm(val)
        elif section == "typography":
            if key == "fontFamily" and val:
                d["fonts"].add(val.split(",")[0].strip().strip("\"'").lower())
            elif key == "fontSize":
                d["sizes"].update(float(x) for x in PX_RE.findall(val))
        elif section == "rounded":
            d["radii"].update(float(x) for x in PX_RE.findall(val))
            if val.endswith("%") or val in ("9999px", "999px"):
                d["radii"].add(val)
        elif section == "spacing":
            d["spacing"].update(float(x) for x in PX_RE.findall(val))
    # Every px value written anywhere in DESIGN.md (components, layout prose) counts as known.
    d["known"] = {float(x) for x in PX_RE.findall(text)}
    if re.search(r"^\s*#?\s*-\s*section:\s*elevation", front, re.M | re.I):
        d["omitted"].add("elevation")
    return d


# ---------- colors ----------

def norm(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return "#" + h.upper()


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def nearest(hex_, palette):
    best = min(palette.items(), key=lambda kv: sum((a - b) ** 2 for a, b in zip(rgb(hex_), rgb(kv[1]))))
    dist = sum((a - b) ** 2 for a, b in zip(rgb(hex_), rgb(best[1]))) ** 0.5
    return best, dist


def colors_in(value):
    out = [norm(h) for h in HEX_RE.findall(value)]
    for r, g, b, a in RGB_RE.findall(value):
        if a and (a in ("0", "0%") or (not a.endswith("%") and float(a) == 0)):
            continue
        out.append("#%02X%02X%02X" % (int(r), int(g), int(b)))
    return out


# ---------- reading the piece ----------

class Piece(HTMLParser):
    def __init__(self):
        super().__init__()
        self.css, self.links, self.heads = [], [], []
        self._in_style = self._in_head = False
        self._tag_stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "style":
            self._in_style = True
        if tag == "link" and "stylesheet" in (a.get("rel") or "") and a.get("href"):
            self.links.append(a["href"])
        if a.get("style"):
            self.css.append(f"[inline {tag}]{{{a['style']}}}")
        if tag in ("h1", "h2", "h3"):
            self._in_head = True

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False
        if tag in ("h1", "h2", "h3"):
            self._in_head = False

    def handle_data(self, data):
        if self._in_style:
            self.css.append(data)
        elif self._in_head and data.strip():
            self.heads.append(data.strip())


def load(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    if path.lower().endswith(".css"):
        return text, []
    p = Piece()
    p.feed(text)
    css = list(p.css)
    base = os.path.dirname(os.path.abspath(path))
    for href in p.links:
        if href.startswith(("http://", "https://", "//")):
            continue
        f = os.path.join(base, href.split("?")[0])
        if os.path.exists(f):
            css.append(open(f, encoding="utf-8", errors="replace").read())
    return "\n".join(css), p.heads


def resolve_vars(css):
    props = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;{}]+)", css))
    for _ in range(3):
        css = re.sub(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^)]+))?\)",
                     lambda m: props.get(m.group(1), m.group(2) or "").strip(), css)
    return css


# ---------- checks ----------

def check(piece_path, design):
    css, heads = load(piece_path)
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = resolve_vars(css)
    css = re.sub(r"@media[^{]*\{", "", css)
    problems, checks = [], []
    palette = design["colors"]
    seen = set()

    def add(kind, msg):
        if msg not in seen:
            seen.add(msg)
            (problems if kind == "problem" else checks).append(msg)

    for sel, body in RULE_RE.findall(css):
        sel = " ".join(sel.split())[:60]
        decls = {}
        for d in body.split(";"):
            if ":" in d:
                k, v = d.split(":", 1)
                decls[k.strip().lower()] = v.strip()
        for prop, val in decls.items():
            if prop.startswith("--"):
                continue
            if palette and "shadow" not in prop:
                for c in colors_in(val):
                    (name, ref), dist = nearest(c, palette)
                    if dist > NEAR:
                        add("problem", f"{sel}: {prop} uses {c}, which isn't in the palette. Nearest is {name} {ref}.")
            if prop == "font-family" and design["fonts"]:
                first = val.split(",")[0].strip().strip("\"'").lower()
                if first and first not in design["fonts"] and first not in GENERIC_FONTS:
                    add("problem", f"{sel}: font {val.split(',')[0].strip().strip(chr(34) + chr(39))} isn't one of the system's fonts ({', '.join(sorted(design['fonts']))}).")
            if prop in ("box-shadow", "text-shadow", "filter") and "elevation" in design["omitted"] and "none" not in val and ("shadow" in prop or "drop-shadow" in val):
                add("problem", f"{sel}: {prop} adds a shadow, and the system has no shadows.")
            if "gradient(" in val:
                add("problem", f"{sel}: {prop} uses a gradient. Check DESIGN.md allows one.")
            if prop == "border-radius" and design["radii"]:
                for n in PX_RE.findall(val):
                    if float(n) not in design["radii"] and float(n) not in design["known"] and float(n) < 999:
                        add("check", f"{sel}: corner radius {n}px isn't in the system ({', '.join(str(int(x)) + 'px' for x in sorted(x for x in design['radii'] if isinstance(x, float)))}).")
            if prop == "font-size" and design["sizes"] and "clamp" not in val:
                for n in PX_RE.findall(val):
                    if not any(abs(float(n) - s) <= 1 for s in design["sizes"] | design["known"]):
                        add("check", f"{sel}: type size {n}px isn't one of the system's sizes.")
            if prop.startswith(("margin", "padding", "gap", "row-gap", "column-gap")) and design["spacing"]:
                for n in PX_RE.findall(val):
                    if float(n) > 2 and float(n) not in design["spacing"] | design["known"]:
                        add("check", f"{sel}: {prop} {n}px isn't on the spacing scale.")
            for n in PX_RE.findall(val):
                if float(n) % 1 and prop not in ("letter-spacing", "line-height"):
                    add("check", f"{sel}: {prop} {n}px is a half-pixel value; edges may blur.")
        fg = colors_in(decls.get("color", ""))
        bg = colors_in(decls.get("background-color", "") or decls.get("background", ""))
        if fg and bg:
            r = ratio(fg[0], bg[0])
            size = max([float(n) for n in PX_RE.findall(decls.get("font-size", ""))] or [16])
            need = 3.0 if size >= 24 else 4.5
            if r < need:
                add("problem", f"{sel}: text {fg[0]} on {bg[0]} is {r:.1f}:1; needs {need}:1 at this size.")

    for h in heads:
        if EMOJI_RE.search(h):
            add("problem", f"Heading \"{h[:40]}\" has an emoji in it.")
    return problems, checks


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("piece", help="An HTML or CSS file")
    ap.add_argument("--design", required=True, help="The brand's DESIGN.md")
    ap.add_argument("--json", action="store_true", help="Print JSON instead of a list")
    a = ap.parse_args()
    design = read_design(a.design)
    problems, checks = check(a.piece, design)
    if a.json:
        print(json.dumps({"problems": problems, "checks": checks}, indent=2))
    else:
        if not problems and not checks:
            print("Nothing found in the code. Still look at the piece: this can't see alignment, crowding or feel.")
        for p in problems:
            print("problem  " + p)
        for c in checks[:12]:
            print("check    " + c)
        if len(checks) > 12:
            print(f"check    ...and {len(checks) - 12} more (use --json for all).")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
