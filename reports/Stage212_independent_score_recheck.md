# Stage212｜獨立逐列評分複核

## Inputs
- Immutable prediction source: `reports/Stage211_all_model_predictions.csv`
- Prediction source Git blob: `928141344d1f64aaf0a33d1188b6ea6c1b409226`
- Draw: `04 12 17 28 34`
- Rule: positive Pool10 hits = intersection(Pool10, draw); reverse correct exclusions = excluded10 minus draw; reverse false exclusions = excluded10 intersect draw.

## Recomputed results from the seven CSV rows

| Model | A5 hits | B5 hits | Pool10 hits | Intersection |
|---|---:|---:|---:|---|
| V1-Rebuild-1-CR1 | 0 | 0 | 0 | — |
| V2-New-1-CR1 | 0 | 0 | 0 | — |
| R3-New-1-CR1 | 0 false exclusions | 2 false exclusions | 8 correct / 2 false | false: 17, 28 |
| AI-1-Legacy-CR1 | 0 | 2 | 2 | 28, 34 |
| AI-1-TieSeed-CR1 | 0 | 2 | 2 | 28, 34 |
| AI-2-19F-CR1 | 0 | 2 | 2 | 04, 28 |
| AI-3-Full4036-CR1 | 2 | 0 | 2 | 17, 34 |

## Aggregate checks
- Positive model Pool10 hits: 8 across six positive model rows.
- Positive Pool10 union: 04, 17, 28, 34 (4 of 5); missing 12.
- R3 excluded-10: 14, 16, 15, 25, 02, 17, 28, 24, 01, 11.
- R3 false exclusions: 17, 28 (2); correct exclusions: 8; single-draw precision 8/10 = 80%.
- R3-positive overlaps in the locked pools: 01, 02, 16, 17, 24, 25, 28. Drawn conflict numbers: 17, 28.

## Integrity and review state
- This recomputation is based on the exact Stage211 CSV blob listed above; it does not retrain or regenerate predictions.
- The source CSV's `hits_next_draw` column remains `SEALED`; this report does not alter that original file.
- Stage212 JSON and Markdown are separate append-only scoring records.
- Pull request #12 currently has no submitted reviews and no Actions workflow runs or commit status checks on its head commit. Therefore this is a source-level arithmetic cross-check, **not CI PASS or independent human approval**.
- No historical lock or model artifact was modified. Production remains unauthorized.
