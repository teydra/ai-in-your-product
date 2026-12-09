# 10 · A lost reply is not a lost write

**Rule.** The browser knows it sent; the database knows it saved; the booking counts as confirmed only when the reply arrives. Treat a timeout as an unknown outcome. Make a second press recover the first result without repeating the effect, and guard against two different requests that conflict.

## Design for the second press first

1. Give the intent an operation number **before** the first send. Keep it until confirmation; changed inputs get a new number. The book's browser kept it in memory, so a reload lost it; if you promise recovery after a reload, store it where it survives one.
2. Save the booking and the number together or not at all. Same number, same inputs: read the saved booking and return it, write nothing (HTTP 200). Same number, other inputs: refuse.
3. Enforce the rule against doubles where the write happens, for every writer. A lock inside the recorder's script protected only servers that used it.
4. Retry at one bounded layer: cap the attempts, lengthen pauses up to a limit, spread the waits. Five layers of three tries can hand the last service 243 calls. Honor `Retry-After` on 429.

## What the recording showed

- Run 10: the app dropped the connection after saving. The second press (the same 79 bytes) got “slot not free” (HTTP 400) although booking 2 existed; one write. With an operation number (130 bytes): one write, and the second press got HTTP 200 with the saved booking. [Chapter 10, “Lauf 10: Zweimal gedrückt” (“Run 10: Pressed twice”); runs/lauf-10/, runs/lauf-10-gegenprobe/]
- Two servers, one database, 200 rounds: check-then-write without a lock gave two rows for one window in 149; a lock in both, 0; a lock in one only, 185. With unique numbers and the same number on both requests: no doubles, but one sender got no reply 169 times and a refusal 12 times; asking again returned the saved booking in 181 of 181. [“Zwei auf einmal” (“Two at once”); runs/lauf-10-zwei-theken/, runs/lauf-10-zwei-theken-sperre/]
- Your-run trials: 100 pairs against a server that works one request at a time showed 0 doubles, which says nothing about two servers. Two servers on one file, no number: 61, 70 and 65 doubles per 100. [runs/dein-lauf-10-codex/, runs/dein-lauf-10-claude/]
- In chat there is no number. Repeating the sentence in the same conversation: 0 doubles in 8. After a server restart: 4 of 8 saved a second row on a different date, and “one window, one booking” let both pass. Only 7 of 16 first bookings landed on the intended day; a first take cost 0.69 US cents on average, a usable booking 1.58. [“Gegenprobe 10” (“Countercheck 10”); runs/lauf-10-nochmal-01/, runs/lauf-10-neustart-01/]
- Dated Autark example (7 Dec 2026): of 30 fresh voice sessions, 6 acknowledged a message and never spoke. The fix waits 3 seconds for an answer, then opens a new session and passes on unanswered messages, at most twice per voice. [“Aufgemacht: Autark” (“Opened up: Autark”)]

## Check the failure on a disposable service

Sever the connection **after commit, before reply**. Read the row before reissuing. Retry with the same number: same result, same row count. Send changed values with the old number: refusal, no effect. Run two separate workers on shared storage with the same number, then with different conflicting numbers; include a restart and a worker with old code if production allows it. Count rows and correct replies separately: “no doubles” does not mean everyone got an answer.

**Edition 27 sources:** chapter 10, “Gespeichert, aber nicht bestätigt” (“Saved, but not confirmed”); recordings: runs/lauf-10/, runs/lauf-10-gegenprobe/, runs/lauf-10-zwei-theken/, runs/lauf-10-zwei-theken-sperre/, runs/lauf-10-nochmal-01/, runs/lauf-10-neustart-01/, runs/dein-lauf-10-claude/, runs/dein-lauf-10-codex/.
