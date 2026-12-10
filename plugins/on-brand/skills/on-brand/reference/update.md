# Update: change a decision or add a rule

Systems drift when new decisions live only in one chat. This mode folds them back into the files.

Start by saying what's set now, in plain words ("Right now headlines are in the serif, in navy. What's changing?"), so someone changing one thing doesn't re-answer the rest.

1. **Find where it belongs.** A look decision (color, type, shape, layout) goes in DESIGN.md and tokens.css. A why, audience or copy decision goes in PRODUCT.md. A rule for one kind of piece goes in that file in `formats/`. A "never" goes in Do's and Don'ts.
2. **Confirm the wording** with the person in one line before changing anything.
3. **Layout fixes as relations.** When the fix is about layout (from a rebuild test or the person saying "that's too cramped"), write it as how the parts relate plus the number, the way `reference/write.md` says, not as a pixel value alone.
4. **Change the source first,** then anything that depends on it: a new color changes DESIGN.md's tokens and prose, tokens.css, and any format file that names colors.
5. **Re-check contrast** if a color changed.
6. **Log it.** Add a dated line under a "Changes" heading at the very end of DESIGN.md: `- 2026-11-20: added sage #8FA68E as a second background for seasonal posts.`
7. **Spec updates** (a platform changed a size): change the table in the format file, set its "Specs last checked" date to today, and log it the same way.
8. **Delivery and edit mode:** if they say "always make it editable", "ask me each time" or "stop offering", change the `Edit mode:` line in the brand's SKILL.md to `always`, `ask` or `never`. If they want pieces handed over differently ("decks as PowerPoint from now on"), change the `Delivery:` line. Tell them what changed.
9. **Who can change a "never".** Anyone can add or tighten a rule. Removing or loosening one of the Don'ts needs the brand owner's say-so (for a client's brand, the client's); log who decided in the Changes line.
10. **Changes apply from now on.** Never say pieces made before the change were updated. Offer to redo one if they want it.
11. **Keep the kit and the library in step.** A new approved asset (a photo, a pattern, a logo color) gets a row in `library/LIBRARY.md`; a retired one moves to "Not in the library on purpose". Re-run `scripts/embed_library.py` into `templates/studio.html` (and `templates/video-studio.html` if they have one). If a color, font or logo changed, update the brand's `kit/` folder (re-run `scripts/make_ase.py`, the sheet and the visual guide), and tell them to update their Canva or Adobe brand kit and, if they use it, the Small Business pack's brand-style.
12. **Deliver the updated files** the same way as `write`. In claude.ai, the save card Claude offers in the chat only updates SKILL.md. If the change touched only SKILL.md, the card is enough. If it touched other files too (DESIGN.md, PRODUCT.md, a format file, the editor, the examples), the card alone leaves those files saying the old thing. Hand over the updated folder as a zip and say it in one line: "The card saves the short version. Upload this zip to save everything: Customize > Skills, then replace the old one." If there's no card, give the zip the same way.
