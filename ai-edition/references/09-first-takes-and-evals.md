# 09 · Turn one failure into a case that can fail again

**Rule.** One take shows that something can happen, not how often. Turn each failure into a case fixed before the first run: the exact input, the correct answer written by a person, and a check in code. A green schema check measures shape, not whether the job was done.

## Build the case so the result cannot move

- **Input, byte for byte:** the question, the line with today's date (“Today is Monday, 7 December 2026.”), fresh data for every run. If the original capture is missing, label the input a reconstruction.
- **Check in code, no model:** read the date the model asked the calendar for (about six lines). For a booking, read the stored row. A wrong write fails even if the prose sounds right. Use a human where code cannot judge; calibrate a model judge against labeled cases.
- **Alternate baseline and candidate** within minutes, eight takes each, fresh data each time. Keep every take, also wrong ones. Show counts with denominators. Eight takes expose a failure; they do not rank two prompts.
- **Two stacks of cases:** one to build against, one closed until a candidate is done. A case you tuned on no longer tests.
- **Find where the value is lost:** list the stations from input to screen and ask at each: still right here? The first “no” is the place to fix. In the recorded miss the model wrote the wrong date in its own first sentence; the app checked only form.

## What the recording showed

The same first prompt (1,217 bytes), sent 15 times, drew a request for Saturday 12 Dec eleven times and for Friday 11 Dec four times. Clock frozen at Monday 7 Dec 2026. Counts: correct requests out of eight.

| Question | Correct day | Original | “Calculate exactly” sentence | Seven-day list from code |
| --- | --- | ---: | ---: | ---: |
| Saturday | Dec 12 | 7 | 8 | 8 |
| Sunday | Dec 13 | 4 | 8 | 8 |
| Day after tomorrow | Dec 9 | 8 | 8 | 8 |
| Saturday in a week | Dec 19 | 0 | 0 | 0 |

The list failed the last row 8 of 8: it holds one Saturday, and the model took it, a week early. The three extra questions are now used up for tuning.

All 96 values passed the app's validity check; 67 matched intent. A model judge (same model as the one tested) accepted 18 of 29 wrong takes; a second pass changed 23 verdicts. With the solution in its prompt it caught all five wrong Saturday/Sunday takes but passed 15 of 24 wrong “Saturday in a week” takes. [Chapter 9, “Drei Fragen, die kein Brief kennt” (“Three questions no prompt knows”), “Ein Modell als Richter” (“A model as judge”); runs/lauf-09-samstag-basis-01/ … -08/, runs/lauf-09-richter/richter.json]

Countercheck (booking prompt, 16 takes): one sentence about tone (“one sentence, weekday and time, no date”) saved the intended row 8 of 8; the baseline 1 of 8. The baseline wrote a date before its first calendar request in 7 takes, all wrong; the candidate wrote none. Sixteen takes do not show that this is the cause. [“Gegenprobe 09” (“Countercheck 09”); runs/lauf-09-gegenprobe-basis-01/, runs/lauf-09-gegenprobe-kandidat-01/]

Dated Autark example: a window test failed about every second CI run (it slept 800 ms, then sometimes saw a brief “Connected” state). The fix came with a comparison that can fail: with 300 ms injected, old code fails the new test, new code passes.

## Check the fix yourself

Write the clock and expected ISO date by hand. Check `tool_arguments.date == expected_date`; for a write, compare stored item, date and window, and assert no extra rows. Show counts for the known failure and for unseen cases. Add a case outside your helper's range and one with a well-formed wrong weekday, so the check can fail while parsing passes.

**Edition 27 sources:** chapter 9, “Ein gelungener Versuch beweist nichts” (“One successful try proves nothing”); recordings: runs/lauf-09-samstag-basis-01/ (series -sonntag-, -uebermorgen-, -woche- alike), runs/lauf-09-gegenprobe-basis-01/, runs/lauf-09-gegenprobe-kandidat-01/, runs/lauf-09-richter/.
