# 13 · A brief with a done condition the builder cannot see

**Rule.** Before an agent builds, write a brief that works without your conversation: state, goal, sources, limits, the obvious fix and why it falls short, and a done condition measured on held-out cases. Keep those cases outside the builder's working copy. What it sees while building, it can fit.

## Fill in this order

```text
STATE    What the product does, what is decided, what goes wrong – with
         counts and the fixed reference date of the evidence.
GOAL     The outcome that stays true if the solution changes. Why it matters.
SOURCES  Read first: the code that builds the request, the run files.
         If they disagree with this brief, report it before you build.
LIMITS   Folder you may change. A copy, not the live product. Spend cap.
USUAL    The obvious fix, and why it is not enough.
DONE     Build on these known cases. Then I run held-out cases you have not
         seen, each N times. Your evidence: a table of the known cases.
```

State the goal so it survives a change of solution: "the calendar is read for the day the person meant". Write the usual fix into the brief when it could turn a test green without solving the problem. Extending a seven-day list to fourteen days fixes the known question and nothing else. Decide before the start what counts as a hit, including whether a clarifying question counts. A form check catches none of this: Autark 0.3.37 checks only that a brief exists and has at most 12,000 characters, not a missing reference date or a done condition with two readings.

## What the recording showed

- Leihregal, test data, reference day Monday 7 Dec 2026. For "Saturday in a week" the calendar was asked for 12 Dec, not 19 Dec, in 24 of 24 runs across three system-text variants. The app checked the date format, not the date.
- Claude Code and Codex got the same brief on 8 Dec 2026. Claude Code found a second error (plain "Sunday" wrong in 4 of 8 runs), built nothing and asked what counts as correct for an unclear date. Codex built: the app computes the date, the tool contract allows only that value, and the server checks it again before reading the calendar. Its tool log held the four Sunday errors; its pre-build report did not. Known cases: 32 of 32. Codex left acceptance open.
- Ten held-out questions, fixed before the first build and stored outside both copies, eight runs each. Original app: 63 of 80 right, 17 wrong day. Codex copy: 64 of 80 right, 0 wrong day, 16 clarifying questions with no calendar call ("today in two weeks", "second Friday in January"). By the brief's own condition the work is open. The two phrasings are now known cases for the next brief.

## Check the brief before the build

Give the brief to a fresh chat with no history. Ask only for the questions whose answer would change the work (here: may the app ask back on an unclear date?). Answer each in the brief. Write the held-out cases with expected values before the first build, store them outside the worker's copy and record their hash. Run old and new versions on them with the same reference date; count right call, wrong call and no call apart. The worker's table is its evidence; acceptance comes from the held-out run.

**Edition 27 sources:** chapter 13, “Der Auftrag” (“The brief”): “Was aus der Fehlermeldung in den Auftrag kommt” (“What goes from the bug report into the brief”), “Was Autark am Auftrag prüft” (“What Autark checks in a brief”), “Dein Lauf 13” (“Your run 13”), “Gegenprobe 13” (“Countercheck 13”); recordings: runs/lauf-09-woche-tabelle-01/, runs/dein-lauf-13-claude/, runs/dein-lauf-13-codex/, runs/dein-lauf-13-fragen/.
