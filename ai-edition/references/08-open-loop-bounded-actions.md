# 08 · Let the model choose the path, not the limits

**Rule.** Put each rule at the boundary that can uphold it. Do not add a special-case paragraph to the system text whenever a demo fails; fix the shared path. Give the model narrow tools it can combine, and refusals it can work from.

| Rule | Where it lives | Why |
| --- | --- | --- |
| Address the user in the right tone | Prompt | Applies to every call; a miss corrupts no state. |
| In damage notes, record what was observed, invent no cause | Skill, and a human before anyone pays | Code cannot know what a person observed. |
| Book a return only when the desk says the item is here | Tool | Code can check this before writing; use a structured field, not a substring. |
| Keep what other writers put in a note | Appending tool, or compare-and-set on a version | Read old text, write it all back: work added meanwhile is lost. |
| Cap calls and answer length; keep keys out of prompts | Runtime | Enforced outside the place that proposes the next step. |

A skill is an instruction the model may skip. Reading it gives no tool and no permission: in both runs without the desk's statement, step 2 (“book nothing without it”) was already in the prompt. The app decides which tools are listed. Return refusals with reason and current state (“Not booked. Reason: the desk's input does not say the item is here. State: loan 2, returned = 0.”), and tell the model a refusal stays a refusal.

## What the recording showed

- Run 08: three model calls, two writes (return, damage note). Then “the item is here” was removed from the desk's input: the model asked for the booking at once, the app refused, and four calls ended with zero writes. With the refusal reason spelled out: two calls, 0 writes, and the model asked whether the cable was in front of the desk. [Chapter 8, “Lauf 08: Das Kabel ist zurück” (“Run 08: The cable is back”), “Die Ablehnung nennt den Grund” (“The refusal names the reason”); runs/lauf-08/, runs/lauf-08-ohne-uebergabe/, runs/lauf-08-ohne-uebergabe-grund/]
- The gate searched for “liegt hier” (“is here”). In the your-run trials it booked “liegt hier noch nicht” (“is not here yet”) and refused “habe ich vor mir auf der Theke” (“I have it in front of me”). [runs/dein-lauf-08-claude/]
- Two helpers read the same one-line note. Writing the whole note left 2 lines, one helper's line lost, both screens reporting success. Appending left 3. [“Gegenprobe 08” (“Countercheck 08”); runs/lauf-08-gegenprobe-ganz-a/, runs/lauf-08-gegenprobe-ganz-b/, runs/lauf-08-gegenprobe-anhang-a/, runs/lauf-08-gegenprobe-anhang-b/]
- Dated Autark example (5 Dec 2026): an agent read a shared note, wrote it back whole 19 seconds later, and an appended section was gone. A version number existed; rejecting stale writes was not built. The agent's own memory note claimed two sections were lost; stored versions showed one, so read revisions before trusting a summary. [“Aufgemacht: Autark” (“Opened up: Autark”)]

## Check the tool and runtime

On a copy, send confirmation missing, negated and structured to the write tool, then read stored state. Start two helpers from the same version and interleave their writes: both observations must remain, or the stale writer gets a conflict it can resolve. Test the call cap against a model that keeps asking; the book states its cap (four calls, 256 tokens per answer) but did not record the abort.

**Edition 27 sources:** chapter 8, “Offen, ohne dass alles offensteht” (“Open, without everything being open”); recordings: runs/lauf-08/, runs/lauf-08-ohne-uebergabe/, runs/lauf-08-ohne-uebergabe-grund/, runs/lauf-08-gegenprobe-ganz-a/, runs/lauf-08-gegenprobe-ganz-b/, runs/lauf-08-gegenprobe-anhang-a/, runs/lauf-08-gegenprobe-anhang-b/, runs/dein-lauf-08-claude/. The two-helper tools exist only in the recorder.
