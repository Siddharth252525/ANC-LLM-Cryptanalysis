# ANC–LLM Cryptanalysis — Experimental Research Archive

> **Private research repository | preliminary reproducibility package | no DOI yet**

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

This is a standalone research study. No conference publication title or confidential reviewer correspondence is part of this repository. The repository is currently private. Do not describe this GitHub URL as a DOI. For a DOI-linked code archive, obtain author approval, verify the data/code, make an approved release, and deposit it in a DOI-assigning repository such as Zenodo.

## License

Not yet selected. Do not assume permission to relicense or redistribute externally without author agreement.
