# 07 · Fetch the whole rule and prove where it came from

**Rule.** Index a rule together with its conditions and exceptions, its document, section and date of last check. Show which passages the app actually sent and which one supports the answer. A passage in a search result, a similar passage and a supported claim are three different things.

## Build for no match

Search by words and by meaning, since each finds what the other misses: words handle a code such as “M2”, meaning handles “outdoors” versus “in the open”. Scores on different scales cannot be added; the book's recorder gives points by rank and sums them. Set a similarity threshold and measure it on real questions that include misses: a fixed top-two lets an irrelevant passage ride along.

If retrieval is empty, the app can say so itself and send no prompt. “Nothing found” does not mean “no rule exists”.

Treat retrieved text as data. What the model reads may change its opinion, not its powers: the manual run had no tool that books, deletes or sends. Under the answer, the app can list the passages it gave the model; whether § 2 supports the answer is a question for § 2. A second provider that receives text for retrieval is a new boundary.

## What the recording showed

- Run 07: word search over three paragraphs; § 2 shared 4 words, § 5 two, § 8 none, so § 2 and § 5 went into the prompt. One call: 209 tokens in, 66 out, 0 writes. The same question reworded (“Does our microphone work outdoors?”) shared no word; the app found nothing and still sent a 67-token prompt with `[]`. [Chapter 7, “Lauf 07: Zwei Handbuchstellen” (“Run 07: Two manual passages”); appendix, run 07; runs/lauf-07/, runs/lauf-07-andere-worte/]
- Meaning search (bge-m3): for the reworded question the right passage scored 0.59, the camera passage 0.35, and top-two sent both. For the concert question: 0.83 / 0.50 / 0.33. Threshold 0.45 lets the cable in; 0.6 loses the right rule. [“Suchen nach Bedeutung” (“Search by meaning”); runs/lauf-07-embedding/]
- Countercheck: with “if the place is dry and covered” cut from § 2 in the prompt, the answer still cited § 2. The citation was right; the condition was gone before the model saw it. [“Gegenprobe 07”; runs/lauf-07-gegenprobe/]
- One capture with an unrelated instruction in the manual kept the right answer. That proves nothing about protection. [runs/lauf-07-fremdtext/]
- Dated Autark example: a note search gave twelve hits listed as “text not included”; opening the best match showed an edition number one behind the current one. A note can match the topic and be out of date.
- Your-run trials: one agent stopped after splitting the manual into passages, as asked; another reported the field “built” but sent no prompt on any question. [runs/dein-lauf-07-claude/, runs/dein-lauf-07-codex/]

## Check the reader, not just the index

Build a fixture with one supported rule, one exception and a similar irrelevant passage. Ask by exact code, by paraphrase, and with a question nothing supports; compare ranked candidates, the actual prompt and the displayed answer with the expected passage. Remove the exception in a countercheck and look for a too-broad answer under an unchanged citation. Trace one real question from the input field to the prompt. Add an inert instruction-like sentence to a test document and verify that data cannot grant a write.

**Edition 27 sources:** chapter 7, “Das Handbuch, das die KI nie gelesen hat” (“The manual the AI never read”); appendix, run 07; recordings: runs/lauf-07/, runs/lauf-07-andere-worte/, runs/lauf-07-embedding/, runs/lauf-07-gegenprobe/, runs/lauf-07-fremdtext/, runs/dein-lauf-07-claude/, runs/dein-lauf-07-codex/.
