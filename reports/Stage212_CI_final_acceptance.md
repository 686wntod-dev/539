# Stage212｜CI 最終驗收結果

- Workflow: `Stage212 deterministic score acceptance`
- Successful run ID: `46245202354`
- Job ID: `141290699649`
- Tested head commit: `aff1e39f450f8983704ee98f228e49fefb63544b`
- Result: `STAGE212_ACCEPTANCE_PASS`
- Run URL: https://github.com/686wntod-dev/539/actions/runs/46245202354

## Machine output
- `positive_pool10_total_hits=8`
- `positive_union_covered=4/5`
- `R3_correct_exclusions=8/10 (80%)`
- `R3_false_exclusions=17,28`

## Failure-and-fix trail
- Initial run `46245120622` failed because the test helper incorrectly expected five values in Pool10.
- The test was corrected to require 10 unique values for Pool10 and five for A5/B5.
- Per-model assertions were simplified to explicitly encode A5/B5 expected hit counts.
- The corrected head completed the GitHub Actions job successfully; checkout, Python setup and the deterministic score recomputation all passed.

## What this proves
- The Stage212 acceptance values can be recomputed from the Stage211 locked prediction CSV by the committed deterministic test.
- The JSON score fields, positive union coverage, R3 false-exclusion counts, and overlap/conflict ledgers match the locked source for this one draw.

## What this does not prove
- No independent human review has been recorded in PR #12.
- This is a one-draw acceptance check, not long-run predictive validation.
- R3's 80% on this draw does not prove or disprove a long-run 90% target.
- No model promotion, Production deployment, or Production authorization is implied.

Stage211 lock and prediction source remain unchanged. Production authorization remains false.
