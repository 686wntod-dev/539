# Stage179 Cleanroom Preflight — 2026-11-29

Status: BLOCKED_INPUT_IDENTITY / NO_TRAINING_EXECUTED
Related contract: `stage179_cleanroom_rebuild_contract_v1.md`
Scope: verify currently materializable Library inputs and CR1 trainer source bytes only.

## 1. Materialized files and byte-level checks

| File | Bytes | SHA256 | Result |
|---|---:|---|---|
| `master_4043_2026-11-23_official_evidence_appended.csv` | 3,519,609 | `24abd0b9388b48bb0ce07e395673feadefa39491a0682b2fb2adb532ac0499c3` | Exact match to Stage173 enriched candidate; NOT Stage179 source master |
| `train_V1_V2_R3_CR1.py` | 1,860 | `9c802d713270599bf839dbf82ad0eb31d5bbf9417049087fe48c9589f34e469c` | Manifest hash match; Cleanroom replacement |
| `train_AI2_19F_CR1.py` | 1,420 | `393930d945efb8e30a1c7665fffd7e973b604398371163faf8484de1b4adade5` | Manifest hash match; Cleanroom replacement |

The enriched master has 4043 rows, 40 columns, dates 2014-01-01 through 2026-11-23, unique dates, and all rows marked row_valid=True. Its final row is 2026-11-23, numbers 04,07,22,30,34. This confirms the Stage173 enriched candidate bytes, not the Stage179 parent candidate bytes.

## 2. Explicit Stage179 master mismatch

Stage179 source master expected:
- rows: 4043
- SHA256: `778214d7906c45d8dfd886eb5a52653868c6a4d874cdfb474d8aeb8199df0ce3`

Materialized candidate SHA256:
- `24abd0b9388b48bb0ce07e395673feadefa39491a0682b2fb2adb532ac0499c3`

These hashes differ. The enriched candidate cannot be substituted for the Stage179 master in a Stage179-lineage reproduction. No attempt was made to strip metadata columns or reconstruct the older file because that would not recover its original bytes.

## 3. Runtime source gap

The required CR1 Runtime v1 is recorded in the Library inventory as 7,781 bytes, SHA256:
`14139a3a8067c1694d534f33948471003a50fc5c9548ec3db8b8d0a6bc4cc7da`.

Its exact raw bytes were not materialized in this preflight. The two trainer scripts import this runtime by local filename, so the trainer scripts alone are not an executable bundle.

A different verified runtime copy with SHA `c6d01f06a4cc51b207a9ad3bc374c79c506f0df09a64a36443976504b1bf9b67` and the 4037 variant SHA `fe0d2a5daf11e1be08fec302dff5715bb514fc97cc447ea00ff42840d51ce387` are distinct artifacts and must not be silently substituted.

## 4. Syntax checks

Both materialized trainer scripts passed Python 3.13.5 syntax compilation (`py_compile`). This is a syntax-only check. It does not prove imports, runtime compatibility, training correctness, or reproducibility.

Environment observed: Python 3.13.5; Linux x86_64, kernel 6.18.57, glibc 2.41. Full dependency lock was not established.

## 5. Gate decision

| Gate | Status |
|---|---|
| Exact Stage179 master bytes | BLOCKED_NOT_MATERIALIZED |
| CR1 V1/V2/R3 trainer bytes | PASS_HASH_MATCH |
| CR1 AI2 19F trainer bytes | PASS_HASH_MATCH |
| Runtime v1 raw bytes in execution workspace | BLOCKED_NOT_MATERIALIZED |
| Complete environment lock | BLOCKED |
| Trainer syntax compilation | PASS |
| Training execution | NOT_RUN |
| Independent second-run comparison | NOT_RUN |
| New prediction or lock | NOT_CREATED |
| Production authorization | FALSE / P0 HOLD |

## 6. Next permitted action

Recover the exact Stage179 parent master bytes (SHA `778214d7...`) and exact CR1 Runtime v1 bytes (SHA `14139a3a...`) into the execution workspace, then pin a complete dependency lock. Until then, do not run the trainer against the Stage173 enriched candidate and do not label any output Stage179 replay.
