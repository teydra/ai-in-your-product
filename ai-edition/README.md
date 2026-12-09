# AI edition · *KI ins eigene Produkt*

**Edition 27 · English.** A master skill for a coding agent, made from the German book *KI ins eigene Produkt* by Stanislaus Hees. It is not a translation of the book. Its job is to change what the agent builds, what it checks before it says “done”, and what it shows you as evidence. The agent can still talk to you in your own language.

## Start here

Give the agent [SKILL.md](SKILL.md) and its [references](references/). If the agent has a skills folder, copy this folder there as `stani-ki-method`. Otherwise ask it to read `SKILL.md` before your task and keep the references next to it; the skill tells it which one to open. The skill is guidance, not a permission grant.

Try this in a project you already have:

> Use the stani-ki-method skill. Trace one click from input to visible result and verified state. Show who wrote each step, what the model knew at that moment, and what would happen if the reply got lost. Change nothing yet. If proof is missing, show me where the check belongs.

Then ask it to make one small change in a copy, and ask to see the first run, including any failure. A countercheck (the book's *Gegenprobe*) changes one thing: say what should happen, run it once, compare with what did happen. [TEST.md](TEST.md) shows one such comparison on the book's sample app.

## Find the right chapter

| If you want to… | Read |
| --- | --- |
| See the whole path and learn what the model knew | [01 · Trace](references/01-one-question-two-letters.md), [02 · Knowledge](references/02-what-the-model-knows.md) |
| Decide where AI belongs in the product | [03 · Interface](references/03-a-button-before-chat.md), [04 · Output](references/04-own-the-output.md), [05 · Context](references/05-the-context-stack.md) |
| Give it tools or source material without giving up control | [06 · Writes](references/06-tools-and-writes.md), [07 · Retrieval](references/07-retrieval-with-provenance.md), [08 · Boundaries](references/08-open-loop-bounded-actions.md) |
| Check failures that don't show up in a demo | [09 · Evals](references/09-first-takes-and-evals.md), [10 · Lost replies](references/10-idempotency-and-storage.md), [11 · Media](references/11-voice-and-image.md), [12 · Physical effects](references/12-physical-effects.md) |
| Hand work to an agent and verify what came back | [13 · Brief](references/13-a-brief-with-a-done-condition.md), [14 · Delegation](references/14-delegate-with-evidence.md), [15 · Report vs. log](references/15-audit-the-project-run.md) |

## What counts as evidence here

Each reference ends with its sources in edition 27: the chapter and section, with the German heading as printed, and the run folders. The book is the source; these pages are a guide to act on it.

- **The book:** [PDF of edition 27](https://github.com/teydra/ai-in-your-product/blob/main/de/downloads/27/KI_ins_eigene_Produkt_Ausgabe27.pdf) (German, 243 pages), or read it at [stanislaushees.com/b/1](https://stanislaushees.com/b/1/).
- **The recordings:** every `runs/<folder>/` path named here is in the [recordings ZIP of release de-27](https://github.com/teydra/ai-in-your-product/releases/tag/de-27); `runs/INDEX.md` in the ZIP lists them by chapter. Some also have a page at [stanislaushees.com/b/1/laeufe/](https://stanislaushees.com/b/1/laeufe/).

Leihregal, the lending app in most runs, uses example data, and the locker in chapter 12 is simulated. The appendix of the book explains the writer marks, redactions and checksums. Token counts, times and list prices are observations from December 2026, not current product specifications or bills.

Capturing the whole path does not mean sharing private values. A shareable trace keeps event order, writers, the evidence for each effect and clearly labelled redactions. Don't claim a recording was inspected when only its reference was read.
