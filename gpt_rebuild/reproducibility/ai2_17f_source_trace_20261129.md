# AI2 17F source trace — 2026-11-29

## Result
Status: `PARTIAL_SOURCE_RECOVERY / STAGE179_EXACT_ARTIFACT_NOT_RECOVERED`.

The Library search recovered an executable transparent AI2 proxy script that has a `v3` switch which removes `last3` and `last5` from the 19-feature proxy, leaving 17 features. The script is a 300-tree ExtraTrees run over the 4034-row master with a 2026 holdout split. It compiles successfully. It is not evidence that the exact Stage179 17F trainer was recovered: Stage179 metadata specifies a 1000-draw / 39,000-row 17F challenger, and Stage179 manifest records a different serialized artifact.

## Recovered source bytes
- Library file: `run_AI2_300_single_model_proxy_original.py`
- Size: 3,247 bytes
- SHA256: `1928ef6d4291d327ad580b9c90df737ac7a4fae6a6a0de682d269fd3ce774c09`
- Python compile: PASS
- Its `v3` mode removes only `last3` and `last5`; the remaining 17 proxy fields are still proxy mappings, not verified original AI2 feature identities.
- Training settings in this script: ExtraTrees 300 trees, max_depth=4, min_samples_leaf=30, max_features=0.8, random_state=539. This differs from the Stage41 100-tree 17F artifact and does not reproduce Stage179's run.

## Artifact identity comparison
| Artifact | Size | SHA256 | Disposition |
|---|---:|---|---|
| Stage41 `artifacts/shadow/AI2_DEDUP_17F_ExtraTrees100_retrained.joblib` | 240,329 | `50609a36e6c7fbaf1bf96f678f93e389ab41f3432ed3aab1ffc487208b0b8d84` | 4039-era Shadow artifact, manifest-only in this retrieval |
| Stage179 `artifacts/AI2_17F_Dedup_Challenger.joblib` | 235,849 | `ca70b504420d1be5d278664ef27e37b83be901bf077103dedbfbe6d55b814efa` | Stage179 manifest identity; raw bytes not recovered |

These are different artifacts (different path, size and hash). Do not substitute Stage41 for Stage179. Stage179's exact 17F serialized bytes and exact 17F trainer remain unavailable in the current Library retrieval.

## Historical evaluation guard
- Stage14's quarterly rolling refit evaluation reported no Holm-significant tests (0/12); the 17F challenger did not establish a stable advantage over 19F or random expectation.
- Stage25's later QA likewise reported 0 Holm-significant tests and explicitly retained 17F as Shadow-only.
- Therefore 17F must not be promoted based on point estimates or a short sample.

## Next permitted work
1. Keep the Stage179 exact 17F binary hash as an unresolved retrieval target; never relabel the Stage41 binary.
2. Search only genuinely new archive locations for the 235,849-byte Stage179 binary or its exact trainer; do not repeat already completed broad Library scans without new evidence.
3. If the 300-tree v3 script is used, assign a new model ID and independent run manifest; do not call it Stage179 17F or use it to backfill historical locks.
4. Keep AI2 17F challenger Shadow-only. No new prediction lock or Production status change is authorized by this trace.

## Governance
No historical lock, Stage179 output, master, registry, or Production artifact was modified. This trace does not prove original AI2 recovery, predictive superiority, or any lottery outcome guarantee.
