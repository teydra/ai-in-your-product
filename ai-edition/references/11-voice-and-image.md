# 11 · Treat a transcript or image reading as another model result

**Rule.** “Heard”, “interpreted”, “confirmed”, “stored” and “spoken back” are different events; record each. Show the transcript before anything is sent, editable. Before a write, show the item, weekday, date and time that code builds from validated state, and let the person reject that exact proposal.

## Decide what each stage may claim

- **Speech in.** The recognizer does not mark where it guesses; a confident mistake has no marker. Pass your own names (device IDs) as a word list and check it is not empty.
- **Speech out.** Code builds the sentence from structured state: item, weekday (computed from the date), day, month, from, to, as words. Strip stars, dashes and emoji from model replies read aloud. Measure time to first audio, time until the date, and total audio separately; none reaches the listener's ear.
- **Images.** Three fields: seen, assumed, decided. The model proposes what is seen; a person checks at the device; the counter decides.

## What the recording showed

- Run 11 (8 Dec 2026, example data): a Windows voice read a fixed test sentence (“Saturday from two to four”) into an unchanged app: 3 model calls, 4.8 s, 1 write. The recognizer wrote “Samstag” correctly. The language model wrote “am Samstag, dem 11. Dezember 2026”, but 11 December 2026 is a Friday. The confirmation showed only the date; the recording script clicked and the app saved Friday. The spoken reply, with stars and confetti, reached the date after 6.5 s of audio. [“Lauf 11: Eine gesprochene Reservierung”; runs/lauf-11/]
- The same confirmation built by code (no model call, 0 writes) says “Freitag” before confirmation: first audio after 2.3 s, 8.5 s in total. The recognizer still heard “M2” as “im Zwei”. [“Dieselbe Rückfrage, für das Ohr gebaut”; runs/lauf-11-ansage/]
- Codex gave the recognizer a pattern (ID, then “am”, then the rest): announcement and transcript matched word for word. Without it: “In zwei am Samstag …”. [“Dein Lauf 11”; runs/dein-lauf-11-codex/]
- A dated Autark example (29 Nov 2026): the transcription prompt adds alternatives in brackets only where the model cannot tell (“Kasse [oder: Tasse]”). A mistake it believes correct has no bracket.
- A generated test photo showed a dented metal basket and a long scratch. The five-sentence reply missed the dent, added “intensive use”, and said the cable “might be damaged”. [“Ein Foto an der Theke”; runs/lauf-11-foto/]

## Check the send and commit boundaries

Stub a transcript with a wrong item name and a valid-looking wrong date: it must stay editable and not send itself. Compare screen and spoken sentence with the validated values. Cancel once and check storage is unchanged; confirm once and check the row.

Countercheck for images: same photo and question, one change (“Write only what is visible and name no cause”). Predict first how many sentences will name a cause and whether the dent appears. Result: five sentences again; two hide causes (“wear”, “oxidized”), one describes damage not visible, one is a verdict, and the dent is missing again. Score omissions as well as invention. [“Gegenprobe 11”; runs/lauf-11-gegenprobe/]

**Edition 27 sources:** chapter 11, “Augen, Ohren und eine Stimme” (“Eyes, ears and a voice”): “Lauf 11: Eine gesprochene Reservierung” (“Run 11: A spoken reservation”), “Dieselbe Rückfrage, für das Ohr gebaut” (“The same confirmation, built for the ear”), “Ein Foto an der Theke” (“A photo at the counter”), “Aufgemacht: Autark” (“Autark opened up”), “Dein Lauf 11” (“Your run 11”), “Gegenprobe 11” (“Countercheck 11”); recordings: runs/lauf-11/, runs/lauf-11-ansage/, runs/lauf-11-foto/, runs/lauf-11-gegenprobe/, runs/dein-lauf-11-codex/.
