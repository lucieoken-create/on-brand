# Studio: wrap a finished piece so the person can keep editing it

Read this with `reference/editing.md`. Those rules still apply; this file adds what changes when a piece has more than one part, pulls from a brand library, or already exists.

## Studio or editable post

- **Editable post** (`templates/edit-post.html`): one image with a few slots, drawn on a canvas. Fastest to fill in, and the right answer for a single social post, banner or cover.
- **Studio** (`templates/studio.html`): any piece made as HTML, with one or more parts (carousel slides, a run of slides, a set of email headers, story frames, a single post). It wraps a piece that already exists, so it's also the answer when someone says "Claude made this, now I want to tweak it myself."

Both follow the brand's `Edit mode:` line (`ask`, `always`, `never`). With `ask`, after showing a piece, offer once: "Want this as a studio so you can change the words, swap photos and colors, and download it yourself?" Offer the studio for anything with more than one part or anything that uses the library; offer the editable post for a single simple image.

## The brand library

A studio's menus come from `library/LIBRARY.md` in the brand's folder (from `templates/library.md`): one table row per approved asset, with its file, a plain name, its kind (logo, photo, pattern, ascii, icon), which color pairings it may sit on, and a one-line note on where it goes. The note shows under the menu, so the person learns the rule while picking.

- Fill it in during setup from what they shared: each logo color, approved photos, patterns, ASCII pieces, icons. Put the files in `library/` (or point to `assets/`). List what exists but shouldn't be picked under "Not in the library on purpose."
- `python3 scripts/embed_library.py library/LIBRARY.md --into <studio>.html` writes the menu block into a studio, with every file embedded. Use `--only` with the ids a piece uses when the library is big, and `--max-width` to shrink large photos. Without a shell, write the block by hand in the same shape.
- Studios embed the library when they're built. They never fetch files at the moment someone opens them, because artifacts and offline files can't. A new asset reaches a studio the next time it's built or refreshed.
- An item with `on` set only shows on those pairings. If the person changes the colors, the studio swaps in the same kind of item that fits (the light logo on a dark part) and says so under the menu.

## Wrapping a piece that already exists

This is the usual path: Claude (or another tool, or a person) made the piece, and now it needs to be editable.

1. **List what someone would change.** Look at the finished piece, not the code: each line of words, each photo or mark, anything that might be switched off, which color pairing leads. Every item gets a control. Nothing else does.
2. **Split it into parts.** One `<section class="part" data-part="..." data-name="...">` per slide, frame or header. `data-name` is the name the person sees ("Cover", "Closing"). Parts that share a layout can share one section; the person duplicates it.
3. **Move its colors into variables.** Every color in the piece's CSS becomes `var(--bg)`, `var(--text)`, `var(--accent)` or `var(--line)`, so each pairing in `BRAND.pairs` works on every part. Run each pairing through `scripts/contrast.py` first and leave out what fails.
4. **Mark what can change.** `data-slot` for words (`data-words` and `data-lines` for limits from PRODUCT.md, `data-multi` where Enter makes a new line). `data-asset` for a library pick (`data-kinds`, `data-default`, and `data-upload` where their own photo is allowed). `data-toggle` for something that can be switched off. Wrap a highlighted phrase in `<em class="hl">`; in the studio the person types it as `*phrase*`.
5. **Give each shape its own layout.** Fill `SHAPES` from the matching format file, and add `[data-shape="..."]` rules to the piece's CSS where a shape needs a different size or spacing. Shapes are laid out again, never cropped (rule 7 in `editing.md`).
6. **Fill in the rest.** `BRAND` (pairings, fonts, margin, refusals), the library block, the piece's CSS in `#piece-style`, and a short id for the piece in `PIECE` so its saved versions don't mix with another studio's.
7. **Check it** (below), then hand it over.

If all you have is a picture of the piece (a PNG, a screenshot, a PDF), rebuild it as HTML first, then wrap it. Say so in one line, since the rebuild is a new piece the person should look at.

## Rules for studios

These add to the twelve in `editing.md`.

- **Parts are copies of starting layouts.** The studio ships the piece's own parts as starting layouts. "Duplicate" and "Add a part from a starting layout" make copies; only copies can be removed, so the starting parts are always there to come back to. Hidden parts stay in the rail and are left out of every download.
- **Every part can be reset,** and the whole piece can start over. Both take two clicks.
- **Colors per piece, with a per-part override.** The whole piece takes one pairing; a single part can take another (one dark slide in a light deck). Both menus only list pairings that passed.
- **Versions are a convenience. The edits file is the record.** Named versions live in browser storage when the page allows it, which isn't everywhere. "Save edits" downloads a small file of every word and pick; "Open edits" loads it back into the same studio, in any browser or tool. Say this in plain words the first time.
- **Edits can come back to Claude.** If the person attaches a saved edits file, apply its words and picks to the piece's source (or rebuild the studio with them as the starting point), so the next round starts from their version.
- **Downloads.** A PNG of one part or every part, a PDF through the print window (one page per part, at the shape's size), and an HTML file of the visible parts. PNGs are drawn by the browser from the page itself: Chrome, Edge and Firefox allow it, Safari doesn't, and the studio says to use the PDF there. In a claude.ai artifact, publish with the `downloads` capability (rule 9 in `editing.md`).
- **Own photos stay in the browser tab.** They aren't stored in versions or the edits file, so the studio says to download what they want to keep.
- **The studio is neutral.** Grey, white and one dark text color in a system font, like the editable post. The person's brand appears only in the piece.

## Building a new piece straight into a studio

When `Edit mode: always`, or the person asked for a studio up front, build the piece in `templates/studio.html` from the start: write the parts as sections with the slots marked, then fill in the rest as above. It's the same file either way.

## Where it opens

- **claude.ai:** an artifact, with the `downloads` capability declared. It needs "Code execution and file creation" turned on (see `reference/make.md`).
- **Claude Code, Codex, Cursor and other tools that write files:** save the studio as an .html file in the project and tell them to open it in a browser. Everything works there, including downloads and versions.
- **ChatGPT and other chat tools:** ask for the studio as a downloadable .html file, then open it in a browser. A tool's built-in preview may block downloads or storage; the file opened in a browser won't.

## Checks before handing it over

Everything in rule 12 of `editing.md`, plus:

1. Click into every part. Type a long line and a blank one into each slot; the warnings appear and blank slots disappear cleanly.
2. Switch every pairing on the whole piece and on one part; confirm library items swap or say why they can't.
3. Try every shape on every part. Turn on the safe-zone guide where there is one.
4. Duplicate a part, add one from a starting layout, hide one, move one, remove a copy, reset a part, start over.
5. Download one PNG and open it next to the preview: they should match. Save as PDF and check the page size and page count. Save edits, start over, open edits, and confirm the piece comes back.
6. Narrow the window to phone width and back; nothing overlaps or gets cut off.

## Teaching it: making any first draft editable

For people who don't use on-brand, the same idea works in any AI tool. After the first draft of a piece, ask:

> Turn this into a studio: one HTML file, no outside files, with the piece on one side and a panel on the other. Every line of words gets a field. Photos and logos come from a dropdown of the files I've given you, with a note on where each may go. Colors come from my named color pairings, never a free color picker. Add a size for each place I post, duplicate and reset for each part, and downloads for PNG and PDF. Keep the panel plain grey and white so only my piece carries my brand.

The design system is what makes the menus worth having: a dropdown of approved assets and named pairings only helps if those choices were made first.

## Not yet: motion and video

A studio's parts map to scenes, and the same rules hold for a video studio (each scene a part, a timeline in place of the rail, export as video). That export behaves differently from browser to browser and needs its own testing, so it's planned for a later release. Until then, a studio can hand over each scene as a still, and the motion is built separately.
