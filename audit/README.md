# Claim audit

Every factual claim we publish gets a row in `claims.csv`. GitHub shows the file as a table you can sort and search.

## How it works

Each row is one claim, written in plain words, with the source we checked it against, where in that source it is, what we found, and what to fix. `check.py` reads the ledger and the documents it covers and fails if any number written in digits or any link in a covered document has no row. GitHub runs it on every push, so new copy cannot slip in unaudited.

Run it yourself:

```
python3 audit/check.py            # coverage check, the same one GitHub runs
python3 audit/check.py --report   # list every open claim and caveat with its fix
python3 audit/check.py --strict   # the publish gate: fails unless every claim is verified
```

The rule for publishing is that `--strict` passes. Coverage passing only means nothing is missing from the ledger, not that everything is true.

## Columns

| Column | What goes in it |
|---|---|
| `id` | A stable label such as `OPED-07`. Never reuse one. |
| `doc` | The file the claim appears in. |
| `line` | Where it was when last checked. Lines move as the text changes; the id does not. |
| `claim` | The claim as a plain sentence, in English, close to the original. |
| `numbers` | Every number the claim writes in digits, separated by semicolons, exactly as written (`1,456`, `32.5`). |
| `doc_urls` | Every link the document uses for this claim, separated by semicolons. |
| `status` | One of the five below. |
| `source_kind` | `primary` (the court opinion, the NEPR order, the statute, the audit, the paper itself), `secondary` (news or a summary of a primary source), `own_calc` (our arithmetic) or `opinion` (an argument, labeled as such). |
| `best_source` | The strongest source we have read, even if the document links a weaker one. |
| `locator` | Page, chapter, section or table in that source. |
| `evidence_note` | Where in our research notes the check is written up. |
| `fix` | What to change in the text or the citation. Required for anything short of `verified`. |
| `checked_on` | Date of the last check. |
| `calc`, `expected` | For our own arithmetic: the expression and the result we print. The check recomputes it. |

## Statuses

- `verified`: matches a source we read. Nothing to change.
- `verified_caveat`: true, but the text or citation should carry the caveat in `fix`.
- `partial`: partly true or worded too strongly. Do not publish until `fix` is applied.
- `unverified`: not yet checked against a source we have read.
- `wrong`: contradicted by the source. Remove or correct.

## Rules we hold ourselves to

1. A claim is verified only against a source someone actually opened. A search snippet or another writer's summary makes a claim `secondary` at best.
2. Prefer the primary source. If the document links a news story but the NEPR order says the same thing, put the order in `best_source` and change the link.
3. Our own arithmetic goes in `calc` so anyone can rerun it. If a figure cannot be reproduced from stated inputs, it does not go in the text.
4. Numbers written in words ("cinco a cuatro", "siete años") still need a row. The script cannot see them, so the reviewer checks them by eye.
5. When a claim changes, update its row in the same commit.

The dollar figures used across the research also live in `reports/ledger.py`, with dates and sources. The claims ledger points to it where a claim rests on one of those figures.
