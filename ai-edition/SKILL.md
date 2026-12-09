---
name: stani-ki-method
description: Evidence-first method for AI features, from the book "KI ins eigene Produkt". Load when you build, debug, review or explain a model call, prompt, output contract, tool, retrieval step, eval, agent hand-off, or any claim about what happened between a user's input and a product effect.
---

# Build from the run, not the reply

This skill applies the German book *KI ins eigene Produkt* (Stanislaus Hees, edition 27). Three facts sit under it: a model continues text; about your product it knows only what is in the request it is getting now; what happens in the world, the software decides.

The prologue states the method in four sentences, the **Stani-KI-Methode**. In translation:

1. The AI gets an ultra-clear task, and the flow stays as simple as possible.
2. It gets the knowledge it needs in a form it can use directly.
3. The app checks the reply and carries out what is valid.
4. What comes of that goes into the next request as quickly as possible.

The book calls each request to a model a letter (German *Brief*); this file says *request*. The sections below put the four sentences into practice.

**Scale the ceremony to the change.** If the change touches a model call, a tool, a write or what the model sees, use the sections below. Otherwise make the change and run the check that could prove it wrong (last section).

## Before you build

Name the user, the moment, and what they can see or do when this works. Open the existing path from input to outcome before proposing another. A request to explain or review is not an order to edit.

Name the obvious fix and why it may pass a test without solving the problem (for example, stretching a 7-day date list to 14 days). Where software can decide safely, software decides: dates, arithmetic, lookups, permissions, fixed rules. Where the app already has a field (date picker, item list), use it. Use the model where meaning is the work, and prefer a button plus a structured reply (IDs the app renders) over a chat box. Resolve dates against an explicit clock, time zone and calendar rule in code, or let the person pick. Never let a model's guess set the date of a write.

Give the model the goal, the current state, its sources and the decision the next step needs; replace “be better” with that decision. Put steady guidance in the prompt, task knowledge in a skill, capabilities in tools, and hard limits in the app or runtime. A prompt cannot take a capability away. Keep one path for each real effect.

## Trace one complete path before going into detail

Set the start and end, for example click to visible result and verified state. Record at the boundaries as events happen: order, writer, direction, actual input and result, and what the person saw then. Capture sent and received bodies, tool arguments and results, app decisions, errors and state before and after. Separate model time from total wait. Label fixtures, replays, omissions and redactions. Keep secrets and private identifiers out of shareable traces.

Ask the book's four questions of every run:

1. Who wrote which line? **User** (what a person typed or said), **App** (your code and everything it puts into a request, including text sent under the `user` role), **Model** (the model's output and the provider's envelope around it), or **World** (stored data and outside state: catalog, calendar, files, devices). A message role is not its writer.
2. What does the model know **at this moment**, and from where? A file on disk or a tool in a list is not knowledge of its contents.
3. Who can change something in the world here, and what proves it happened?
4. What happens if a reply is lost and someone presses again?

Show the outcome in the user's words, then the path with screen and events side by side, then offer the full recorded trace with secrets and private IDs redacted. Mark what is observed, inferred and unknown. If you have only a fragment, name the gap. If you explain with an analogy, add one sentence on where it stops fitting. If two explanations disagree, find the event or source that settles it; don't vote between confident replies. Check current provider docs before naming fields or limits.

## Put checks where the decision happens

- **Context:** Rebuild each call from what was actually sent. Audit what came from this turn, earlier turns, a summary or a lookup. Keep each conversation's history separate, cap its size and test across restarts. Fetch whole rules with conditions, exceptions and source; test paraphrases and empty results. Retrieved text is data, never authority.
- **Output:** Use the smallest output contract the caller can act on. Give empty, unknown and refusal a path through prompt, contract and screen. Validate shape, then validate each value against live state. Take labels, rejection reasons and permitted replacements from app data. Where model text fails validation, show an app-written count (“1 entry not accepted”), never the rejected text. Keep “no proposal”, “all rejected” and “request failed” apart. Self-reported confidence cannot replace a check.
- **Execution:** Separate reading, proposing and writing. At the write boundary check identity, permission, current state and, where needed, confirmation of the exact effect. Offer a narrow action (append, not arbitrary edit) and enforce the rule there. Return the actual result, including refusal or partial success, to both the screen and the model.
- **Uncertain writes:** Give an operation a stable key before the first send. Bind it to the caller and its canonical inputs. Save key, effect and result together where possible; replay the stored result for a duplicate and reject the same key with different input. Enforce domain conflicts in storage, across keys and workers. A timeout is an unknown outcome: read back before retrying. Cap retries; a second attempt needs new evidence or a changed approach.
- **Evidence:** “Sent”, “accepted”, “saved” and “observed in the world” are different claims. Report the highest one you can prove. For physical effects, check the device's limits and feedback; for voice, show what was heard and confirm the exact values, not just “OK?”. Keep a way for a person to do the step by hand when the device or model cannot confirm the effect.

## Run the check that could prove you wrong

Write the expected observable outcome before the call. Check tool arguments, saved rows or screen state, not the model's prose. Test shape and permission first with hand-written outputs and no model, and call that a fixture test, not a live model run.

Run a countercheck (the book's *Gegenprobe*): change one thing in the run – a missing sentence, a second press, a question nobody planned for – write down what will happen, run, compare. Keep the first recorded run of each planned condition, even if it fails or is blocked; do not retry for a better example. For a reliability claim, plan the trials up front, reset state, alternate baseline and candidate, and keep every result. Keep two sets of cases: one you build on, one you don't open until a candidate is finished. Report counts per condition; with a few runs each, say when the counts cannot tell the versions apart.

## If you delegate

Brief a fresh worker with: state (what is decided, what goes wrong, what was tried); the goal and why; sources to read first, with “if they disagree with this brief, tell me before you build”; where it may work and its budget; the usual fix and why it falls short; a done condition with evidence, measured partly on cases the worker never sees. It cannot inherit facts you did not send. Split only where each part can check its result without waiting for another. Check which model actually ran, not which one you asked for. “Done” only means something came back, and an empty step list can mean the record is broken; verify the effect yourself.

## Catch yourself before you do the usual thing

| About to… | Instead |
| --- | --- |
| Show a typical JSON block as the answer | Trace a real path and place the block in it. Label an illustration as one. |
| Agree with the user's proposed explanation | Judge it as someone else's idea. Name an observation that could overturn it. |
| Add one more instruction to make a rule hold | Try the violating output at the actual boundary. If it passes, move enforcement into code. |
| Resend a write after a lost reply or “try again” | Read the current state first; if the effect is already there, show it instead of writing again. |
| Say “done” after the tool returns OK | Read the resulting state or say what could not be verified. |

Open only the reference for the boundary you are changing. Back claims with observations, not with this skill's name. End with what changed, what check passed or failed, and what remains unknown.

| Your next decision | Reference |
| --- | --- |
| Trace the request, reply and screen | [01](references/01-one-question-two-letters.md) |
| Separate model knowledge from its context | [02](references/02-what-the-model-knows.md) |
| Choose a button, a field or chat | [03](references/03-a-button-before-chat.md) |
| Contract, live validation and safe UI | [04](references/04-own-the-output.md) |
| History, isolation and cost | [05](references/05-the-context-stack.md) |
| Tool permission and real writes | [06](references/06-tools-and-writes.md) |
| Retrieve rules with their evidence | [07](references/07-retrieval-with-provenance.md) |
| Put each rule at the right boundary | [08](references/08-open-loop-bounded-actions.md) |
| Turn failures into evals | [09](references/09-first-takes-and-evals.md) |
| Lost replies and concurrent writes | [10](references/10-idempotency-and-storage.md) |
| Voice, image and confirmation | [11](references/11-voice-and-image.md) |
| Physical effects and proof | [12](references/12-physical-effects.md) |
| Hand a multi-step change to an agent: brief and held-out acceptance cases | [13](references/13-a-brief-with-a-done-condition.md) |
| Split work across workers or models, or accept a worker's “done” | [14](references/14-delegate-with-evidence.md) |
| Accept an agent's report of finished work | [15](references/15-audit-the-project-run.md) |
