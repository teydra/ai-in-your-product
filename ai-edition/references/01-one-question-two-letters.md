# 01 · Follow one question across every boundary

**Rule.** Begin with a complete observable path, then zoom into the JSON. A request body is a message the app sends, not a function it executes. Show its envelope (destination, method, relevant header names; redact secret values), the body, the reply envelope and body, the next app decision, and the screen. App objects, wire bytes, provider wrappers and printed displays are different records. Ask four things of every run: who wrote each line; what the model knows now and from where; who can change something in the world and what proves it; what happens if a reply is lost and someone presses again.

## The first app capture, in order

Leihregal is a fictional lending app with sample data; a browser recorder typed and clicked for the human. The question was 29 characters. Two model calls: 2.7 s, 1,873 input and 184 output tokens, about 0.28 US cents at list price, no writes. These are the capture's numbers, not today's prices.

| Event | At the boundary | The person saw |
| --- | --- | --- |
| 01 | App sends request 1, 36 lines. The question is line 33; the app wrote the other 35 (clock sentence, tool definition, rules). | Question; app-written “checking”. |
| 02 | Model reply, 42 lines: a sentence calling December 11 a Saturday, then a tool request for `2026-12-11`. | No change. |
| 03 | Calendar returns 14 lines: December 11 free 10:00–18:00. | No change. |
| 04 | Request 2, 67 lines: first 33 lines unchanged, the model's reply copied in, the calendar result inside a message with role `user`. | No change. |
| 05 | Reply, 30 lines; the app shows the model's sentence. | A fluent answer for the wrong day. |

The calendar was right about Friday the 11th; Saturday the 12th had a 10:00–14:00 booking. The wrong value first appeared in the model's reply, before the lookup; the calendar accepted it, the app copied it, the model repeated it. In the countercheck (no Saturday booking) request 1 was byte-identical and the model asked for the 12th. It could not have known the calendar changed, so do not credit the calendar. Its final reply said “partly available” though the calendar returned the 12th free all day. A rerun of the same 1,217 bytes 69 s later cost another quarter-cent and gave the 11th again; a read-only rerun cannot create a duplicate booking.

## Check the recording

- Make one request from a fresh fixture. Keep each send/read/reply/decision/screen event in order, with the writer of every carried value. Link each tool result to its request. Count writes from stored rows.
- Compare each displayed fact to the source present at that point; mark a wrong value where it first appears. Ask what you cannot see, including provider-side additions.
- Separate a recording from a replay and from a hand-written example. Checksum each file as sent or received (`runs/lauf-01/SHA256SUMS-oeffentlich.txt`); label a reflowed print copy separately.
- Test the envelope apart from semantics. The epilogue sent the book's six-line block as four planned requests: 401 (no key), 400 (no `max_tokens`), 404 (placeholder model name), 200 (real name). The service, not a model, answered the first three. The accepted request lacked 26 of Run 01's lines with no error: acceptance proves the envelope, not that the clock or calendar was included.

Trace record to adapt: `ordinal | sender -> receiver | writer of each input | artifact | state before/after + source | visible screen | time/cost`.

**Edition 27 sources:** prologue, “Einmal das Ganze” (“Once, the whole thing”); chapter 1, “Eine Frage, zwei Briefe” (“One question, two letters”), “Lauf 01: Zwei Briefe”, “Die vier Fragen an Lauf 01”, “Gegenprobe 01”; appendix, “So sind die Kästen zu lesen” (“How to read the boxes”); epilogue, “Der Brief, den du jetzt lesen kannst” (“The letter you can read now”); recordings: runs/lauf-01/, runs/lauf-01-gegenprobe/, runs/lauf-epilog/.
