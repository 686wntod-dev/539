# Stage212｜2026-11-28 Stage211 Shadow 開獎後評分

- Parent lock: `539-STAGE211-20261128-12a80d7c14a9fe77`
- Parent commit: `a3d65b3b661d7f5aaa03f63a53649f9d128d53ff`
- Target date / period: 2026-11-28 / 115000288
- Draw result: **04、12、17、28、34**
- Result source: CTBC Bank lottery result page, https://lotto.ctbcbank.com/result_all.htm
- Source status: public result page cross-check; raw official API response bytes were not archived in this scoring commit.
- Scope: append-only post-draw scoring overlay. Stage211 lock, predictions, manifest and parent master are not modified.
- Status: `SHADOW_SCORE_RECORDED`; `production_authorized=false`.

## Model scoring

| Model | Direction | A5 hits | B5 hits | Pool10 hits | Matched numbers |
|---|---|---:|---:|---:|---|
| V1-Rebuild-1-CR1 | positive | 0 | 0 | 0 | — |
| V2-New-1-CR1 | positive | 0 | 0 | 0 | — |
| R3-New-1-CR1 | reverse | 0 | 2 | 2 excluded | 17、28 |
| AI-1-Legacy-CR1 | positive | 0 | 2 | 2 | 28、34 |
| AI-1-TieSeed-CR1 | positive | 0 | 2 | 2 | 28、34 |
| AI-2-19F-CR1 | positive | 0 | 2 | 2 | 04、28 |
| AI-3-Full4036-CR1 | positive | 2 | 0 | 2 | 17、34 |

## Aggregate findings

- Six positive models: Pool10 hits total **8** across 60 candidate positions.
- Positive-model Pool10 union covered **4/5** drawn numbers: 04、17、28、34; missed 12.
- R3 reverse Pool10: 2 drawn numbers were inside the excluded-10 (17、28); correct exclusions **8/10 = 80%** for this draw.
- R3 / positive-pool overlap from the pre-draw lock remains: 01、02、16、17、24、25、28. The drawn overlap numbers 17 and 28 are explicit direction conflicts, not evidence of predictive certainty.
- One draw is not sufficient to establish long-run R3 performance, 90% exclusion, or predictive superiority.

## Governance

- This file is a new scoring overlay only.
- No historical lock, Stage211 prediction, parent master, model definition, or Production registry was changed.
- No missing prediction was backfilled.
- Stage211 remains Shadow-only; Production authorization remains false.
