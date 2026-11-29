# Stage212｜CI 驗收測試除錯紀錄

## First CI attempt
- Workflow: `Stage212 deterministic score acceptance`
- Run ID: `46245120622`
- Result: `failure`
- Job: `score-acceptance`
- Failure message: `V1-Rebuild-1-CR1.Pool10: expected five unique numbers`

## Root cause
The initial test helper defaulted to validating five values for every field, including the ten-number Pool10 column. The source prediction CSV was not shown to be wrong; the test harness had an incorrect Pool10 length expectation.

## Corrective change
- Updated `scripts/test_stage212_score.py` so the parser accepts an explicit expected count.
- A5/B5 continue to require five unique values.
- Pool10 now requires ten unique values.
- Corrected script commit: `6310f3c9f4d0e7ead9bfb0e50f7e39e92a21ac61`.

## Recheck performed
A fresh read of the exact Stage211 prediction CSV and Stage212 acceptance JSON was used for a separate deterministic arithmetic recheck after the correction:
- Seven model rows parsed.
- Positive Pool10 total hits: 8.
- Positive union covered: 04, 17, 28, 34 (4/5).
- R3 false exclusions: 17, 28; correct exclusions: 8/10 (80%).
- R3/positive overlap: 01, 02, 16, 17, 24, 25, 28.
- Drawn conflicts: 17, 28.
- Recheck result: `LOCAL_RECOMPUTE_PASS`.

## CI status boundary
The first GitHub Actions run failed on the test helper's Pool10-length assumption. The corrected script has been committed to the PR branch, but no completed GitHub Actions run for the corrected head has yet been observed. Therefore CI remains `NOT_YET_PASS`; do not describe Stage212 as CI-passed or merge-ready on the basis of the local arithmetic recheck.

No pre-draw prediction, Stage211 lock, master data, or model artifact was changed. Production authorization remains false.
