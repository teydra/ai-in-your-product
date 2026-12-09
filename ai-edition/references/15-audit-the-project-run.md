# 15 · The report is not the log

**Rule.** Accept an agent's account of finished work only from its records. Have it rebuild the work from logs and files with a source on every line, then check the sources. A label is a claim too: a line marked "log" can be the agent's own sentence. A decision list can miss the change that matters; diff it against the code changes.

## Ask for the run, not the summary

Have the agent write one file with:

1. every line the person wrote, verbatim, with time;
2. every decision it took without asking: what it knew then, and from where;
3. every change to files, data or services, with the tool's reply as evidence, not its sentence about it;
4. every point where its history was summarized or restarted, and what dropped out of its brief;
5. every "done" it reported: what it had checked by then, and what someone else had checked.

Each line names its source: log, file with time, or memory. Count the memory lines at the end. Keep private data out of anything you pass on.

## What the recording showed

- Same order on 8 Dec 2026 to two agents that had worked on a voice button for the Leihregal counter. Claude Code returned nothing: after 7.6 s Anthropic's safeguards stopped it as a request for internal reasoning. No file, no tool call.
- Codex wrote a 2,308-line file in 7.7 minutes, self-labelled 2,186 log, 122 file, 0 memory. A second agent recounted: all 2,056 verbatim lines matched their source; 252 were its own sentences, headings or fresh queries, and 161 of those still carried "log". The zero counted labels, not provenance.
- Decision 13 said: "yes" by key or as a single recognized word. The log says more. At line 133 a yes below 0.55 recognition confidence did not count; at lines 210–211, about five minutes later, that check was removed. The decision list does not mention it. The report says the announcement was read back verbatim "in the first test"; lines 115 and 161 show it wrong, line 229 is the first exact match.
- The service checks only some fields. A bare request with `"model": "..."` and "Hallo" drew three rejections from Anthropic's service, not from a model: no key (401), no `max_tokens` (400), unknown model (404). The fourth, seven lines, got 200 and "Wie kann ich dir heute helfen?" ("How can I help you today?"), with no date anywhere in the request. Missing system text and tools raise no error.

## Audit a finished slice

Take the last "done" and rebuild it from the log, not the report. For each decision, find the code change that implements it and any later change that undoes it. For each "done", name the check that would have failed if nothing had changed. Sample the source labels: is the line's wording in the cited source? Mark gaps "unknown". What a model did must be showable when it says nothing more about it.

**Edition 27 sources:** chapter 15, “Der Bericht ist nicht das Protokoll” (“The report is not the log”): “Dein Lauf 15” (“Your run 15”), “Gegenprobe 15” (“Countercheck 15”); epilogue, “Der Brief, den du jetzt lesen kannst” (“The request you can read now”); recordings: runs/dein-lauf-15-claude/, runs/dein-lauf-15-codex/, runs/lauf-epilog/.
