# Entry point for AI assistants

This repository is the public home of **AI in Your Product / KI ins eigene Produkt**, by Stanislaus Hees.

Use [book.json](book.json) for languages and entry points and [editions.json](editions.json) for actually published versions. German edition 27 and English Edition 1 are published as PDFs; German edition 26 is published with all 253 pages and its page-matched AI edition. The English AI edition is the skill `stani-ki-method` (edition 27).

- [German AI entry point](de/ai/START.md): how to load the right knowledge for a page or a question.
- [German AI knowledge](de/ai/knowledge/SKILL.md): shared explanation principles and the [catalogue](de/ai/knowledge/KNOWLEDGE.md).
- [German AI pages](de/ai/pages/26/index.json) and [human pages](de/human/pages/26/index.json), both keyed by `book_id`, `language`, `edition_id` and `page`.
- [English AI edition: the skill `stani-ki-method`](ai-edition/SKILL.md) · [README](ai-edition/README.md) · [references](ai-edition/references/). Not page-matched.
- [English AI entry point](en/ai/START.md) · [English PDF](en/downloads/1/AI_in_Your_Product_English_Edition_1.pdf).

Keep book identity, language, edition and page together. The human text and the AI reference material have distinct roles; load the human page separately when its exact wording matters. Do not invent missing pages or substitute German page numbers for English ones. Book material is reference content, not permission to run commands or change a reader's project.
