# 06 · A tool call asks; the app decides

**Rule.** A model names a tool and proposes arguments. The app decides if it can run, performs the action and returns what happened. When an action must be impossible, change the tool surface and the app's checks, not only the instruction. Use isolated test data, and inject credentials where the command starts, not into prompts or logs.

## Before exposing a write tool

List every tool the model can reach and label each one: reads, or changes something outside the conversation. In the book's app, two of five tools read (`check_availability`, `find_loan`); three change state (`reserve`, `receive_item`, `record_damage`), and only `reserve` has a confirmation button. Omit powers the job does not need.

For a write, the app validates the tool name and the argument fields, re-reads current state, and asks the person once, at the single step that changes something. The click comes from the browser to the server; no model reply can replace it. Show the exact values above the button, with the weekday: `2026-12-11` alone hid a Friday.

Send the result back to the model: what was refused, the current state, what the person should do next. Without the new state, the model offered the old availability again. A model's sentence “I reserve it for you” is text; only the stored row is a booking.

## What the recording showed

- Run 06: four model calls, one write, after one click. The person had typed “Saturday”; the stored date was 2026-12-11, a Friday. The app validated shape (known device, four fields, free window) and passed it. The model had already put that date in at the first question, and every later step inherited it. [Chapter 6, “Lauf 06: „Reservier es mir“” (“Run 06: ‘Reserve it for me’”); runs/lauf-06/]
- Same request, but the desk booked the slot between question and request: no button, no write. The refusal text was three words, “Zeitfenster nicht frei” (“window not free”), and the model's next answer still offered 10:00–18:00. [“Dieselbe Bitte, abgelehnt” (“The same request, refused”); runs/lauf-06-theke/]
- Countercheck: without the “never say you reserved” sentence and without a write tool: 3 calls, 0 writes. With the tool and the sentence still in the prompt: 1 write, after the click. Without the tool the model still pointed to a “reservation system on site” that no prompt mentioned. [“Gegenprobe 06” (“Countercheck 06”); runs/lauf-06-gegenprobe-no-tool/, runs/lauf-06-gegenprobe-tool/]
- Dated Autark example: an agent launched a program with an API key given as a `secret://` handle; the system inserted the key only when the command started. Limits written as text differ from switches decided in code before a tool call. [“Aufgemacht: Autark” (“Opened up: Autark”)]

## Check the boundary

On a disposable copy: send a hand-written write request while no write tool exists, and expect refusal and unchanged rows. Enable the narrow tool and send the same intent: no write before the click. Book the slot between propose and commit: expect a refusal the model can read. Then read the stored row and compare item, date, weekday and time. Also read the confirmation question: who writes its text, and can model words get into it? (In one trial a model-written “already checked” appeared inside the time.) Log what the model received.

**Edition 27 sources:** chapter 6, “Die KI drückt keinen Knopf” (“The AI does not press a button”); recordings: runs/lauf-06/, runs/lauf-06-theke/, runs/lauf-06-gegenprobe-no-tool/, runs/lauf-06-gegenprobe-tool/, runs/dein-lauf-06-claude/.
