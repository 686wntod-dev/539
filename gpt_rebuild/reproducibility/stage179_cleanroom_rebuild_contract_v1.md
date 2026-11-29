# Stage179 Cleanroom Rebuild Contract v1

Date: 2026-11-29
Status: SPECIFICATION_ONLY / NOT_EXECUTED
Scope: define a new, auditable Cleanroom rebuild path without altering Stage179 historical outputs, locks, model identities, or Production state.

## 1. Non-negotiable lineage boundary

Stage179 remains a historical Shadow candidate snapshot with cutoff 2026-11-23 and candidate master:
- rows: 4043
- candidate master SHA256: `778214d7906c45d8dfd886eb5a52653868c6a4d874cdfb474d8aeb8199df0ce3`

This specification does not assert that the Stage179 model binaries or its exact training program have been recovered. It does not recreate or backdate a historical Production identity. Any rebuild produced under this contract receives a new Cleanroom model ID, new artifact hashes, and a new run/lock ID.

Never overwrite Stage179 records or substitute artifacts from Stage171/176/182/206 as if they were Stage179 bytes.

## 2. Known Stage179 artifact inventory (hash references only)

The Stage179 manifest records these binaries, but the original bytes have not been recovered in the current audit:
- AI2 17F Challenger: 235849 bytes; SHA256 `ca70b504420d1be5d278664ef27e37b83be901bf077103dedbfbe6d55b814efa`
- AI2 19F retrained: 228809 bytes; SHA256 `38f382abe4b7835fe56190ab662dacbcfeb5773a84e31eac5cc16d018c7f4e3c`
- 18F ET: 685945 bytes; SHA256 `d1678a768c4491883dc16431eef38a7785d981b59578eab28af19e07a2c8b935`
- 18F HGB: 31312 bytes; SHA256 `21070b185717c9af9e3de735f2402232d31349e9503198f7f9d32018d0ae7015`
- 18F LOGIT: 1905 bytes; SHA256 `428fe62205b52aba453bfe684a3ae86af74bee08ce9eb4805feaac8491cb4ace`

A matching filename or a different-version binary is not proof of Stage179 byte recovery. Exact recovery requires bytes, size, and SHA256 all to match the Stage179 manifest.

## 3. Rebuild source inventory and limits

Available CR1 clean-room source references:
- Formal7 Cleanroom Runtime v1 SHA256: `14139a3a8067c1694d534f33948471003a50fc5c9548ec3db8b8d0a6bc4cc7da`
- V1/V2/R3 CR1 trainer SHA256: `9c802d713270599bf839dbf82ad0eb31d5bbf9417049087fe48c9589f34e469c`
- AI2 19F CR1 trainer SHA256: `393930d945efb8e30a1c7665fffd7e973b604398371163faf8484de1b4adade5`
- Formal7 4037 Runtime v2 SHA256: `fe0d2a5daf11e1be08fec302dff5715bb514fc97cc447ea00ff42840d51ce387`

These are Cleanroom replacement sources, not the exact Stage179 trainers. The known 19F CR1 trainer is not the missing historical Stage179 19F trainer. No Stage179 17F trainer has been recovered. AI1 Legacy/TieSeed are deterministic frequency/tie-break methods, not supervised 39000-row fits. AI3 is a transition-count method (K=2000), not a supervised 39000-row fit. Do not fabricate a trainer or binary for these slots.

## 4. Required immutable run bundle

Every future Cleanroom training/rebuild run must produce one immutable bundle with:

1. `run_manifest.json`: unique run ID, creation time with timezone, model IDs, lineage class `CLEANROOM_REBUILD`, status, and explicit `production_authorized=false`.
2. Input master bytes and SHA256, row count, date range, cutoff, period/date uniqueness, five-number validation, and source-evidence classification.
3. Exact source bytes for every runtime, trainer, feature builder, schema, and scoring script, each with SHA256.
4. Per-model configuration: method, feature names/order/dtypes/schema SHA, estimator or rule parameters, random seed, effective history, fit rows/samples, candidate rows per target, and model-family/dependence notes.
5. Environment lock: Python, OS, CPU/runtime details where relevant, and exact versions of numpy, pandas, scipy, scikit-learn, joblib and all other imported packages.
6. Exact CLI arguments and working-directory-independent invocation record.
7. Per-model outputs: serialized artifact SHA/size (if applicable), full 39-number score vector, stable rank order, A5, B5, Pool10, tie-at-cutoff metadata, and positive-vs-R3 overlap list.
8. A complete manifest covering every file in the bundle; no untracked outputs.
9. Independent second run from a clean environment. Compare artifact bytes where deterministic; otherwise compare all 39 scores and rankings with a predeclared numeric tolerance, and explain serialization variance.
10. Machine-readable acceptance report with PASS/FAIL per check and a list of unresolved blockers.

## 5. Per-model semantic requirements

- V1/V2/R3 18F supervised models: disclose actual feature schema, estimator parameters, target window, fit rows and samples.
- AI2 19F Proxy: disclose all 19 features and duplicate-signal pairs; keep Proxy label.
- AI2 17F Challenger: separate model ID and feature schema; no promotion or superiority claim without paired forward testing.
- AI1 Legacy and AI1 TieSeed: method `rolling_frequency`; effective history 20 draws; fit_rows=0; same-family vote dependency explicitly recorded.
- AI3: method `transition_count`; K=2000 and source-history range recorded; fit_rows=0.
- R3 exclusions: store exactly 10 excluded numbers, the 39-score/rank evidence, overlap with positive pools, and per-period false exclusions. A 90% target is not an acceptance pass until prospectively evaluated on a pre-registered sample.

## 6. Acceptance gates

A run may be labelled `CLEANROOM_REPLAY_PASS` only if:
- all inputs and source files match the declared hashes;
- all model outputs are structurally valid and complete;
- independent rerun passes the predeclared comparison;
- no future data leakage is detected;
- all ties and cross-model overlaps are explicit;
- the bundle is complete and its manifest verifies.

A Cleanroom replay pass is not Production approval and does not prove predictive advantage, winning probability, or R3 90% exclusion precision. Production remains governed by the existing P0 HOLD and requires separate independent review and deployment evidence.

## 7. Current execution status

This file is a contract/specification only. No Stage179 binary has been restored by this change; no model has been retrained; no prediction has been generated or locked; no Stage or Production status has been advanced.

## 8. Next execution prerequisite

Before any rebuild, recover and pin the exact input master bytes and all referenced CR1 source bytes into the execution workspace. Then execute only the explicitly scoped Cleanroom models for which source code and semantics are available. Mark unavailable model slots `BLOCKED_SOURCE_NOT_RECOVERED`; do not silently replace them.
