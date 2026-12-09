# 02 · A fluent continuation isn't a lookup

**Rule.** Split what the model can infer from what the app actually supplied or fetched. Describe its text as generated, not verified. If your answer needs a fresh fact, open the source or run a real lookup. If there is no evidence, say “unknown”; do not ask for a more confident answer.

## Catch the failure while it is happening

When you see tool-shaped text, look for a real tool request in the reply and a matching result from the runtime. When you see “I checked”, demand the source. When a reply names a date before the date appears in an argument, mark where the value entered the run. Apply the same rule to your own earlier replies: text in context is not a fact you checked.

A model generates from the request it is given and the text it has already generated. A new message, a lower temperature or a firmer system prompt is not a source of current facts; even at temperature 0, identical requests can get different replies. If you say “next word”, say that the pieces are tokens, not whole words.

## What the recording showed

- Run 02 removed the 24 tool lines (36 lines became 12); the system text still said to check availability. The request was 158 input tokens against 818 in Run 01. The 249-token reply wrote two tool calls as plain text (field `device_id`, not `item_id`), then said the device was not free on Saturday, December 12. No calendar result: nobody looked. The calendar has that Saturday booked 10:00–14:00 and free until 18:00, so the “no” was wrong. [Chapter 2, “Lauf 02: Dieselbe Frage, ohne das Werkzeug” (“Run 02: the same question, without the tool”), “818 Tokens”; runs/lauf-02/.]
- Follow-up: the same request began with December 11 (a Friday, nothing booked) and said “already lent out”. After “Are you sure?” the model gave the right Saturday, the 12th, and offered to check, but still had no calendar result. [Chapter 2, “„Bist du sicher?“”; runs/lauf-02-nachfrage/.]
- Countercheck: removing the sentence “Today is Monday, December 7, 2026” made the request 18 tokens shorter. The model asked which Saturday and what time, and offered an example date in January 2024. [Chapter 2, “Gegenprobe 02”; runs/lauf-02-gegenprobe/.]
- Of 15 replies to the same 1,217 bytes, 11 asked for December 12. Four first wrote “Saturday, December 11, 2026”, then asked for the 11th, a Friday. This describes one set, not a rate. Once a value is sampled it stands in the text, and the next step continues from it. [Chapter 2, “818 Tokens”; chapter 9, “Fünfzehnmal derselbe Brief” (“The same letter fifteen times”).]
- A dated Autark example (8 December 2026): all 24 agents carried the section “How my mind works”: the model writes the most likely next words, and a conclusion from an hour ago stands in its context like a fact it looked up. Autark sends no temperature to Claude Code or Codex, so “low temperature” there is a working instruction, not a setting. [Chapter 2, “Aufgemacht: Autark” (“Opened up: Autark”).]

## Check the implementation or explanation

Freeze the input and offer a read-only fixture with a known answer. Record one path with the lookup and a countercheck without it. Mark separately: text claiming a lookup, a parsed and accepted tool call, the world's result, and the visible claim. With no result, the product should show what is unknown. Add a control with a correct tool result and a wrong final sentence, to test that your check reads the evidence. Keep both first takes.

**Edition 27 sources:** chapter 2, “Milliarden Sätze, ein nächstes Wort” (“Billions of sentences, one next word”); chapter 9, “Fünfzehnmal derselbe Brief”; recordings: runs/lauf-02/, runs/lauf-02-nachfrage/, runs/lauf-02-gegenprobe/.
