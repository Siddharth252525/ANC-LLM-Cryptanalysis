# Independent Research Repository Verification — 16 December 2026

**Status: main data integrity PASSED; reproducibility and selected comparison claims REQUIRE FOLLOW-UP.**

The repository is private. The checks below used the author-supplied Drive archive `ANC_COMPLETE_RESEARCH_20261216_063443.zip`, the three imported ZIPs, and the GitHub import status. This is an audit of stored artifacts, **not** independent model retraining or re-querying the LLMs.

## Archive and import integrity

- All three import archives passed ZIP CRC checks and all 452 file-level SHA-256 checks against their embedded manifests.
- GitHub `DRIVE_IMPORT_STATUS.md` records 452 verified members, 430 newly imported files, 22 byte-identical existing files, and 111,187,022 uncompressed bytes.
- GitHub `main` was confirmed private and contains the imported research folders and the import report.

## Dataset integrity — PASS

All **nine** externally evaluated fresh-key configurations passed:
- Exactly 1,100 source records each: ten datasets of 100 known plus 10 unknown pairs.
- Exactly 100 matching private answers per configuration.
- Valid message bit lengths, no duplicated sample identifiers, correct sample ID ranges (known 1–100; unknown 101–110).
- Private unknown plaintext exactly matches the answers file by dataset/sample ID.

The evaluated configurations are: Conv1D V1 16/32/64 bits, Conv1D V2 128/256 bits, and MLP V1 16/32/64/128 bits.

## Prediction scoring and summary integrity — PASS

- All 4,500 scored prediction/baseline rows: bit lengths, binary contents, correct-bit counts, exact-match status and accuracy independently recalculated and matched. These comprise 1,800 LLM and 2,700 elementary-baseline predictions.
- Every recorded actual plaintext matched the corresponding original withheld-answer table.
- All 45 `master_summary.csv` rows matched the underlying 4,500 prediction records.
- All 45 dataset-based t confidence intervals recalculated correctly from ten dataset-level accuracies.
- All 63 reported paired mean accuracy differences matched the dataset-wise prediction records.
- All 2,700 conventional ML predictions were independently checked against original withheld answers for correct-bit counts and exact-match status; no mismatches found. All 27 method/configuration groups contain 100 predictions.

## Controls — STRUCTURE PASSES; COMPARABILITY CAVEAT

- 540 original/identity positive-control dataset-level records.
- 5,400 shuffled-label records, exactly 20 repeats per configuration/dataset/method.
- `step3_vs_control_original_audit.csv` contains 270 comparison rows.
- **58/270** original-versus-control-original rows have nonzero differences, **all Random Forest** rows in six configurations: Conv1D V1 16, 32, 64 bits; Conv1D V2 128, 256 bits; MLP V1 16 bits. Maximum observed dataset-level difference: **9.375 percentage points**.
- Do not call the Random Forest results from the two pipelines identical or a perfect independent reproduction. Parameter/seed implementation comparison is needed before precise effect-size claims between those two analyses.
- The structural/control tests above do not establish correctness of every inferential claim or eliminate dataset dependence.

## Overlap audit — PASSES LIMITED CHECK

- 90 within-dataset overlap-audit rows present, and all private answers matched.
- No exact known–unknown ciphertext overlap was recorded.
- Three datasets recorded nonzero key overlap: Conv1D V1 16-bit dataset 4 and MLP V1 16-bit datasets 2 and 6.
- One dataset recorded plaintext overlap: MLP V1 16-bit dataset 10.
- These observations are compatible with randomly generated short values. Do not state every key/plaintext is unique.
- This is **not** a full near-duplicate, cross-dataset, memorization, or training-set leakage proof.

## MLP 256-bit reconstruction-only configurations — PASS

From full V1 and V2 training-metric tables (61 evaluations each):
- V1 best Bob: **68.5362%** at epoch 5000, corresponding Eve: **60.9612%**; final Bob **67.3149%**.
- V2 best Bob: **51.4677%** at epoch 500, corresponding Eve: **50.2562%**; final Bob **50.0210%**.
- Neither underwent externally scored ChatGPT/Claude testing. Report their external attack scores as **Not evaluated**, not as chance-level measurements.

## Still unverified / required for release

1. Complete original verbatim LLM responses, exact commercial model IDs, inference settings, dates, and any manual response-reformatting log.
2. A clean dependency-pinned, end-to-end run (training, generation, prompting, scoring, figures) under an independently reproduced environment.
3. Original model checkpoint files (excluded from the Drive ZIP), checkpoint provenance and file checksums.
4. Parameter counts and full parameter-matched comparison, multi-seed replication, and LLM-specific controls remain research limitations unless separately conducted.
5. Author approval, release license, public access plan, journal-specific declarations, and actual Zenodo DOI.
6. Random Forest run/seed differences noted above must be reconciled before claiming identical control-original reproducibility.

**Conclusion:** The stored dataset and scored-result arithmetic is internally consistent. Do not label the entire study, model training, LLM querying or cryptographic security conclusions independently reproduced.
