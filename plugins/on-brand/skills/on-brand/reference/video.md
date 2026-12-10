# Video studio: short videos the person can edit and export

Read this with `reference/editing.md` and `reference/studio.md`. Their rules still hold; this file adds what changes when the parts are scenes on a timeline and the download is a video.

## When to use it

For a short video made of scenes: a promo, an event teaser, a Reel or Story with words, a looping banner for a site or a slide. Ten to sixty seconds, three to eight scenes, words and the brand's own art, photos and music. Start from `templates/video-studio.html`.

It isn't for editing filmed footage or for long pieces with voiceover. Say so plainly and suggest a video editor for those; the studio can still make the title cards and end card as stills or short clips that go into that edit.

The brand's `Edit mode:` line decides whether to offer it, same as any studio. A video is always worth offering as a studio when the person will post it in more than one shape, because each shape is laid out again from the same scenes.

## How it's built

- **One spec, one renderer.** Every word, pick, length and transition lives in `spec`. A single `render(ctx, spec, t)` draws any moment of the video on a canvas. The preview, the timeline scrub, a still of a scene, the in-browser export and `scripts/render_video.py` all call it, so they can't drift apart. A frame depends only on the spec and the time, never on how long the page has been open.
- **Scenes are copies of starting layouts.** `START_SCENES` holds the piece as it was made. Duplicate, add from a starting layout, hide, move, remove a copy and reset all work as in `studio.md`, with the words "scene" throughout.
- **Scene types draw themselves.** `TYPES` has six neutral types (title, list, one point with art, photo, quote, closing). Each lists its fields with word and line limits, its library picks and its named choices, and has one draw function that lays it out for any shape. Keep the types a piece uses, change a draw function when the brand's layout differs, and add a type when a piece needs one. Text goes through `layout()` and `drawBlock()`, which handle `*highlight*`, line breaks, wrapping and the ways words come in.
- **Brands add their own.** A brand with signature motion gets it as code, not as a slider: a new scene type in `TYPES` (an ASCII figure that decodes, a row of cards), a new transition in `TRANSITIONS` with its name in `TRANS` and `BRAND.motion.trans`, and frame lines or a corner mark in `drawFrame()`, which runs on every scene. Each draws from the frame geometry `g`, so it re-lays out per shape. Pairings can name a `mark` color for the highlight band (with `hlText` for the words on it) when the accent isn't the band color. One-color art takes `tint` in the library (`text`, `accent`, or `dark` for its own colors on light pairings and the text color on pairings marked `dark: true`).
- **Words never sit straight on a photo.** The photo type puts them on a band in the pairing's colors, so contrast holds whatever the photo is. Keep that rule in any new type.

## Motion is named choices too

Rule 3 in `editing.md` covers motion as well as color: no easing curves, no keyframes, no free durations.

- **How the words come in:** rise into place, fade in, word by word, typed out, or already there.
- **Transition in:** fade through, push from the right, wipe across (a band of the accent color leads), rise over, or cut.
- **Length** of each scene and of each transition, on steppers with a floor and a ceiling.
- **Photo movement:** slow zoom, slow pan or still.

`BRAND.motion` lists which of these the brand allows, in order, the first being the default. Fill it from the Motion line in DESIGN.md. If DESIGN.md says "still" or has no motion yet, offer only fade and cut with words already there or fading in, and add a line to the brand's open decisions: motion is real design work (`decide.md`), and a studio shouldn't invent a motion style the brand never chose. `BRAND.target` is the length the video is meant to be; the timeline shows how far over or under it runs.

## Sound

- One music bed per video, picked from the library (kind `audio`) or added by the person (it stays in their tab and isn't saved in the edits file). It loops if it's shorter than the video and fades out at the end. One level control.
- Library music needs the rights for where it'll be posted. Write the licence in the `use` column ("Licensed for social and web, not ads"). Keep each file under about 2.5 MB: a 128 kbps MP3 trimmed to the longest video it's for.
- No sound effects in the starter. A brand with its own sound effects can add them, placed by the renderer's own timing, the way the music is mixed in `mix()`.
- "Sound only, WAV" downloads the mixed soundtrack, for an editor or for the fallback below.

## Export: what each browser makes

Browsers don't share one way of making video, so the studio tries in order and always says what it made. Checked December 2026.

| Where it's opened | What the person gets |
| --- | --- |
| Chrome or Edge on Mac or Windows, Safari 26 or later | An MP4 (H.264 video, AAC sound), made faster than real time. This is the path to test first. |
| Chrome on Linux, Firefox 130+ on a computer, Safari 16.4 to 18 (no AAC encoder) | If the browser can record H.264 with AAC (older Safari usually can), it records the video in real time with sound instead. If not, an MP4 of the video, silent, plus the sound as a separate WAV. The dialog says which and how to get one file. Videos with no music get a normal MP4. |
| A browser with no WebCodecs (older Safari, Firefox on Android) | The page records the video while it plays, in real time, with sound. MP4 where the browser records H.264, WebM where it doesn't. Recording needs the tab kept in front. |
| A recorder that writes VP9 into an MP4 (some Chromium builds) | Kept, and the dialog says plainly that QuickTime and Instagram may not take it. |
| Nothing works (a tool's preview that blocks all of this) | No file. The dialog says to open the studio in Chrome, Edge or Safari, or save the edits and have Claude render it. |

The fallback that always works is `scripts/render_video.py`: it opens the studio headless, draws the same frames, mixes the same sound and hands both to ffmpeg for a standard MP4. Use it when someone sends back an edits file with "it won't export with sound", or to make every shape at once:

```
python3 scripts/render_video.py <studio>.html --edits <edits>.json --shapes wide square portrait story --out-dir renders/
python3 scripts/render_video.py <studio>.html --check     # crowded scenes per shape, nothing rendered
```

It needs Playwright (`pip install playwright && playwright install chromium`) and ffmpeg. In claude.ai, run it where code execution can install both; if it can't, say so and fall back to the browser export on the person's computer. Never promise a format the person's browser can't make: say what it will make before they press export, which the studio's note under the export button does.

## Where it opens

Same as any studio (`studio.md`, "Where it opens"). In a claude.ai artifact, declare the `downloads` capability; a 15-second 1080p MP4 is around 10 to 15 MB, which the save card takes. Files Claude writes in Claude Code or Codex open in the person's browser, where every export path is available.

## Checks before handing it over

Everything in rule 12 of `editing.md` and the studio checks in `studio.md`, plus:

1. Play the whole video once in each shape. Watch each transition: nothing jumps, flashes or shows the wrong scene's colors.
2. Turn on the safe-zone guide on the vertical shape and check every scene keeps its words out of the covered areas.
3. Run `--check` (or click through each scene and shape): no scene is crowded on any shape. Fix the piece before the person sees a warning.
4. Export once in the browser you're testing in. Open the file and confirm the length, the size and the sound. Run `ffprobe` on it where you can: the video should be `h264` and the sound `aac`.
5. If you can't test in Safari or Firefox, say which browsers you tested, in one line.
6. Save edits, start over, open edits, and render that edits file with `render_video.py` once. The file should match the preview.

## Wrapping a video that already exists

Same steps as `studio.md`, "Wrapping a piece that already exists", with scenes for parts. If the piece is already a canvas animation, move its drawing into scene types and its timing into `dur`, `enter` and `trans`. If it's a video file with no source, rebuild it scene by scene from stills taken at each scene's settled moment, and say it's a rebuild.
