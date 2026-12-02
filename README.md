# Athenaeum Enrichment Swarm

Athenaeum Enrichment Swarm is a Muse Ember hackathon project that enriches thin library catalog records from Ex Libris Primo with subjects, a one-sentence description, and audience tags.

Every field is verified against the source record before it is kept, and anything invented or unsupported is dropped.

## How it works

### Deterministic prep layer

prep_records.py validates each record, sorts it rich or thin, and writes one prompt file per record. It uses no network, no API calls, and no model calls, so fetching and sorting cost zero tokens.

### Ember enrichment step

For each record, Ember adds subjects, a one-sentence description, and audience tags, working only from that record's own text, and lists anything it considered and dropped, with a reason.

### Verifier pass

A separate verifier pass rechecks every added field against the source record, keeps what the text supports, and moves anything unsupported or only weakly supported to dropped.

## Files in this repo

- prep_records.py — deterministic prep script that validates each record, sorts it rich or thin, and writes one prompt file per record.
- records-batch2.json — source catalog records for the main run; the only truth the verifier checks against.
- enriched-smoke.json — Ember-enriched output for the smoke test.
- enriched-batch.json — Ember-enriched output for the main run from Round B.
- verified-batch.json — verifier-pass output with supported fields kept and the rest dropped.
- verifier-summary.md — verifier report of kept fields, fields moved to dropped, and original-field fixes.
- token-log.md — per-session token totals for the smoke test and Rounds A, B, and C.
- prompts/ — folder holding one prompt file per record, written by the prep script.

## Results

Smoke test: 3 records. The thinnest one, a journal with no description, received no invented description.

Main run: 12 records, 8 rich and 4 thin, and every thin record received zero added fields.

Verifier pass (taken from verifier-summary.md): 27 added fields kept, 0 moved to dropped, and 0 original fields fixed.

Smoke test catch: an independent review flagged one kept audience tag, "general audiences," as too weak because the record never names an audience, and that catch became a stricter rule for the main run.

## Token use

Per-session totals from token-log.md:

- Smoke test session: 283,934 total tokens (Input 273,059 including Cached 216,260; Output 10,875), 6 turns.
- Round A (prep script): 490,477 total tokens (Input 474,864 including Cached 411,796; Output 15,613), 10 turns.
- Round B (batch enrichment): 843,633 total tokens (Input 814,240 including Cached 714,864; Output 29,393), 13 turns.
- Round C (verifier pass): 960,160 total tokens (Input 944,323 including Cached 855,500; Output 15,837), 16 turns.

Grand total across the four sessions: 2,578,204 tokens.

At full Muse Ember list price, the whole build cost under thirty cents of the ten dollar hackathon budget.
