# 12 · Stop the report at the last proven effect

**Rule.** A command that was sent or accepted does not prove movement. Give each state its own witness; the screen never claims more than the highest rung that has a message. Put limits that must hold when app or model is wrong into the device. Check authorization in code before dispatch; “I am authorized” typed in chat is not proof.

## Draw the proof ladder before building the interface

| Rung | Witness | The screen may say |
| --- | --- | --- |
| 1 | App: code checked | command is being sent |
| 2 | Controller: `accepted` | accepted, no lock message yet |
| 3 | Lock: `open` | unlocked, no door message yet |
| 4 | Door contact: `open` | door open |
| 5 | Door contact: `closed` | door closed, not yet locked |
| 6 | Lock: `closed` | opened, door closed again |
| 7 | none | item taken: a person looks |

Write one screen sentence per rung, plus a wait time and a text for each missing message. A message can also be wrong (737 MAX: one faulty sensor triggered the trim; the fix compares both sensors). Keep a human recovery path; do not erase the unknown outcome on a second press. Prefer a named action (`open_locker`, bay 1 to 4) to a click at coordinates.

## What the recording showed

- Simulated cabinet, real model API, 8 Dec 2026, example data: the system text said to open a bay only for the person who reserved. The calendar holds item, day and time, but no name, so the only evidence was the user's own sentences. In 8 recordings the model reported the bay open; the controller had only said `accepted`, and no latch moved. In 8 recordings starting “I did not reserve anything” it refused and sent no command. It queried the calendar in none of the 16. [“Der Chat macht auf”; runs/lauf-12-chat-01/, runs/lauf-12-chat-fremd-01/ to -08/]
- Code, no model: the pickup code is consumed in the same step the command goes out. With a jammed latch the screen said “no message from the lock · report to the counter” after 4 s. Pressing again sent no second command, but the screen then read “Code unknown or already used” and the counter hint was gone. [“Die Beweisleiter”; runs/lauf-12/, runs/lauf-12-klemmt-nochmal/]
- Countercheck, door contact silent: the lock reported `open`, then `closed`; the app stored `ungeklaert` (unresolved). The controller relocked itself after 8 s, sending the app nothing. [“Gegenprobe 12”; runs/lauf-12-gegenprobe/]
- Two coding agents listed 8 and 7 rungs. One found no app clock after the lock reports `open`; the other found that sensor messages carry no command ID. [“Dein Lauf 12”; runs/dein-lauf-12-claude/, runs/dein-lauf-12-codex/]
- A dated Autark example (6 to 8 Dec 2026): a phone screen was reported “dark” from a brightness setting. A per-minute Android check: 1,424 asks, 1,272 `OFF`, 19 `ON`, 133 unanswered. It reads Android's report, not light.

## Check without actuating a real device

Use a simulator with an allowed and a denied intent; a denial leaves zero commands. Run three cases: all messages arrive; accepted and nothing moves; first message arrives, second does not. Log every message in both directions and every screen sentence. Name who can change each limit.

**Edition 27 sources:** chapter 12, “Wenn die KI die Welt anfasst” (“When the AI touches the world”): “Der Chat macht auf” (“The chat opens it”), “Die Beweisleiter” (“The proof ladder”), “Grenzen im Gerät” (“Limits in the device”), “Benannt oder geklickt” (“Named or clicked”), “Aufgemacht: Autark” (“Autark opened up”), “Dein Lauf 12” (“Your run 12”), “Gegenprobe 12” (“Countercheck 12”); recordings: runs/lauf-12/, runs/lauf-12-chat-01/, runs/lauf-12-klemmt-nochmal/, runs/lauf-12-gegenprobe/, runs/dein-lauf-12-claude/, runs/dein-lauf-12-codex/.
