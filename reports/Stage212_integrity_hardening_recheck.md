# Stage212｜第二層完整性強化複核

- Review scope: PR #12 current head after CI test hardening.
- Finding: the prior test validated score arithmetic but did not cryptographically pin the exact Stage211 prediction CSV bytes. A changed source CSV could potentially preserve the asserted score totals and still pass.
- Corrective action: the acceptance script now recomputes the Git blob SHA-1 for `reports/Stage211_all_model_predictions.csv` and requires the immutable blob `928141344d1f64aaf0a33d1188b6ea6c1b409226`.
- Additional guards: pins Stage212 stage/type/parent lock ID/parent commit/date/period/result-source-status metadata; requires the acceptance JSON model roster to match the seven-model lock.
- Updated script commit: `59eae1b914c98118eae4ed127f3e995873e7887d`.
- Updated script blob: `3cd7a2c693415ed23e38772a848430266eb956b7`.

## Re-execution

- Workflow run: [46245417846](https://github.com/686wntod-dev/539/actions/runs/46245417846)
- Tested PR merge ref commit: `cf308cf1b91546ff8f6b4838af90bf3a71aaefd8` (includes updated head `59eae1b...` and base `a3d65b3...`).
- Job: `score-acceptance` — all steps completed successfully.
- Output: `STAGE212_ACCEPTANCE_PASS`.
- Recomputed: positive Pool10 hits 8; positive union 4/5; R3 correct exclusions 8/10 (80%); false exclusions 17,28.

## Remaining boundaries

- PR #12 remains open and unmerged.
- No human review submission is recorded.
- This is an automated integrity/arithmetic acceptance for one locked draw, not an independent human audit, model-performance validation, or Production authorization.
- The Stage211 source prediction CSV remains pinned and unchanged; Stage212 remains Shadow-only; `production_authorized=false`.
