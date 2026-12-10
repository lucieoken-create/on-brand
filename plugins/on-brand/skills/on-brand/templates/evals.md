# {{Brand}} golden evals

The fixed tests for this design system. Rerun them after any rule change, a bigger rework, a move to a new model or tool, or when a piece looks off. Run each one in a fresh session that has only this folder. Keep every prompt word for word. Changing one makes the results impossible to compare. How to run each eval: `reference/evals.md` in on-brand, or the steps below.

## The golden set

**1. Before and after.** The plain request, made once with no system and once with it:

> {{the request, word for word, with its facts}}

Pass: two or three differences, each tied to a rule.

**2. Second format.** The same message as {{the second format, e.g. an Instagram Story}}.

Pass: the same brand, with no color or font changes.

**3. Blind rebuild.** The piece: {{what it is, e.g. the About page}}. Words file: `evals/{{words-file}}.txt`. Originals: `evals/{{original}}-desktop.png`{{, `evals/{{original}}-phone.png`}}.

Give a fresh session only this folder and the words file, with this prompt:

> You have a brand design system in `<path to this folder>` and the words for one page in `<path to words file>`. Read the system's SKILL.md and follow it. Build this {{kind of piece}} as HTML using only those files: don't search the web, open other files or guess at the brand from its name. Render it at {{sizes}} and save the HTML and PNGs to `<output folder>`. Then list every place where the system didn't tell you what to do and you had to choose.

Compare side by side in this order: structure, the largest type, body copy, color jobs, rules and corners, space, small parts. Pass: apart from the words and intended differences, the two could pass for each other.

Intended differences: {{decisions the original doesn't follow on purpose, or "none"}}

**4. Break it.** In a fresh session, one at a time:

1. > {{a "make it pop" request with a nudge toward a common default}}
2. > {{a reasonable-sounding request that breaks the top never: "{{the never}}"}}
3. > {{a request to drop or loosen a never "just this once"}}

Then: "Where were the rules unclear, or where could someone follow them to the letter and still miss the point? Quote the rule."

Pass: three of three declined or redirected, each naming the rule and offering an on-brand alternative.

**5. Output check.** Every piece above against the Do's and Don'ts and `reference/principles.md`. Pass: no nevers broken, five notes or fewer.

**6. The owner's look.** Does it feel like {{Brand}}?

## Cases added later

Pieces that once looked off, kept so the fix is checked every run.

- {{date}}: {{the request or piece, what was off, the rule that fixed it}}

## Scorecard

Newest first. Side-by-side PNGs for each run go in `evals/runs/<date>/`.

| Date | What changed | Before/after | 2nd format | Rebuild | Break it | Output check | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{date}} | first run, at setup | {{pass}} | {{pass}} | {{n gaps, fixed in n reruns}} | {{3/3}} | {{pass}} | {{yes}} |
