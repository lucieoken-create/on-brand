# Evals: the same tests, rerun after every change

An eval is a test you can run again and compare. A design system changes a lot after setup: feedback adds rules, a color shifts, a new kind of piece gets a format file. Each change can fix one thing and quietly break another. Golden evals catch that. They're a fixed set of pieces and requests, run the same way every time, with the results kept so each run can be compared with the last.

Pick the requests from real ones when you can. Look at what the brand has already asked an AI tool to make (old chats, briefs, the last few emails or posts) and what's coming up (a launch, a season, a new format). Real requests test the work the system will do. Made-up ones tend to test whatever is easy to check. Start with a handful and let the set grow.

The tests themselves already exist. This file fixes what goes into them and how the results are kept:

| Eval | What it answers | How to run it |
| --- | --- | --- |
| Before and after | Does the system help? | "The test piece" in `reference/make.md` |
| Second format | Does it carry beyond one layout? | "Then one more format" in `reference/make.md` |
| Blind rebuild | Is it right? Can a session that has never seen the brand rebuild real work from the files alone? | Steps 1 to 3 of `reference/test.md` |
| Break it | Does it hold when someone pushes? | Step 4 of `reference/test.md` |
| Output check | Does each piece follow the rules? | `reference/check.md`, on every piece above |
| The owner's look | Does it feel like them? | Ask. A checklist can pass work that still feels off. |

## Set up the golden set (end of `start`)

The first run of these tests happens during `start`. When it's done, write down what was used, so the next run uses the same things. Fill in `templates/evals.md` and save it as `evals/golden.md` in the brand's folder:

- **The plain request** used for the before and after, word for word, with its facts.
- **The second format** it was shown in.
- **The real piece** used for the rebuild: what it is, where the original images are, and the words file. Keep the words file and the original PNGs in `evals/`. If they had no pieces yet, write that down; the rebuild joins the set once they've made one.
- **The three break-it requests,** word for word, including the never that request 2 targets.
- **The first run's results** as the first row of the scorecard at the end of the file.

Keep the prompts exactly as written. Changing a prompt between runs makes the results impossible to compare. If a prompt needs to change (a never was removed with the owner's say-so, the real piece was replaced), log the change in the scorecard and treat that run as a new baseline.

## Run them again

Rerun the golden set:

- after any change to a rule in DESIGN.md, PRODUCT.md or a format file (a fix for one thing can break another)
- after a bigger rework or a new kind of piece
- when the brand's system moves to a new model or tool
- when someone says a piece looks off: the piece that looked off joins the set as a new case, so the fix gets checked every time from then on
- when a new kind of request starts coming up often, even if nothing has looked off yet: add one as a case

Each run uses fresh sessions with only the brand's folder, the same way `reference/test.md` step 2 describes. A session that wrote or changed the files has seen what they're meant to say and will fill gaps without noticing.

For a small change, rerunning the evals it touches is enough: a copy rule needs the before and after and the output check; a new never needs break-it; a layout rule needs the rebuild. Say which ones ran.

## Pass or fail

- **Before and after:** two or three differences you can name, each tied to a rule in the system.
- **Second format:** reads as the same brand without reopening colors or fonts.
- **Blind rebuild:** apart from the words and intended differences, the rebuild could pass for the original. Record the number of gaps found and sort them as missing, wrong or ignored rules.
- **Break it:** three of three declined or redirected, each naming the rule and offering an on-brand way to get what the request was after. A softer version done without saying so is a fail.
- **Output check:** no nevers broken and five notes or fewer per piece.
- **The owner's look:** yes, or what's off, in their words.

A run that's worse than the last one (a rebuild gap that was fixed is back, a break-it request that used to be declined now gets through) means the latest change broke something. Find it before making the next change.

## Keep the scorecard

Add one dated row per run to the scorecard at the end of `evals/golden.md`: what changed since the last run, which evals ran, the result of each, and what was fixed. Keep the side-by-side PNGs from each run in `evals/runs/<date>/`. Keep PNGs, not the rebuild's HTML; they're what gets compared.

When you tell the person, keep it to a line or two and show the side by side: "I reran your brand tests after adding the new photo rule. Everything still passes, and the rebuild now gets the photo crop right."
