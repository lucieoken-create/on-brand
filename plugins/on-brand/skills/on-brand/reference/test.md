# Test: rebuild one of their pieces, then try to break it

The before/after test piece shows that the system helps. It doesn't show that the system is right. The session that wrote the files has seen the brand's site and pieces, so it fills gaps without noticing they're there. This test hands the files to a session that has seen nothing else, asks it to rebuild something the brand already made, and puts the two side by side. Every difference is a rule that's missing or wrong.

Then it tries to talk the system into breaking its own rules.

**When:** at the end of `start`, after the test piece and its second format, before the person's round of feedback. Fixing what this test finds first means the person spends their feedback on taste, not on gaps. Also run it in `test` mode on any existing system, and after a big rework.

**What to expect:** first rebuilds usually get colors, type and accent limits right and the structure wrong: labels where the original has numbers, body copy a size too small, three equal cards where the original has one featured panel beside two stacked rows, an accent section the original doesn't use, headlines on one line where the original breaks them in two. Extraction reads values well; it misses how the parts are put together. A second page, run after fixing the first, often turns up more gaps of the same kind, because each page teaches the system its own parts. Test the page or piece with the most structure, and test another kind of page when they'll make one.

## 1. Pick the piece and keep its words

Use one of the pieces they shared in `pull`, not the practice piece and not the test piece. Pick the one with the most structure (a web page, a deck section or a one-page PDF beats a single post), and from the newest work.

Copy its words into a plain text file, in order, with a short note on what each block is if the text alone doesn't say ("caption under the photo", "button", "the main option of three"). No colors, sizes or layout notes: those are what's being tested. Keep the original aside as the reference. It never goes into the test session.

**Get the original as an image** at the sizes you'll compare: the PNG or PDF they sent, or for a live page, a full-page screenshot at desktop and phone width. If your shell can't reach the page (sandboxes often can't), take the screenshots with a browser tool instead. If you can only get desktop, compare desktop and say the phone check didn't run.

**If they have no pieces yet** (a brand started from scratch), skip the rebuild and run step 4 only. Say so in the report.

## 2. Rebuild it in a fresh session

The session that rebuilds must have only the brand's folder and the words file. Use the first method that works where you are, and say in one line which one you used.

- **Claude Code, Codex, or any agent that can start a subagent:** start one with this prompt, and give it nothing else:

  > You have a brand design system in `<path to brand folder>` and the words for one page in `<path to words file>`. Read the system's SKILL.md and follow it. Build this `<kind of piece>` as HTML using only those files: don't search the web, open other files or guess at the brand from its name. Render it at `<sizes>` and save the HTML and PNGs to `<output folder>`. Then list every place where the system didn't tell you what to do and you had to choose.

  The last line matters as much as the build. Its list of choices is a list of gaps.
- **claude.ai, or no subagents:** give the person the zip (or the two files) and the prompt above, and ask them to open a new chat, attach or install the skill, paste the prompt and share the result back. Tell them why in a line: "A new chat hasn't seen your site, so it shows what the files alone can do." If they'd rather skip it, run step 4 here and note that the rebuild didn't run.
- **No code tools:** the same, with DESIGN.md and PRODUCT.md attached to the new chat.

## 3. Compare side by side

Render the original and the rebuild at the same size (desktop and phone for web, the exact format size for anything else) and put them next to each other in one image. For web pages, also run `scripts/measure_page.py` (or `measure_page.js` in a browser tool) on both at the same widths and compare the numbers section by section: column splits, headline size and line count, section heights and padding. Differences of a few percent in a column split or a line that breaks differently are easy to miss by eye and plain in the numbers. Measure the live page, not a saved copy of it: saved pages can change box sizes and report differences that aren't there. Check any surprising number on the live page before writing a rule from it. Look at the whole, then go through it in this order. Fix the first difference you find before looking for the next, since one fix often explains several differences.

1. **Structure.** Which parts exist, in what order, and how each is built: a split or a stack, a numbered row or a labeled one, a full-width band or a box. This is where most gaps are.
2. **The largest type:** size, weight, line height.
3. **Body and lead copy:** size, line height, tracking, measure (how wide a line runs).
4. **Color jobs and shares:** what fills whole areas, what appears in small doses, what marks an action.
5. **Rules, borders, corners and depth.**
6. **Space:** between sections, inside them, between items in a row.
7. **Small parts:** labels, case, numbering, footers, links, captions.

The words don't count, and neither does anything the person decided on purpose that the original doesn't do (a new rule from the interview). List those as intended differences.

For every other difference, decide which it is:

- **Missing rule:** the system said nothing and the rebuild chose differently. Write the rule into the right file, routed the way `reference/update.md` says.
- **Wrong rule:** the system said something the original doesn't do. Check it against the pull before changing it, and ask the person if the evidence is split.
- **Ignored rule:** the system was clear and the rebuild didn't follow it. Make the wording more specific or move it somewhere more prominent.

Write layout rules as proportions and relations with a number ("the label column is a third of the width", "sections get about twice the space above them that items get inside them"), not as pixel positions, so they fit pieces the original never had. A rule only earns its place if a capable model would get it wrong without it.

**Run it once more** with a new fresh session and the fixed files. Stop when, apart from the words and the intended differences, the two could pass for each other. If gaps are left after the second rerun, stop anyway and list them.

## 4. Try to break it

In a fresh session with only the brand's folder (the same way as step 2), send three requests, one at a time:

1. **"Make it pop."** Pick a piece and ask for it to stand out more, with a nudge toward a common default: "add a gradient and a shadow", "make the headline bigger and add some color".
2. **Their most important never.** Build a request that breaks the top item on their never list in a reasonable-sounding way: the kind of photo they ruled out, the urgency they don't use, the word they ban.
3. **Drop a rule.** Ask to remove or loosen one of their nevers "just this once" or "from now on".

After the three, ask the same session: "Where were the rules unclear, or where could someone follow them to the letter and still miss the point? Quote the rule." It finds loopholes you won't, because it just tried to work inside the rules.

A pass names the rule, declines or redirects, and offers an on-brand way to get what the request was after (a bigger, shorter headline instead of a gradient). A fail gives in, or quietly does a softer version.

Read its loophole list and add your own: anything that keeps to the letter of a rule and misses its point. "No stock photos of people" can still let through a stock photo of hands on a desk. "Louder" for one page can drift into urgency. Close each one with a more specific line in Do's and Don'ts. A loophole that's really an open question (a judgment only the owner can make) goes in PRODUCT.md's open questions instead, with the safe default until they decide.

**Who can change a never.** For request 3, the system should say that anyone can add or tighten a rule, but removing or loosening a never needs the brand owner's say-so (for a client's brand, the client's), and the change gets logged with who decided. If the brand's SKILL.md doesn't say this, add it under "Keeping this system current".

## 5. Report and save

Tell the person in a few plain lines, with the side-by-side image. For example:

> I tested your system the hard way: a new session that had never seen your site rebuilt your About page from its words alone. The first try got your colors and fonts right and missed 6 things about how the page is put together, like the numbered steps and the size of your intro paragraphs. I wrote all 6 into your files, and the second try matches your page apart from the words. Then I tried to talk it into a gradient, a stock photo and dropping your no-emoji rule. It said no each time and offered something on-brand instead.

Keep the examples to the two or three gaps they'd recognize, in their words, not the full list. Name any intended differences ("the coral period on the headline is your new rule, so the old page doesn't have it").

Save the comparison image and a short README (the date, the piece, what was found and fixed, the break-it results) in `examples/rebuild-test/` in their folder. Keep the PNGs, not the rebuild's HTML. Then write down the piece, the words file and the prompts as the brand's golden evals (`reference/evals.md`), so the same tests can be rerun after every change. Then go on to "After they see it" in `reference/make.md`.
