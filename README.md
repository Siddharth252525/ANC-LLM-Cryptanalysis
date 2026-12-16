# ANC–LLM Cryptanalysis — Experimental Research Archive

> **Research code and experimental data archive | manuscript under revision | DOI assigned**

This repository contains available implementations and analysis outputs for evaluating adversarial neural cryptography (ANC) against prompt-based LLM and conventional machine-learning plaintext reconstruction attacks.

## Organization

| Directory | Materials |
| --- | --- |
| `Training/V1/` | Original Conv1D (16, 32, 64, 128, 256 bits) and MLP (16, 32, 64, 128, 256 bits) Python implementations |
| `Training/V2/` | Modified Conv1D 128/256-bit and MLP 256-bit scripts; supporting V2 evaluator |
| `Analysis/` | Available additional CPU experimental analysis script |
| `Results/Training/` | Bob/Eve checkpoint summaries and learning-curve records |
| `Results/LLM_and_Baselines/` | Scored ChatGPT/Claude predictions, simple baselines, statistical summaries and agreements |
| `Results/Conventional_ML/` | Scored supervised attacks, per-dataset results and comparisons |
| `Results/Controls/` | Positive/negative controls, shuffle repetitions, paired statistical results |
| `Results/Leakage_Audit/` | Dataset overlap, key collision, correlation and coordinate experiments |
| `Results/Tables/` | LaTeX fragments of experiment tables |
| `Figures/` | Selected architecture, protocol, training and attacker-comparison figures |

## Experiment scope

The nine externally attacked configurations are Conv1D 16, 32 and 64 bits (V1), Conv1D 128 and 256 bits (V2), and MLP 16, 32, 64 and 128 bits (V1).

The test design comprised **10 datasets per configuration**, each with **100 known plaintext/ciphertext pairs** and **10 withheld plaintexts** whose ciphertexts were supplied for prediction. The final evaluation uses a **fresh-key-per-pair** protocol, not a same-key chosen-plaintext test. Naturally repeated short keys may occur by chance.

The archive reports **1,800 LLM predictions** (ChatGPT and Claude) and **2,700 conventional ML predictions** (Logistic Regression, Ridge and Random Forest) across these nine configurations.

The 256-bit MLP V1 and V2 models were trained and compared but **excluded from external cryptanalysis** because Bob's reconstruction performance was insufficient. Do not infer any unmeasured 256-bit MLP LLM accuracy.

Training-time Eve, Bob and external attackers have different access/protocols; validation accuracies are not interchangeable with external test accuracies.

## How to use the materials

1. Inspect `Results/` for published numerical evidence and `Figures/` for representative graphics.
2. Inspect `Training/V1/` and `Training/V2/` for the archived network/dataset generation implementations. These are research scripts, not a verified turnkey reproducibility pipeline.
3. The original CSV filenames are preserved as basenames. `FILE_MANIFEST.csv` describes the original upload package; files were moved into subject folders in this revision.
4. See `DATA_AND_CODE_STATUS.md` and `RELEASE_CHECKLIST.md` before attempting exact reproduction or public release.

## Limitations and missing provenance

This repository **does not yet contain** all nine complete original private source datasets, answer CSVs, full verbatim LLM prompts and responses, precise LLM model versions/settings, or complete model checkpoints. Some scored result files contain answer data; keep private until authors approve publication.

The full reproducibility claim, model-version provenance, checkpoint audit and end-to-end run have **not been verified**. No security guarantee follows from near-chance attack accuracy.

## Publication status

This is a standalone research study. No conference publication title or confidential reviewer correspondence is part of this repository. The project author has authorized public release of the code and data. GitHub visibility is set in repository settings. Do not describe a GitHub URL as a DOI; the Zenodo archive DOI is https://doi.org/10.5281/zenodo.25275547. This archive reports the results actually conducted and preserves explicit provenance and repeatability limitations.

## Licensing

No software or dataset reuse license has been selected yet. Public access does not automatically grant permission for reuse or redistribution. A license should be added after the author decides the intended rights.


## Archived research release

- **Zenodo archive DOI:** https://doi.org/10.5281/zenodo.25275547
- **GitHub release:** [v1.0.1](https://github.com/Siddharth252525/ANC-LLM-Cryptanalysis/releases/tag/v1.0.1)
- Zenodo displayed the release as **Published** on 16 December 2026. This DOI identifies the code/data archive, **not the journal article**.

## Verification and release notes

- [Repository integrity audit](VERIFICATION_REPORT_2026-12-16.md)
- [Reconciliation of Random Forest experimental runs](Audit_Misc/RF_DISCREPANCY_RECONCILIATION_2026-12-16.md)
- [Dataset verification script](scripts/verify_anc_archive.py)
- [December 2026 import status](DRIVE_IMPORT_STATUS.md)
- [Submission-readiness checklist](TODAY_SUBMISSION_READINESS_2026-12-16.md)

**Key publication boundary:** The source datasets and scored predictions are available, but model checkpoints and complete original LLM model/version/generation metadata are not all archived. The software archive has not been independently rerun end-to-end. The underlying results should not be interpreted as proof of cryptographic security.
