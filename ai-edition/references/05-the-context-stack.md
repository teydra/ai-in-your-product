# 05 · The conversation is state you manage

**Rule.** Know where context lives between calls, who owns it, and what is actually sent next. “It remembers” is not a storage design. Isolate conversations and durable product state. State after a write does not live in chat history.

## Give the stack a home

- Key conversation state by the authorized owner and conversation. Find out what survives another tab, another person, a server restart, a provider change and context compaction. One server-global array is one shared conversation, whatever the UI implies.
- Log the components of each request: stable prefix, history, latest input, tool definitions and results, memory opened, summaries. A summary replacing a decision or a quote is model-written text: label it, link the original, and keep binding decisions and verified product state apart from it.
- Set an input/output budget and keep valid tool-message pairings when trimming. A cache can change cost without changing what the model sees; streaming can change time to first visible output without changing what was sent. Measure both. Read the provider's contract for retained instructions, expiry and billing; the book's provider table is dated 8 December 2026.

## What the recording showed

- Sent alone, “Und am Sonntag?” (“And on Sunday?”) was an 811-token request whose only new line was the question. The model asked which device (mentioning an “M3” that exists nowhere) and which Sunday. It forgot nothing: that call never received the first question. [Chapter 5, “Drei Wörter, allein” (“Three words, alone”); runs/lauf-05-ohne-stapel/.]
- Run 05 kept the conversation in one in-memory list on the server and sent the whole stack. Request sizes: 818, 1,023, 1,133, 1,338 input tokens. The first question used 1,841 input and 178 output tokens over two calls; the follow-up 2,471 input and 138 output over two more. Request 1's 818 tokens were read and billed four times (3,272 of 4,312). Cache counters were zero. The list is empty after a restart and shared by everyone. [Chapter 5, “Lauf 05: Die App hebt auf” (“Run 05: the app keeps it”), “Was die Nachfrage kostet” (“What the follow-up costs”); runs/lauf-05/.]
- Countercheck: the first question was removed from request 3; the model's request, the calendar result and its reply stayed. The provider accepted it (HTTP 200) and the model still asked for M2 on Sunday the 13th: the device name sat in four other lines. Reply 1 had also said the device was reserved before and after the free window; the calendar showed only 10:00–14:00. That wrong sentence rode along in requests 3 and 4. Deleting a message did not delete its information. [Chapter 5, “Gegenprobe 05”; runs/lauf-05-gegenprobe/.]
- A dated Autark example (8 December 2026): Claude Code replaced a conversation of 247,121 tokens with a summary of 24,987 at 02:10, and three more times by 03:04. A model wrote each summary; what it leaves out stays in the log but is missing from the next request. [Chapter 5, “Aufgemacht: Autark” (“Opened up: Autark”).]

## Check the implementation

Ask a question with a distinctive reference in conversation A. Send an ambiguous follow-up in separate conversation B, then in A. Inspect the sent bodies, not just the replies. B must not contain A's hint; A must either retain it or explain that it is unavailable after a restart. Force a budget cut; verify binding decisions stay traceable and tool blocks still pair. Compare tokens, cache counters, time to first visible response and time to completion. Label a projected cost (the book projects about 7,500 tokens for a tenth question, four times the first) as a projection, not a capture.

**Edition 27 sources:** chapter 5, “Jedes Mal der ganze Stapel” (“The whole stack, every time”); recordings: runs/lauf-05/, runs/lauf-05-ohne-stapel/, runs/lauf-05-gegenprobe/.
