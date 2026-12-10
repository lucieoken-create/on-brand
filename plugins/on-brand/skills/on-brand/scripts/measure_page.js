// Measure a page as it renders: layout, type in context, spacing, images.
// Part of the on-brand skill. Paste the whole file into any browser tool's JavaScript
// runner (Claude in Chrome, the desktop app's browser, DevTools console), or let
// scripts/measure_page.py run it for you. It returns a JSON-ready object.
// Sizes are CSS pixels at the current window width, plus shares of the width,
// because a rule like "the hero headline is about 9% of the screen width" holds
// at every size and a pixel number doesn't.
(() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const r1 = n => Math.round(n * 10) / 10;
  const pct = (n, of) => Math.round((n / of) * 1000) / 10;
  const px = v => parseFloat(v) || 0;
  const visible = el => {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    return b.width > 0 && b.height > 0 && s.visibility !== "hidden" && s.display !== "none" && px(s.opacity) !== 0;
  };
  const docTop = el => el.getBoundingClientRect().top + window.scrollY;
  const toHex = c => {
    const m = c && c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const [r, g, b, a] = m[1].split(/[\s,\/]+/).map(Number);
    if (a === 0) return null;
    return "#" + [r, g, b].map(x => x.toString(16).padStart(2, "0")).join("").toUpperCase();
  };
  const bgOf = el => {
    for (let e = el; e; e = e.parentElement) {
      const h = toHex(getComputedStyle(e).backgroundColor);
      if (h) return h;
    }
    return "#FFFFFF";
  };
  const family = s => s.fontFamily.split(",")[0].replace(/["']/g, "").trim();

  // Content edges: the most common left and right edges of text blocks.
  const textEls = [...document.querySelectorAll("h1,h2,h3,h4,p,li,blockquote")].filter(visible);
  const edgeCount = {};
  textEls.forEach(el => {
    const l = Math.round(el.getBoundingClientRect().left / 4) * 4;
    edgeCount[l] = (edgeCount[l] || 0) + 1;
  });
  const left = +Object.entries(edgeCount).sort((a, b) => b[1] - a[1])[0]?.[0] || 0;
  const content = { left_px: left, left_pct: pct(left, vw), width_px: vw - 2 * left, width_pct: pct(vw - 2 * left, vw) };

  // Sections: top-level blocks of the page, in order.
  const root = document.querySelector("main") || document.body;
  let blocks = [...root.children];
  if (blocks.length === 1) blocks = [...blocks[0].children];
  const head = document.querySelector("body > header, header"), foot = document.querySelector("body > footer, footer");
  if (head && !blocks.includes(head) && !root.contains(head)) blocks.unshift(head);
  if (foot && !blocks.includes(foot) && !root.contains(foot)) blocks.push(foot);
  blocks = blocks.filter(el => visible(el) && el.getBoundingClientRect().height >= 40);
  const sections = blocks.map((el, i) => {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    // Columns: distinct left edges among large children in the first row.
    const kids = [...el.querySelectorAll(":scope > *, :scope > * > *, :scope > * > * > *")]
      .filter(k => visible(k) && k.getBoundingClientRect().width > vw * 0.15 && k.getBoundingClientRect().width < Math.min(b.width, content.width_px) * 0.9);
    const firstTop = kids.length ? Math.min(...kids.map(k => k.getBoundingClientRect().top)) : 0;
    const row = kids.filter(k => Math.abs(k.getBoundingClientRect().top - firstTop) < 40);
    const lefts = [...new Set(row.map(k => Math.round(k.getBoundingClientRect().left / 8) * 8))].sort((a, z) => a - z);
    const cols = lefts.map(l => {
      const w = Math.max(...row.filter(k => Math.abs(k.getBoundingClientRect().left - l) < 8).map(k => k.getBoundingClientRect().width));
      return pct(w, content.width_px);
    });
    const next = blocks[i + 1];
    const firstText = el.querySelector("h1,h2,h3,p");
    return {
      tag: el.tagName.toLowerCase() + (el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/)[0] : ""),
      starts_with: firstText ? firstText.innerText.trim().slice(0, 50) : "",
      top_px: Math.round(docTop(el)), height_px: Math.round(b.height), height_vh: pct(b.height, vh),
      background: bgOf(el),
      padding_top_px: px(s.paddingTop), padding_bottom_px: px(s.paddingBottom),
      gap_to_next_px: next ? Math.round(docTop(next) - (docTop(el) + b.height)) : null,
      columns_pct_of_content: cols.length > 1 ? cols : [],
      hairline_top: px(s.borderTopWidth) > 0 && px(s.borderTopWidth) <= 2 ? toHex(s.borderTopColor) : null,
    };
  });

  // Type in context.
  const typeOf = el => {
    const s = getComputedStyle(el), b = el.getBoundingClientRect(), fs = px(s.fontSize);
    const lh = s.lineHeight === "normal" ? fs * 1.2 : px(s.lineHeight);
    return {
      text: el.innerText.trim().slice(0, 60),
      family: family(s), weight: s.fontWeight, size_px: fs, size_vw: pct(fs, vw),
      line_height: r1(lh / fs), letter_spacing_em: r1(px(s.letterSpacing) / fs * 100) / 100,
      case: s.textTransform, color: toHex(s.color), on: bgOf(el),
      block_width_pct_of_content: pct(b.width, content.width_px),
      lines: Math.max(1, Math.round(b.height / lh)),
      chars_per_line: Math.round(el.innerText.trim().length / Math.max(1, Math.round(b.height / lh))),
      space_above_px: px(s.marginTop), space_below_px: px(s.marginBottom),
    };
  };
  const take = (sel, n) => [...document.querySelectorAll(sel)].filter(el => visible(el) && el.innerText.trim()).slice(0, n).map(typeOf);
  const type = { h1: take("h1", 2), h2: take("h2", 4), h3: take("h3", 3), body: take("p", 4), labels: take("small, .eyebrow, .label, .kicker, figcaption", 3) };

  // Buttons and links styled as buttons.
  const buttons = [...document.querySelectorAll("button, a")].filter(el => {
    if (!visible(el)) return false;
    const s = getComputedStyle(el);
    return toHex(s.backgroundColor) || px(s.borderTopWidth) > 0 && px(s.paddingLeft) >= 8;
  }).slice(0, 4).map(el => {
    const s = getComputedStyle(el), b = el.getBoundingClientRect();
    return { text: el.innerText.trim().slice(0, 30), background: toHex(s.backgroundColor), color: toHex(s.color),
      height_px: Math.round(b.height), padding_x_px: px(s.paddingLeft), radius: s.borderRadius,
      size_px: px(s.fontSize), weight: s.fontWeight, case: s.textTransform };
  });

  // Images: size as a share of the screen, shape, where they sit.
  const images = [...document.querySelectorAll("img, picture, video, svg, [style*='background-image']")]
    .filter(el => visible(el) && el.getBoundingClientRect().width >= 120)
    .slice(0, 12).map(el => {
      const b = el.getBoundingClientRect(), s = getComputedStyle(el);
      const mid = b.left + b.width / 2;
      return { tag: el.tagName.toLowerCase(), width_pct_of_screen: pct(b.width, vw), aspect: r1(b.width / b.height),
        sits: b.width > vw * 0.9 ? "full width" : mid < vw * 0.4 ? "left" : mid > vw * 0.6 ? "right" : "center",
        radius: s.borderRadius, top_px: Math.round(docTop(el)) };
    });

  // Spacing rhythm: the vertical gaps that recur, most common first.
  const gaps = {};
  const add = v => { v = Math.round(v); if (v >= 4 && v <= 400) gaps[v] = (gaps[v] || 0) + 1; };
  sections.forEach(s => { add(s.padding_top_px); add(s.padding_bottom_px); if (s.gap_to_next_px) add(s.gap_to_next_px); });
  textEls.forEach(el => { const s = getComputedStyle(el); add(px(s.marginTop)); add(px(s.marginBottom)); });
  const rhythm = Object.entries(gaps).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([v, n]) => ({ px: +v, times: n }));

  return {
    url: location.href, viewport: { width: vw, height: vh }, page_height_px: document.documentElement.scrollHeight,
    content, sections, type, buttons, images, spacing_rhythm: rhythm,
    note: "Rendered values at this window width. Measure at desktop (about 1440) and phone (about 390) widths.",
  };
})()
