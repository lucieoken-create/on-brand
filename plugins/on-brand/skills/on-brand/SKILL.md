---
name: on-brand
description: Turns a brand into a design system your AI tools follow (DESIGN.md and PRODUCT.md) from a site, brand guide or screenshots, then makes on-brand social posts, emails, decks, PDFs and web pages.
---

# on-brand

Most AI-made marketing looks the same because the AI has nothing to go on. on-brand fixes that in three steps: **pull** what the brand already has, **decide** what only the person can decide, then **make** things that follow it: social posts and banners, email headers, slides, PDFs and flyers, web pages, and anything else visual.

The person using this is usually not a designer and often not technical. Write to them in plain words, one question at a time, and never make them read a file to answer a question.

## What it produces

A folder called `<brand>-design/` holding two files that matter most:

- `DESIGN.md`: how the brand looks. Colors, type, spacing, shapes, and what it never does. Written in the open DESIGN.md format from Google Labs, so it also works in Claude Design, impeccable, Stitch and other tools.
- `PRODUCT.md`: who it's for, the point of view, why each choice was made, and the copy rules. Named so impeccable can read it too.

Plus format rules for the pieces they make most, the principles and tools it needs, a SKILL.md that makes the folder its own skill, a one-page visual guide to the brand they can look at or send to a designer, a kit for Canva, Adobe and other design tools (colors, fonts, logos, a swatch file and setup steps), and a test piece showing the difference. The files belong to the person.

**on-brand is used once per brand.** Its job is to produce the brand's own skill. After setup, that skill makes pieces, checks them and takes feedback by itself, in Claude, Codex or any tool that reads skills or `AGENTS.md`. Attaching DESIGN.md and PRODUCT.md to any chat still does most of the job.

## Say what's coming

At the start of `start`, before the first question, tell the person in a few plain lines what will happen and what they'll end up with. Cover:

- what they're getting: their own skill, a set of brand files any AI tool can use to make on-brand graphics
- how: you'll look at what they share, ask up to ten questions one at a time (short answers are fine), write the files, make a test piece, test the files in a fresh session that hasn't seen their brand, and fix what's off
- about half an hour, or longer if they're starting from scratch (see "Starting from scratch" in `reference/decide.md`)
- where it ends up: saved to their account as a skill (in claude.ai, under Customize > Skills), so it works in any chat or project. You'll walk them through saving it at the end.
- the scope: this is about how the brand looks, plus the few writing rules that affect graphics (how many words go on an image). It isn't a full voice or content guide.

For example:

> We're going to build a skill for your business: a set of brand files that any AI tool can use to make graphics that look like you. I'll look at what you share, then ask ten questions, one at a time. Short answers are fine. It takes about half an hour. At the end you'll have your own skill for social posts, emails, flyers and more, and I'll show you how to save it to your account so it works in any chat.
>
> One note: this is about how your brand looks. We'll cover a few writing rules that affect graphics, like how many words go on an image, but not your whole voice.

If they ask how it's saved partway through, answer then; don't make them wait for the end.

## Pick the mode

Read the request and pick one. If it's unclear and no system exists yet, start with `start`.

| The person wants to | Mode | Read |
| --- | --- | --- |
| Set up their brand from scratch or from a site | `start` | `reference/pull.md`, `reference/decide.md`, `reference/write.md`, then `reference/make.md` for the test piece, `reference/test.md` for the rebuild and break-it tests, `reference/evals.md` to save them as the brand's golden evals, and one round of feedback |
| Only extract a system from a site, guide or screenshots | `pull` | `reference/pull.md` |
| Make a social post, email, deck, PDF, flyer or web page with an existing system | `make` | `reference/make.md` and the matching file in `formats/` (social, email, slides, documents, web) |
| Tweak a piece themselves (change the words, switch colors, download) | `make`, editable | `reference/editing.md` and `templates/edit-post.html` |
| Edit a piece with several parts, swap assets from their library, or make something Claude already made editable | `make`, studio | `reference/studio.md`, `templates/studio.html` and the brand's `library/LIBRARY.md` |
| Make a short video (a promo, teaser, Reel or Story) they can edit and export | `make`, video studio | `reference/video.md`, `templates/video-studio.html`, `scripts/render_video.py` and the brand's `library/LIBRARY.md` |
| Check whether a piece fits the system | `check` | `reference/check.md` |
| Test whether a system holds up on its own (rebuild a piece from the files alone, try to break the rules) | `test` | `reference/test.md` |
| Rerun the brand's fixed tests after a change, or set them up | `evals` | `reference/evals.md` |
| Change a decision or add a new rule | `update` | `reference/update.md` |

**If the brand already has its own skill** (a folder with DESIGN.md, PRODUCT.md and a SKILL.md, made by on-brand or otherwise), that skill is the one to use for making pieces and updating rules. Say so in one line and follow its files. on-brand's own modes are for setting up a new brand or client, checking a piece against a system, or a bigger rework.

If the person attaches a DESIGN.md or PRODUCT.md without a skill around it, go straight to `make`, `check` or `update` with those files, and offer to wrap them into a skill (see `reference/write.md`).

## Where this is running

Work out the environment once and pick methods to match. Don't ask the person what environment they're in.

- **Claude Code, Codex or another agent with a shell and network:** you can run `scripts/extract_site.py` on a URL (and `scripts/measure_page.py` when Playwright is installed, to measure the page as it's drawn), save files to disk, and render HTML to PNG or PDF (see Output in `reference/make.md` for fallbacks when Playwright isn't installed). Permission prompts for running scripts or fetching pages are normal; if one is declined or blocked, say so and use the next method.
- **A browser tool (Claude in Chrome, the desktop app's browser):** you can paste `scripts/measure_page.js` into its JavaScript runner to measure layout on a live page, and take screenshots.
- **claude.ai:** you can run scripts in a sandbox that usually can't reach outside websites, and you can read attached PDFs and images. Ask for screenshots or a brand PDF instead of fetching the site, and deliver files as downloads (a zip for the folder).
- **No code tools at all:** run the interview in chat and write DESIGN.md and PRODUCT.md as text blocks the person copies and saves.

## How pieces are delivered

The interview asks how they want pieces: a finished image or PDF, an editable page, a PowerPoint or Word file, or a file to finish in Canva or Adobe. The answer goes in the brand's SKILL.md as a `Delivery:` line, and every piece follows it unless the request says otherwise. PowerPoint and Word files are built with the tool's own file skills where they exist (claude.ai has them), using the brand's exact tokens. Canva and Adobe both open a PDF or PowerPoint as an editable design when the person uploads it; Claude can't put files into those tools itself.

If they use the Small Business pack, the handover also passes a summary of the brand to its `brand-style` skill (see "The handover" in `reference/make.md`).

## Editable pieces

A piece can come back as an editable page: the person changes the words, switches between their own brand's color pairings and sizes, and downloads it. Whether to build one is set by the `Edit mode:` line in the brand's SKILL.md (`ask`, `always` or `never`; `ask` if the line is missing), which the interview asks about. If they'll use one, the editor is filled in for their brand during setup, so later pieces only change the words. `reference/editing.md` has the rules, including what to tell someone the first time they see one.

For pieces with more than one part, pieces that pull from the brand's library (logos, photos, patterns, ASCII art), or a piece that already exists, the editable page is a studio: the piece's parts in a rail, every line of words as a field, library assets in menus, named color pairings, versions, and downloads as PNG, PDF and HTML. `reference/studio.md` has the steps, including how to wrap a piece someone already made. Each brand folder gets its own copy of the studio rules, starter and library list, so it works in other tools without on-brand.

A short video is a video studio: scenes on a timeline, the words and picks as fields, motion as named choices the brand allows, a music bed from the library, and an MP4 export in the browser, with an honest note where a browser can't add sound and a script that renders the same frames with ffmpeg. `reference/video.md` has the steps and what each browser makes.

In claude.ai, the editable page is an artifact, which needs "Code execution and file creation" turned on (Settings > Capabilities; on Team and Enterprise plans an owner turns it on in Organization settings). Anywhere artifacts aren't available, hand the editor over as an .html file instead: it works fully when opened in any browser, download included.

## Specs change

Platform sizes and safe zones change. The social format file carries the date its specs were last checked and the steps to refresh them. Follow them before making social pieces, banners or platform headers.

## Rules that apply in every mode

- **Never invent brand facts.** If something is unknown, ask, or leave it out and say so. A detail suggested for copy (a reason, a name, a line about the place) gets listed after the piece for the person to confirm. Every extracted value carries how sure you are: exact, read from page, or estimated.
- **Evidence beats suggestions.** People accept most suggestions as written. Before suggesting a rule, check it against what you found, and name the evidence when they conflict. A habit seen in only one piece is a guess to confirm, not a rule.
- **Use another brand skill only if asked.** If the person already has a skill or files for this brand, don't use them to fill in setup answers unless the person asks; the point of setup is to hear it from them.
- **Confirm before writing.** Show a one-screen summary of decisions and wait for a yes or changes.
- **Check contrast** on every text and background pair with `scripts/contrast.py` when you can run code (4.5:1 for body text, 3:1 for large headlines). Flag failures and suggest the nearest passing shade from their palette. Without code, estimate and say it's an estimate. For HTML pieces, `scripts/check_piece.py` runs that check and the palette, font, shadow and spacing checks in one pass.
- **Only use fonts they're allowed to use:** Google Fonts, or files they own. Say which is which. If their site uses a paid font they haven't licensed for other uses, suggest the closest Google Font and label it as a stand-in. Fonts are always real files set as live text, never lettering drawn by an image model.
- **Whose brand is it?** Their own or a client's with permission is fine. For anyone else's site, treat it as reference: describe the feel and write an original system. Never copy another brand's logo, artwork, or exact palette and type pairing. The same goes for mood photos and screenshots: other businesses' logos, signs or packaging in them are reference for a feel, never something to put in a piece. And before styling a piece that belongs to someone else (a group they write for, a client's event), ask whose look it should follow.
- **Revise from the version they picked.** Once they've chosen a version, every change starts from that one. Change one thing at a time and keep the rest as it was, so they can see what each change did. Asking to see it on more formats isn't asking for a redesign: carry the chosen look across as it is.
- **Label placeholders.** A borrowed, cropped or stand-in image or wordmark in a preview gets a small "placeholder" label, so nobody mistakes it for a finished asset.
- **Check every piece against `reference/principles.md`** before showing it: one thing leads, the accent stays rare, alignment is deliberate, decoration has a job. The person's own system wins where they conflict.
- **Don't let AI defaults creep in.** No emoji in headings, no gradient blobs, no rounded cards everywhere just because, no stock phrases ("unlock", "elevate", "seamless"), no new colors outside the system.
- **Keep it short.** DESIGN.md under about 250 lines, PRODUCT.md under about 120. A non-designer should be able to read both in ten minutes.

## Voice

This skill covers copy rules tied to layout: how many words go on an image, what goes in a caption, case, punctuation and banned words. It is not a full voice guide. If the person has a voice or writing-style skill, follow it for longer copy and say so. If they want one, suggest building it separately.
