# Downloads and availability

| Item | Availability |
| --- | --- |
| German human book, edition 27 (PDF, 243 pages) | [Download](de/downloads/27/KI_ins_eigene_Produkt_Ausgabe27.pdf) |
| Recordings of the runs in edition 27 (ZIP) | [Download](https://github.com/teydra/ai-in-your-product/releases/download/de-27/KI_ins_eigene_Produkt_Aufnahmen_Ausgabe27.zip) · [pages on the website](https://stanislaushees.com/b/1/laeufe/) |
| German human book, edition 26 (PDF, 253 pages) | [Download](de/downloads/26/KI_ins_eigene_Produkt_Ausgabe26.pdf) |
| Read on the website, with one companion page per book page | [stanislaushees.com/b/1](https://stanislaushees.com/b/1/) · [read online](https://stanislaushees.com/b/1/lesen/) · `https://stanislaushees.com/b/1/26/<page>/` |
| German human and AI package, edition 26 (ZIP) | [Download](de/downloads/26/KI_ins_eigene_Produkt_Menschen_und_KI_Ausgabe26.zip) |
| Every German page as text, with index | [Pages](de/human/pages/26/README.md) · [index.json](de/human/pages/26/index.json) |
| Every German AI page, with index | [AI pages](de/ai/pages/26/README.md) · [index.json](de/ai/pages/26/index.json) |
| German AI knowledge (entry, catalogue, 209 sections) | [Knowledge](de/ai/knowledge/README.md) |
| Selected German cover and separate parts | [Cover](assets/covers/README.md) |
| Companion resources | [Resources](resources/README.md) |
| English human book and AI package | Translation planned |
| Earlier German edition 25 (PDF, ZIP, every page) | [PDF](de/downloads/25/KI_ins_eigene_Produkt_Ausgabe25.pdf) · [ZIP](de/downloads/25/KI_ins_eigene_Produkt_Menschen_und_KI_Ausgabe25.zip) · [pages](de/human/pages/25/README.md) · [AI pages](de/ai/pages/25/README.md) · `https://stanislaushees.com/b/1/25/<page>/` |

## Checksums (SHA256)

| File | SHA256 |
| --- | --- |
| `KI_ins_eigene_Produkt_Ausgabe27.pdf` | `e643af542e8e82a0481db5c75eb6ab8b97b676717c7aa7e0e365c5a824ce2de4` |
| `KI_ins_eigene_Produkt_Aufnahmen_Ausgabe27.zip` | `92ae0a42a35393df58664fc3da68888e7974f9750ee9c05b95303973c4c99598` |
| `KI_ins_eigene_Produkt_Ausgabe26.pdf` | `7ff12bd1548e790c13c0b090d521ab1a1d6058a8e1857cb8cd4c0ab5b5ff38db` |
| `KI_ins_eigene_Produkt_Menschen_und_KI_Ausgabe26.zip` | `8fdad39c9d2d825320a8295367300facfd96f7728718b08836e3abd1ca6f3494` |
| `KI_ins_eigene_Produkt_Ausgabe25.pdf` | `343fa189307cb86e79c648a5703d5f3dc81fe27ad98f96e3788d515a1679ab26` |
| `KI_ins_eigene_Produkt_Menschen_und_KI_Ausgabe25.zip` | `f66949ca3c1fc068ec5abbd3f500a609c36c54bf9c0b2b11adf25e12b48b5b3a` |

The edition-26 files are attached to the [GitHub release `de-26`](https://github.com/teydra/ai-in-your-product/releases/tag/de-26), the edition-25 files to [`de-25`](https://github.com/teydra/ai-in-your-product/releases/tag/de-25). The website serves the identical PDFs (same SHA256) at [stanislaushees.com/b/1/downloads/KI_ins_eigene_Produkt_Ausgabe26.pdf](https://stanislaushees.com/b/1/downloads/KI_ins_eigene_Produkt_Ausgabe26.pdf) and […Ausgabe25.pdf](https://stanislaushees.com/b/1/downloads/KI_ins_eigene_Produkt_Ausgabe25.pdf). You can also download the whole repository with GitHub's **Code > Download ZIP**.

The ZIP contains the PDF, the text of every page, one AI page per book page, the AI knowledge and a small read-only loader (`python loader.py ai 92`, `python loader.py human 92`). Loading a page never runs a product action or a model call.

[Published editions](RELEASES.md) · [Machine-readable edition index](editions.json)
