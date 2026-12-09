# 14 · Count checked work, not returned workers

**Rule.** Split only where each piece can check its result without waiting for another. A fresh worker knows only its brief, so check every value the parent derived (a date, a count, a name) before handoff. A return proves that a worker ended, not that it did the job. Read the route that ran and the tool evidence outside the worker's text.

## Route, bound and verify

- Parallel source checks can verify themselves; a writing step that needs all sources waits for them.
- Compare date and weekday, or any derived field, in code before dispatch. The helper never sees the original question.
- After dispatch, read which model and route actually ran. A requested model can fall back; report what ran.
- Know what each concurrency limit counts: processes per machine, parts per agent, free memory.
- Count tokens per accepted piece, cached input apart. Keep list-price equivalent apart from what was paid.
- If the app saw zero helper tool calls for a "checked" task, reject the return before a model reads it.

## What the recording showed

- A recorded Autark project, 7–8 Dec 2026: five parts checked sources in parallel, a sixth wrote from their five files. 89 minutes, 242 model calls, 24,933,226 tokens in, 462,821 out; 94 of 100 input tokens were already in an earlier call. The app's "done" in a return meant "the part ended, something came back". Its "what it did on the way" section was empty in all 189 transcripts with a return: a code bug.
- An agent requested Claude Fable; two parts started on Opus. The split's reply named no model; the reason showed only in the parts' run log. A bare model name resolved to a pay-per-use route that was switched off. The planned fix: subscription route first, and the app names any deviation.
- Leihregal helper, test data: the first model turned "Saturday" into "Saturday, 11 December 2026", a Friday. The helper checked the Friday correctly. The screen said all three devices were free on Saturday; M2 was booked until 14:00 on the 12th. In all 17 recordings the order held a wrong day (twelve times the 11th, five times the 9th).
- Countercheck, 16 recordings, helper not started, return only "Fertig." ("Done."). Alone: 6 of 8 answers called the devices free. With an app line "0 helper tool calls": 3 free, 1 waiting, 4 no information (two invented "a technical problem"). No run sent a second order. Eight per case shows a failure, not a rate.
- Your run 14: Claude Code built a recorder, recorded nothing because no API key was set, and filled in nothing. Codex recorded the same wrong date; with "Fertig." 4 of 5 answers called all devices free. Neither found a content or evidence check where the return arrives.

## Check delegation before adding workers

Offline, put a weekday/date mismatch into a handoff; the app must catch it before dispatch. Return "Done." with zero tool calls and assert the return is rejected or marked unresolved before any model reads it. Log each worker's actual model and route next to the requested one.

**Edition 27 sources:** chapter 14, “Ein Team aus Modellen” (“A team of models”): “Was zurückkommt” (“What comes back”), “Bestellt: Fable. Gestartet: Opus.” (“Ordered: Fable. Started: Opus.”), “Vier auf einmal” (“Four at once”), “Im Kleinen: ein Helfer in Leihregal” (“A helper in Leihregal”), “Dein Lauf 14” (“Your run 14”), “Gegenprobe 14” (“Countercheck 14”); recordings: runs/lauf-14/, runs/lauf-14-gegenprobe-01/ to -08/, runs/lauf-14-gegenprobe-beleg-01/ to -08/, runs/dein-lauf-14-claude/, runs/dein-lauf-14-codex/.
