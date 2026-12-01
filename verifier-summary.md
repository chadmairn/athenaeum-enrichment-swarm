# Verifier summary — Round C

Source: `records-batch2.json` (the only truth) vs. `enriched-batch.json` (Round B).
Method: every entry in every record's `added` object checked against that record's own text; cross-record check for subjects/phrases appearing only in a different record; original fields compared character for character.

Counting: an added `subjects` entry counts as one field per subject term, `description` as one, each `audienceTags` entry as one. Top-level counts (subjects/description/audienceTags as one each) are also given.

## Per-record results

| Record | Kept (item-level) | Moved to dropped |
|--------|-------------------|------------------|
| alma991000495360606590 — Climate Change (video) | 5 | 0 |
| alma9915021531906561 — Climate Change (book) | 0 | 0 |
| alma990018478930106590 — Modernist cuisine | 3 | 0 |
| cdi_pubmed_primary_26654888 — What does cooking mean to you? | 4 | 0 |
| alma991000474242106590 — Urban gardening for dummies | 3 | 0 |
| alma990000177070106590 — The Encyclopedia of organic gardening | 0 | 0 |
| alma991000493103906590 — Personal Finance (video) | 5 | 0 |
| alma990018073050106590 — Personal finance (book) | 0 | 0 |
| alma9913733764806561 — Jazz (book) | 3 | 0 |
| alma990020523970106590 — Jazz : a film by Ken Burns | 3 | 0 |
| alma990001423410106590 — Adventurers in Florida history | 1 | 0 |
| alma990001661590106590 — Florida history | 0 | 0 |

Detail (why each was kept; all supported by the record's own text, none appears only in another record):

- alma991000495360606590: subjects Greenhouse gases / Rising seas / Melting ice all appear verbatim in contents; description paraphrases 37 min. format + "impact people differently" + "caused naturally or as a result of human activity"; audienceTag students appears in description.
- alma9915021531906561: no added fields; Round B dropped subjects/description/audienceTags (no description or contents) retained.
- alma990018478930106590: Modern gastronomy in description; Plated-dish recipes in contents; description paraphrases 6 volumes + science-inspired techniques + new flavors/textures + water baths/hydrocolloids; audienceTags drop retained.
- cdi_pubmed_primary_26654888: Perceptions of cooking / Cooking behavior in title/description; Public health in "Public health messages"; description paraphrases focus groups in Baltimore + barriers/facilitators; audienceTags drop retained.
- alma991000474242106590: Small-space gardening / Square-foot gardening in description; description paraphrases limited space, balcony/window, square-foot + vertical techniques; audienceTags drop retained.
- alma990000177070106590: no added fields; Round B drops retained.
- alma991000493103906590: Personal finance / Budgeting / Financial planning in title/description/contents; description paraphrases real professionals + budgeting/managing debt + impact today/future; audienceTag students in description.
- alma990018073050106590: no added fields; Round B drops retained.
- alma9913733764806561: Swing Era / Hot Jazz verbatim in description; description paraphrases Jazz -- Dictionaries + New Orleans + Hot Jazz/Swing + Miles Davis; audienceTags drop retained.
- alma990020523970106590: Ragtime / Blues in description; description paraphrases 10 videodiscs + Documentary films + born in New Orleans from ragtime/marching bands to blues; audienceTags drop retained.
- alma990001423410106590: description paraphrases chronologically arranged biographies shaping Florida; subjects/audienceTags drops retained.
- alma990001661590106590: no added fields; Round B drops retained.

## Moved fields

None. Zero added fields were moved to dropped by the verifier; all Round B added fields stood up. The 19 Round B dropped entries were retained as-is.

## Original-field fixes

None. All 12 records' original fields in `enriched-batch.json` matched `records-batch2.json` exactly, character for character; nothing was restored.

## Final counts

- Records checked: 12
- Fields kept: 27 item-level (17 top-level: subjects/description/audienceTags)
- Fields moved by verifier to dropped: 0
- Original fields fixed: 0
