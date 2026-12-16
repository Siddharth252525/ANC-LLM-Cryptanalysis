# Data and code availability status

**Research code and data uploaded to the author's GitHub repository. An archival DOI is pending.**

## Imported research evidence

The December 16, 2026 verified Google Drive import included **452 archive members**: 430 newly imported files and 22 matches to existing files, with 111,187,022 uncompressed bytes and per-file SHA-256 checks. Contents include the original 9 externally evaluated fresh-key dataset/answer collections, available neural training scripts and metrics, 1,800 scored LLM predictions, 2,700 supervised ML predictions, elementary baselines, control outputs, leakage/correlation audits, and manuscript graphs/tables.

See [DRIVE_IMPORT_STATUS.md](DRIVE_IMPORT_STATUS.md), [DRIVE_COLLECTION_AUDIT.md](DRIVE_COLLECTION_AUDIT.md), and [VERIFICATION_REPORT_2026-12-16.md](VERIFICATION_REPORT_2026-12-16.md).

## Verified now

- Nine evaluated fresh-key configurations: Conv1D V1 16/32/64, Conv1D V2 128/256, MLP V1 16/32/64/128.
- 100 known pairs and 10 withheld predictions per dataset, 10 datasets/configuration.
- Complete source and answer table structural checks, original LLM and ML scoring arithmetic, dataset-level summary consistency.
- MLP 256 V1 and V2 training outcomes retained, but neither was subjected to externally scored LLM attack tests.
- Historical Random Forest comparison mismatch **documented**: 58 of 270 rows differ between independent Step 3 and Step 4 pipelines. See [RF reconciliation report](Audit_Misc/RF_DISCREPANCY_RECONCILIATION_2026-12-16.md).

## Limitations to state transparently

1. Complete exact LLM versions, API generation settings, timestamps, and untouched prompt/response transcripts have not all been independently verified.
2. Large trained checkpoint files were excluded from the Google Drive collection, so trained models cannot yet be directly restored from this repository.
3. A fully dependency-pinned clean training/scoring re-execution has not been performed.
4. Parameter-matched comparisons, independent multi-seed neural replications, and LLM-specific positive controls were not established by the current evidence.
5. **No Zenodo or other archival DOI has been assigned.** A GitHub URL is not a DOI.

## Public-release intent

The research author has explicitly authorized release of their independently written code and research evidence. Repository visibility is an account setting; confirm it is set to **Public** before announcing public availability. Public read access does not grant a particular software reuse license unless an explicit license is provided.

This is research material for a standalone paper under revision, and not a verified production-grade cryptographic system.
