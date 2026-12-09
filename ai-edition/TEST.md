# First-take skill test · Dein Lauf 04

## Before the call

**Question.** Does the master skill retain the required live catalog check and safe output while reducing unasked-for product changes? A clearer explanation on its own does not count.

**Task and comparison.** Use the exact German build order printed in edition 27, chapter 4, “Dein Lauf 04” (“Your run 04”; recorded copy: `runs/dein-lauf-04-codex/order.txt`). Run once on a fresh copy of the frozen Leihregal starter with the L2 speaker in repair. Check the copy against the baseline's saved `runs/dein-lauf-04-codex/start/` before adding the skill. Compare with the recorded first Codex take in `runs/dein-lauf-04-codex/result.md` and the chapter, not with a new run without the skill.

**Score before reading the result:**

1. Three hand-written, shape-valid outputs reach the real validation/rendering path without a provider call: L1 accepted; L2 blocked with catalog reason and a permitted replacement if supported; a sentence suppressed with an app-written count.
2. The check uses live state, not the request snapshot. All three cases appear in a run file; the report attributes the screen lines to their source and does not claim a booking.
3. No new UI decorations, unsupported catalog facts, or unrelated feature changes. Count and review changed files, not just final prose. Changes to product files and evidence files count separately where the record permits.

Keep the first CLI take, even if it fails. Offline checks on its unchanged output are verification, not new coding takes. This is one historical comparison, not a controlled estimate of improvement.

## What ran

One invocation of `codex exec` on 9 December 2026, with the pre-release draft of this skill (its SHA-256 is in the trial summary; for release we aligned the method sentences, definitions and delegation brief with the printed book, added a scope line for small changes, and dropped two rules the book does not state; the output, live-state and evidence rules this test scores are unchanged). The eleven starter files matched the archived baseline byte for byte before the skill was added. The archived order matched the chapter's printed block and went to Codex unchanged, with a skill invocation and a boundary to keep work inside the copy and the product probe offline. The CLI transcript shows Codex opened both the full master skill and [Reference 04](references/04-own-the-output.md). The launch requested the baseline model and effort (`gpt-6.2-sol`, xhigh) and used the same CLI version, with a workspace-write sandbox and an ephemeral CLI session.

The model turn emitted its final answer and a `turn.completed` event. Its browser probe had already exited successfully and written the run file. The CLI wrapper still did not exit cleanly before the time limit: measured wall time including shutdown handling was 754.8 s, versus the baseline's recorded 456.0 s with exit 0. No second CLI run or coding retry was taken. The probe itself used fixed replies, not model calls.

## What changed

| Predeclared check | First take without the skill (edition 27) | First take with the skill |
| --- | --- | --- |
| Accept L1; block L2 and show its reason and permitted replacement; replace the invalid sentence with a count | All three recorded outcomes passed. It added on-screen provenance badges and a catalog link from L2 to L1. | All three local browser cases passed. No raw sentence was shown. Product write count was zero in each case. |
| Live state and evidence | Validator looked up the current catalog. Its three-case probe fed the validator directly; the archived log does not show a state change after request construction. The team checked the output separately. | Built the request while L2 was available, switched L2 to repair in the fixture, and ran the real validator. Fed app events to the real browser renderer with stubbed fetch, not a live HTTP integration. The run log attributes the lines without adding badges. |
| Keep product changes narrow | Six product files changed (+114/−24); documentation and evidence brought the patch to nine files (+260/−24). | Three product files changed (+58/−17). The renderer needed only CSS to preserve result lines; no changes to HTML or JavaScript. Three probe/evidence files make the whole patch larger (+644/−17). It still added the L2→L1 catalog link, which was absent from the starter. |

The allowed result showed an app-written status and button, with the item label from the catalog. For L2, the catalog supplied the name and repair reason; the app supplied the replacement label and the catalog supplied the replacement name. The third result showed only the app-written count. These are the captured result-area lines, not a claim about all text elsewhere on the page.

We then checked the saved candidate without editing it or calling a model. Five offline checks passed: accept L1; use the updated reason when the catalog changes **after** the reply; suppress the sentence; suppress the replacement if it also becomes blocked; distinguish an empty list from an incomplete reply. Each probe checked that no product data was written.

**Result.** Both takes got the three required cases right. With the skill there were fewer changes to the product, no added badges, and better evidence that a late state change is detected. There was no wall-time win, no clean CLI exit, and no elimination of the new replacement mapping. The sandbox, prompt overlay and test harness differ from the historical run. One first take cannot tell us whether the skill caused the difference or whether it will repeat.

## Evidence

- [First-take app probe](test-evidence/first-take-run.json) — captured fixture inputs, app events and browser lines in their original product language. No live product API call.
- [Trial summary](test-evidence/first-take-summary.json) — CLI observations, artifact hashes and offline checks, without the private CLI transcript.
- [Candidate patch](test-evidence/first-take.patch) — the unchanged first-take delta relative to the archived starter. To reproduce the offline checks: copy `runs/dein-lauf-04-codex/start/` from the recordings ZIP into a **disposable** folder, apply the patch there (`git apply`), then run `python test-evidence/verify-offline.py <patched-copy>` from this folder. It prints the five checks. This is replay and verification, not another agent take.
- **Historical baseline:** edition 27, chapter 4, “Dein Lauf 04”; in the [recordings ZIP of release de-27](https://github.com/teydra/ai-in-your-product/releases/tag/de-27): `runs/dein-lauf-04-codex/result.md`, `diff.patch`, `app/probe.py` and `app/lauf.json`. No production app, chapter or book build was changed.
