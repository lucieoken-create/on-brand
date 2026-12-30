# on-brand

A skill that turns your brand into a design system your AI tools follow, then makes on-brand social posts, emails, decks, PDFs and web pages from it.

I built and tested it mostly with Claude, but it's meant to be portable. The skill and the system it writes for you are plain files, so they also work in Codex and other tools that read skills or `AGENTS.md`, and you can hand DESIGN.md to ChatGPT, Lovable or a designer. Where a step depends on Claude (claude.ai artifacts, the in-chat save card), the skill says so and gives the fallback.

> **Status: in testing.** This is a working draft (0.1.0). I'm running it on my own brand now, and the first tagged release comes after that. Expect changes, and tell me what breaks.

I'm Lucie Oken. I run [hijinx](https://hijinx.studio), and everything I make with AI starts from one design system: my site, my decks, my social posts, even my business card. AI makes things fast, but without a system everything looks like everyone else's. This skill is the process I used, packaged so you can do it for your own brand.

## What it does

1. **Pull.** It looks at what your brand already has: your website, a brand guide PDF, screenshots, or a design file from another tool. It tells you what it found and how sure it is about each value.
2. **Decide.** It asks you up to ten questions, one at a time, about the things no tool can see: who it's for, what each color is for, what your brand would never do, and how much text belongs on an image.
3. **Make.** It writes your system and makes a test post, once without the system and once with it, so you can see the difference. After that, ask for social posts and banners, email headers, slides, PDFs and flyers, or a web page, and they follow your rules. Anything else visual works too; it just doesn't have its own rules file yet.
4. **Tweak.** Any piece can come back as a studio, so you can make the small changes yourself instead of asking for another round. More below.

## Before and after

Each pair below is the same request with the same facts, made twice in fresh sessions. The left side had nothing else. The right side had a design system.

The left sides don't look bad, because AI's default taste keeps getting better. But it guessed at the look, and the guesses broke rules each brand has: colors outside the palette, the wrong type, decoration the brand would never use. It's clean work that could be anyone's.

I spent nearly three months on my hijinx design system: making things with it, reviewing every piece and feeding each correction back in. on-brand packages that process, from pulling what your brand already has to the questions, the close review and the tests, so you can skip most of those months and start from a system that already knows your rules.

![The same LinkedIn post made twice from the same request and facts. Left, Claude with no system: cream ground, coral circle, rounded cards, a bullet dot. Right, with the hijinx design system: grape and lavender, square corners, an amber highlight on the line that matters, ASCII art.](images/hijinx-before-after.jpg)

*hijinx, my studio. I built this system by hand before on-brand existed; on-brand is that process, packaged.*

![The same December email for Low Tide Goods, made twice. Left, no system: navy header, cream ground, terracotta labels, clip-art jars, centered text. Right, with its on-brand system: white paper, the tide ring in the corner, one photo, one soft blue panel for the hours.](images/low-tide-before-after.jpg)

*Low Tide Goods, a made-up shop I use for teaching. Its system was made with on-brand, and the right side also had the brand's files (logo, photos, fonts, the tide ring). The prompt, the facts and both results are in [examples/low-tide-email](examples/low-tide-email).*

## How this differs from Claude Design

Claude can already design things and hold a design system for you, right in a chat. on-brand works alongside that. The differences:

- **It asks before it builds.** Pulling colors and fonts from your files is the easy half. The half that makes work look like yours is judgment: what each color is for, what you'd never do, how many words belong on an image. on-brand gets that from you in about ten questions and writes it down.
- **It's made for marketing pieces.** Posts, banners, email headers, flyers and decks, with platform sizes and safe zones it keeps current.
- **The files are yours.** Two plain text files you can read, edit and take anywhere: Claude Code, another AI tool, a designer, or Claude's own design system setup.
- **It runs on a free plan.**

## Tweak what it makes: studio mode

Say you make a carousel with your design skill and it's 90% there. You could ask Claude for changes, and you can now comment right on what it made, but each fix is another round, and small ones (a word, a photo, a color swap) are faster to do yourself. So the design skill on-brand builds for you comes with studio mode. The finished piece opens with a plain panel beside it where you change the words, swap photos and logos from your approved library, switch between your brand's color pairings, resize it for each place you post, and download it. Every option in the panel is already in your system, so nothing you try can knock it off-brand.

In claude.ai a studio opens as an artifact next to the chat. Anywhere else it's a single .html file that works in any browser, so you can send it to a teammate who doesn't use Claude, and they can make their own edits and download the result. When you're done, save your edits as a small file and hand it back to Claude, and the next round starts from your version.

Studios come in three sizes:

Any single piece (a post, a banner, a flyer) can come back as an editable page. Change the words, switch between your own brand colors, pick a shape, download. Every option on the page is already in your system, so you can't knock it off-brand by exploring. You choose whether that happens every time, only when you say yes, or never, and if you'll use it, the editor is set up for your brand during setup. It doesn't save anything, so it works on every Claude plan. In claude.ai it opens as an artifact next to the chat (that needs "Code execution and file creation" turned on). Anywhere else, it comes as an .html file that works in any browser, download included.

For bigger pieces there's the full studio. It wraps anything made as a web page, including a piece Claude already made: a carousel, a run of slides, a set of email headers. Each part sits in a rail you can duplicate, hide, reorder and reset. Every line of words is a field, photos and logos come from menus of your approved assets (your folder keeps a short list of them, with a note on where each one goes), and colors come from your named pairings. Download a PNG of one part or all of them, a PDF, or the HTML. Save named versions in your browser, or save your edits as a small file you can open again anywhere, or hand back to Claude for the next round. Your brand's own skill carries the studio, so it works in Codex, Cursor or ChatGPT too: there it comes as an .html file you open in a browser.

Short videos get a video studio: scenes on a timeline you can scrub, retime, duplicate and reorder, with the same fields, menus and pairings. How words come in and how scenes change are named choices your brand allows, not sliders, and music comes from your library. Each scene lays itself out again for landscape, square, portrait and vertical, with the app's covered areas shown on vertical. Export makes an MP4 in Chrome, Edge and recent Safari. Browsers that can't add sound to an MP4 (Firefox, Chrome on Linux) say so and hand you the silent video and the sound separately, and a script renders the same frames into an MP4 with sound wherever Python and ffmpeg run.

## Take it to Canva, Adobe and Office

You choose how pieces come back: a finished image or PDF, an editable page, a PowerPoint or Word file, or a file to finish in Canva or Adobe (both open a PDF or PowerPoint as an editable design). Your folder also includes a kit for the tools you already use: your colors, fonts and logos on one sheet, a swatch file for Illustrator, Photoshop and InDesign, and steps for setting up a Canva or Adobe Express brand kit. If you use Claude's Small Business pack, it can hand your brand's colors and logo to that pack's brand-style skill, so its reports match too.

## What you get

A folder for your brand. The two files that matter most:

- **DESIGN.md:** how your brand looks. Colors and their jobs, type, spacing, shapes, and your never-list. It uses the open [DESIGN.md format](https://github.com/google-labs-code/design.md) from Google Labs, so it also works with Claude's own design tools, impeccable, Stitch and others.
- **PRODUCT.md:** who it's for, why it looks the way it does, and your copy rules.

Plus a one-page visual guide to your brand (to keep, or send to a designer or printer), size and layout rules for the things you make most, the checks every piece goes through, and a skill file that makes the whole folder your brand's own skill. Social platforms change their sizes often, so your social rules carry the date they were last checked, and Claude looks up the current specs when they're out of date. The files are yours. They work even without this skill: attach them to any chat and most of the job is done.

## After setup: your own skill

You use on-brand once per brand. What it hands you at the end is your brand's own skill, installed where you work:

1. **on-brand, once:** it looks at what you have, asks its questions, writes your files, makes a test piece, tests the files in a fresh session that has never seen your brand, and takes one round of feedback.
2. **The handover:** your system is installed as its own skill (say, `low-tide-goods-design`; Low Tide Goods is a made-up shop I use to test on-brand, not a real brand).
3. **From then on, your skill:** ask for what you want ("Make a LinkedIn post for our workshop on Dec 6") without mentioning on-brand. When something looks off, say so, and your skill writes the fix into your files.

Your skill doesn't need on-brand to keep working. It carries its own checks and its own update steps, and it works in Claude, Codex, and other tools that read skills or `AGENTS.md`. Come back to on-brand to set up another brand or a client, or for a bigger rework.

## Four ways to use it

**1. Claude Code.** Start Claude Code in Terminal (`claude`), then run:

```
/plugin marketplace add lucieoken-create/on-brand
/plugin install on-brand@on-brand
```

This is the most precise route: it reads your site's code for exact colors and fonts.

**2. Upload it to claude.ai.** Coming with the first release, once testing is done: a single `on-brand.zip` on the [releases page](https://github.com/lucieoken-create/on-brand/releases). Until then, use route 1, 3 or 4. When the zip is there: in claude.ai, go to Customize, then Skills, click +, then Create skill, then Upload a skill, and choose the zip. Skills work on every plan, as long as "Code execution and file creation" is on in Settings, then Capabilities (newer layouts call it "Create and edit files"). On Enterprise, an owner has to turn on Skills for the organization first, and can turn off skills that members create. A skill you upload to claude.ai also loads in Claude Code when you sign in with the same account.

**3. Codex.** Copy the `plugins/on-brand/skills/on-brand` folder into your Codex skills folder (`~/.codex/skills/on-brand/`), or into the repo you're working in, and ask Codex to use on-brand. The scripts are plain Python, and the system it writes includes an `AGENTS.md` so Codex follows it afterwards. <!-- Check the current Codex skills path before release. -->

**4. No install.** Copy the prompts in [start-prompt.md](start-prompt.md) into a new chat. You get the same interview and the same two files, without installing anything. Use this if your company account doesn't allow custom skills.

## Use it

Once it's installed, say:

```
Use on-brand to set up my brand. My website is example.com.
```

In claude.ai, attach screenshots of your site or a brand guide PDF instead of a link. Claude can read the words on a page from a link, but not its colors and fonts.

## What to give it

Less than you'd think, as long as you choose it:

- **Where your brand is defined today:** your website, your current brand guide, or a design file. Just the latest version.
- **Three to five recent things you've made that feel most like you now,** ideally one of each thing you make most (a post, a deck, a PDF). Your site shows your colors and fonts; your work shows how you use them, and that's where most of the rules come from.
- **Optional:** one piece that feels off or out of date, so it knows what to avoid.
- **Your asset folder,** if you have one: logos, illustrations, patterns, fonts. If it's in Google Drive, Notion or Dropbox and that's connected, point it to the one folder; it'll list what's there and check with you before reading.

**Haven't made much yet?** That's fine. A logo, a palette you picked, photos of your shop or packaging, a few mood pictures, and a brand you like the look of (and one you don't) are enough. The interview does more of the work, and it shows you options to pick from instead of asking you to describe them.

**Starting from nothing?** Bring three to five things you like the look of (a café, a book cover, a sign) and one thing you want to make. It shows you two or three directions on that piece, you pick one, and it builds from there. This takes longer than half an hour. It sets you up with colors, fonts and rules, but it doesn't design a logo, illustrations or animation; those get listed as open, for a designer or a later session. Stopping with just the visual guide is a fine finish too.

Skip the archive. Three years of posts or every version of your guidelines carries old decisions along with the current ones, and the system comes out blurrier for it.

## What to expect

One run gets your foundations right: your colors and what each one is for, your fonts, spacing and shapes, your never-list and your copy rules. It won't know what you've learned from making things: how your decks differ from your posts, the fix for a PDF that rendered badly, the layout you settled on after three rounds with a client. Those come from use. When something looks off, say so, and the skill writes the fix into your system so it holds next time. That's how it goes from a good start to yours.

When I tested it on my own brand, one afternoon matched the foundations of the design system I'd spent months refining. Most of what was missing were production details that only shipping real work teaches.

After setup:

```
Use my brand system to make an Instagram post for our holiday open house, Saturday Dec 6, 2 to 6pm.
```

```
Check this flyer against my brand system.
```

## Using it for your website

Your design system works for your site too, in three ways:

- **Hand it to your website tool.** If you build with Lovable, Claude Code or another AI builder, give it your DESIGN.md and `tokens.css` so the site follows the same rules as your posts.
- **Set up a site builder.** On Squarespace, Wix, Shopify or Webflow, ask Claude to turn your system into that builder's color, font and spacing settings.
- **Make one page or one part of a page.** A landing page for an event, a link-in-bio page, or a single section such as a signup block, a pricing table or a header.

It doesn't build or manage a whole site. For that, use your system with a tool made for it; [impeccable](https://github.com/pbakaus/impeccable) is a good one if you work in code.

## What keeps it from looking like AI

The skill carries sixteen rules I check on everything I make, and it runs each piece against them before showing it to you: one thing leads, the accent color stays rare, the headline says something specific, decoration needs a job, alignment is deliberate, type has a fixed hierarchy, space shows what belongs together, line breaks keep phrases whole, and everything is precise to the pixel. Alignment is the note I give most often on a first pass from any AI tool. The full list is in [`reference/principles.md`](plugins/on-brand/skills/on-brand/reference/principles.md). Your own system wins wherever it disagrees with mine.

## Where I look

Two of the interview questions are hard to answer cold: what your brand should feel like, and what it would never do. It helps to look at a lot of good work first and notice what you're drawn to. I keep a public list of the places I go for that, with the design skills and references I use most: [Where I look: inspo and resources for AI-assisted design](https://hijinx-studio.notion.site/design-resources).

## Good to know

- **It works best where Claude can show you pieces as it builds them:** claude.ai with "Code execution and file creation" turned on, or Claude Code. In tools that can't show you pieces, the interview still works, but choosing a look takes more back-and-forth.
- **Some values are estimates.** Colors read from screenshots shift, and fonts can only be matched by eye. The skill marks these. Swap in exact values from your brand files when you can.
- **Use it on your own brand,** or a client's with permission. Point it at someone else's site and it treats it as inspiration and writes an original system. It won't copy another brand's logo or exact look.
- **Fonts:** it uses Google Fonts or font files you own, and tells you which. If your site uses a paid font, it suggests a free stand-in and labels it.
- **Already have a skill for your brand?** It names your system `<brand>-design` and checks first that the name is free, so it won't overwrite or clash with a skill you've built. Run setup in a fresh project so the old skill doesn't fill in answers for you.
- **It covers copy rules, not your whole voice.** Word limits, case, punctuation and banned words, yes. For how you sound in longer writing, pair it with a voice or writing-style skill.

## Updates

This repo is the source of truth. When I update the skill, the version number and changes are listed below. Claude Code users get updates through the plugin; claude.ai users download the new zip and upload it again. Your own DESIGN.md and PRODUCT.md never change when the skill does.

**1.1.0** (December 2026), from the first full test run: asks for recent work and an asset folder, not just a website; checks its suggestions against what it found; asks whether rules change between outputs; asks for color names, every tint, and how your web address is written; offers style names to react to; two new rules (type hierarchy, pixel precision); a rule for illustrations on color; fixes to the site extractor (pages read twice, shadows, logo, self-hosted Google Fonts, illustration folders); headless Chrome and PDF rendering fallbacks; a name check before writing; setup now ends after one round of feedback and a handover that installs your brand's own skill; that skill now works without on-brand (it carries the principles, contrast checker, editing rules and update steps). From the second test run (a new shop with no website and nothing made yet): a path for brands with light materials; one "use it or just for the feel?" question for everything shared; every interview question says which number it is and what it decides; visual choices shown side by side instead of described; questions about the story behind the name and logo, calm palettes with no pop color, printing, and whether you want editable pieces; a plain intro that says what you'll end up with and where it's saved; the editor is filled in for your brand during setup, has a mark and a date tag, lays out each shape on its own, warns when words run into the footer, and downloads inside a claude.ai artifact; fonts ship in your folder; organic Story safe zones; your skill never points to files outside its folder. Then, from comparing with Claude's Small Business pack: asks how you want pieces delivered (image, editable page, PowerPoint or Word, or a file for Canva or Adobe) and remembers it; shows a quick sample with your summary before writing; a kit for Canva and Adobe with a swatch file (new `make_ase.py`); a handoff to the Small Business pack's brand-style; updates start by saying what's set now, and never claim old pieces changed; "skip" is always an answer. From the third test run (a personal brand started from nothing): asks for one thing you want to make and tries every choice on it; a bounded path for starting from scratch (things to react to, two or three directions, pick one, try it on a second format), with logo, illustration and motion left as open decisions; reactions noted detail by detail; changes start from the version you picked, one at a time; fonts shown as real, labeled files across the whole type set; placeholders labeled; a second format in the test; opens the actual file before handing it over; a one-page visual guide in every kit, and stopping with just the guide is a valid finish. From the standalone Low Tide test: suggested details in captions get listed for you to confirm; the interview asks how you write times and hours; in claude.ai, your skill tells you when the save card is enough and when to upload the full zip.

**1.2.0** (December 2026), testing and measuring: a new test at the end of setup (`reference/test.md`). A fresh session with only your folder rebuilds one of your real pieces from its words, the two get compared side by side and the gaps written into your files, then it tries to talk the system out of its own rules. Your skill now says that removing a never needs the brand owner's say-so. Also new: `measure_page.py` (and `measure_page.js` for browser tools) measures a site as it's drawn (content width, column splits, headline size next to the screen, section spacing) so layout rules start from numbers, and the rebuild test compares those numbers too. And `check_piece.py` checks an HTML piece against your DESIGN.md (off-palette colors, other fonts, shadows, gradients, failing contrast, sizes and spacing your system never mentions); your skill gets a copy. Layout rules are now written as how parts relate, with one number, and only where a tool would get it wrong otherwise.

**1.2.0, golden evals:** each brand gets a fixed set of test requests and a scorecard (`reference/evals.md`, `templates/evals.md`, saved in your folder as `evals/golden.md`), seeded from real past and upcoming requests, with a case added when a new kind of request keeps coming back. Rerun them after any change to your system with the new `evals` mode.

**1.2.0, studios:** a studio for pieces with more than one part, or pieces that already exist (`reference/studio.md`, `templates/studio.html`): parts you can duplicate, hide, reorder and reset, words as fields, a per-part color override, library menus, named versions, an edits file that works anywhere, and PNG, PDF and HTML downloads. Each brand folder gets a library list (`library/LIBRARY.md`) and `embed_library.py` writes it into a studio.

**1.2.0, video studio:** short videos as scenes on a timeline (`reference/video.md`, `templates/video-studio.html`): six neutral scene types, motion as named choices from a new Motion line in DESIGN.md, a music bed from the library (new `audio` kind), stills of any scene, and video export that says what each browser can make. `render_video.py` renders a studio or a saved edits file to an MP4 with sound using ffmpeg.

**Next release:** two new rules in the principles (space shows what belongs together, line breaks keep phrases whole) and tighter ones on competing buttons, centered text and font weights. The check mode looks for the new ones too.

**0.1.0** (November 2026): working draft, in testing. Not yet released.

## What's next

- **Now:** the design system and pieces made from it.
- **Now:** edit mode, studios and the video studio, described above.
- **Later:** a brand home page that puts your guide, library and starting layouts in one place.

## Credits

on-brand stands on other people's work:

- The [DESIGN.md format](https://github.com/google-labs-code/design.md) from Google Labs (Apache 2.0).
- [impeccable](https://github.com/pbakaus/impeccable) by Paul Bakaus, for the idea of keeping strategy (PRODUCT.md) separate from visuals (DESIGN.md). If you build websites, use it.
- [jezweb's design-system skill](https://github.com/jezweb/claude-skills), for the order to look for colors and fonts in a site's code, and for checking the result with a test piece.
- [extract-taste](https://github.com/ibelick/skills) by Julien Thibeaut (ibelick, MIT), for comparing a rebuild with its source side by side in a fixed order, and for writing layout as proportions rather than positions.
- ["7 signs of bad design"](https://www.instagram.com/p/DhahumQIxz1/) by ohneis652, for the prompts behind the rules on grouping, line breaks, competing buttons, centered text and font weights.
- Anthropic's skill-creator, which I used to build and test this.

No text from these projects is copied here.

## License

MIT. Use it, change it, share it.
