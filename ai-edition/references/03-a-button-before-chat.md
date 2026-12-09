# 03 · Give the model the part that needs meaning

**Rule.** Start with the visible job. When the data and decision rule are known, call code directly. Use a narrow model step where the user's words do not match the product's fields. Keep suggestions editable and distinct from commitments.

## Choose the surface

| Job | First design to try |
| --- | --- |
| Check equipment for a chosen date | Item selector and date field → direct calendar read. |
| Find equipment for an event described in everyday words | Brief field and a button → model proposes catalog IDs → app validates, labels and displays a checklist. |
| Find what information is missing | Show the missing field or ask one focused question; don't quietly choose it. |

An invalid ID, an allowed but unsuitable item, and a missing item are different failures. Code can reject an unknown ID. The person can uncheck a choice. They cannot see an accessory they didn't know they needed. Put required dependencies in trusted catalog data and check them in code; a stronger prompt cannot supply a missing row. Show only text from the app or its data: every free-text field shown unchecked is a small chat window.

## What the recording showed

- Run 01's date question took 2.7 s of API time (two model calls) and chose the wrong day. The book separately measured a median 0.0725 ms over 101 direct calendar queries on the same machine, without browser, network or model. This compares components, not whole product latencies. [Chapter 3, “Zwei Briefe für ein Datumsfeld” (“Two letters for a date field”) and its measurement note; runs/kalender-direkt.json; runs/lauf-01/.]
- Run 03: a group wanted to amplify a voice for 30 people, with no filming or recording. One call (3.0 s, 480 input and 19 output tokens, no writes) returned `{"items": ["L1", "M2", "X1"]}` from a four-item catalog. The app looked up each ID and wrote the checklist, “proposal, nothing reserved yet”, with every box pre-ticked: a click only confirms the model's choice. L1's power supply was in no catalog field. [Chapter 3, “Lauf 03: Ausrüstung vorschlagen” (“Run 03: suggest equipment”), “Das Netzteil steht in keinem Feld” (“The power supply is in no field”); runs/lauf-03/.]
- Countercheck A: after L1 gained a `power` field (“Netzteil N1 nötig”, power supply N1 needed) and the catalog gained N1, the model returned L1, N1, M2, X1. Whether L1 powers the microphone is still in no field. Countercheck B: a barbecue request returned `{"items": []}` (8 output tokens); the app wrote “no suitable equipment found” and showed no list and no button. First takes, not reliability measurements. [Chapter 3, “Gegenprobe 03”; runs/lauf-03-gegenprobe/, runs/lauf-03-gegenprobe-leer/.]

## Check the implementation

Run the direct date path with the model disabled; compare the returned slot to the database. For the suggestion path, inject a valid proposal that lacks a required accessory and check what the product can guarantee. Add the dependency in the catalog, keep the prompt unchanged, and test that the app handles it. Then test a request outside the catalog and an allowed but unsuitable suggestion. Read the screen and calendar after each. “Confirm selection” must not silently become “reserve”.

**Edition 27 sources:** chapter 3, “Ein Knopf statt eines Chatfensters” (“A button instead of a chat window”); appendix, run 03; recordings: runs/lauf-03/, runs/lauf-03-gegenprobe/, runs/lauf-03-gegenprobe-leer/, runs/lauf-01/, runs/kalender-direkt.json. The dated Autark example in the chapter, “Aufgemacht: Autark”, maps meaning to structured fields the same way: code can require a done condition, but a filled field does not prove a good one.
