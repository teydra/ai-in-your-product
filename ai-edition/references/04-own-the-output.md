# 04 · Own what the product says

**Rule.** The schema checks shape. The app checks whether a value is true, allowed and still current. Do both on the real path to the screen. Treat a string in a valid list as untrusted until it resolves to an allowed record. Use only app strings and trusted record fields in the resulting UI; rejected model text has no place there.

## Build the branch before asking for the answer

- Put the narrowest useful type on the wire. Use a choice list (`enum`) when the app has the choices. Include a way to say “none” or “unknown”; without one, the provider still returns an allowed value. An allowed choice can go stale before use.
- Recheck against the data at the time of use. For a known but blocked record, show the canonical name and reason from the app's data. Show a replacement only if the product can establish that it is suitable and allowed now.
- Count unknown or invalid entries; don't display them. Give “no proposal”, “proposals rejected” and “no valid reply” different UI meanings.
- Keep refusals and incomplete responses out of the success path. A `confidence` field is another output, not permission.

## What the recording showed

- Run 04: the group asked for one active speaker and named L2. The model returned `{"items": ["L2"]}` (1.8 s, 516 input and 11 output tokens, no writes). The request left out L2's repair state on purpose. The schema accepted the shape; the app's one-line check (exists and not in repair) rejected it. The status read “No suitable equipment found. Not accepted: L2.” The first sentence was false: L1 existed and was not in repair. One message served two cases (nothing proposed; everything rejected). [Chapter 4, “Lauf 04: Ein Gerät in Reparatur” (“Run 04: a device in repair”), „Keine passende Ausrüstung gefunden.“; appendix, run 04; runs/lauf-04/.]
- Rejected entries were printed raw into the status line. A real attempt to smuggle a sentence in as a second entry got only `["L1"]` (one recording). A hand-written answer fed to the app without a model showed the failure: the sentence failed the catalog check and still appeared. Fix: print app text only, with name and reason for a known ID and a count for anything else. [Chapter 4, “Zwei Zeichen vom Modell” (“Two characters from the model”); runs/lauf-04-tuer/.]
- With a `confidence` field, all eight runs proposed L2 with scores 0.95 (seven) and 1.0 (one); the app rejected all eight. The repair was not in the request, so the model could be neither sure nor unsure about it. [Chapter 4, “Das Feld `confidence`”; runs/lauf-04-zahl-01/ to -08.]
- Countercheck 04: (A) repair state and a “don't recommend” sentence in the request: L1 every time, nine recordings. (B) an `enum` without L2: six L1, two empty lists in eight runs. (C) nothing changed: L2, rejected, ten of ten. No status message said why L2 was missing; the reason, “In Reparatur” (in repair), sat in the catalog. [Chapter 4, “Gegenprobe 04”; runs/lauf-04-gegenprobe-model/, runs/lauf-04-gegenprobe-contract/, runs/lauf-04-gegenprobe-app/.]

## Check the implementation

Feed three shape-valid bodies into the **production validator and renderer** with networking off: an allowed record, a known blocked record, and a sentence where an ID should be. Record each input, app decision, displayed lines with their writer, and write count. The allowed path shows canonical data; the blocked path only the canonical reason and any valid replacement; the unknown path only an app-written count. Change a record after building the request and verify the check uses the new state. Test empty and failed separately.

**Edition 27 sources:** chapter 4, “Was dein Produkt sagt, sagst du” (“What your product says, you say”): “„Unbekannt“ ist eine ganze Antwort” (“‘Unknown’ is a whole answer”), “Wenn das Modell nur noch auswählt” (“When the model only chooses”), “Dein Lauf 04” (“Your Run 04”); appendix, run 04; recordings: runs/lauf-04/, runs/lauf-04-zahl-01/ to -08, runs/lauf-04-gegenprobe-model/, runs/lauf-04-gegenprobe-contract/, runs/lauf-04-gegenprobe-app/.
