# ANC–LLM Cryptanalysis: Research Reproducibility Materials

> **Status: private, incomplete research archive — NOT a validated public or DOI release.**

This repository is intended to document an experimental evaluation of Adversarial Neural Cryptography (ANC), including Conv1D and multilayer-perceptron (MLP) variants, and external plaintext-recovery attacks using ChatGPT, Claude and conventional machine-learning methods.

## Experimental scope

- Nine configurations externally evaluated: Conv1D 16/32/64/128/256-bit and MLP 16/32/64/128-bit.
- Ten independently generated experimental datasets per evaluated configuration, with 100 known plaintext–ciphertext pairs and 10 withheld plaintexts each.
- The evaluated attack protocol uses **fresh keys per pair**; it should not be presented as a fixed-key chosen-plaintext attack. Natural short-key collisions may occur.
- 1,800 scored LLM predictions and 2,700 conventional ML predictions, in the archived result package.
- MLP 256-bit V1 and V2 were trained, but their Bob reconstruction performance was insufficient for inclusion in external attack evaluation; no LLM predictions were conducted for either.
- Synthetic research data; no claim of cryptographic security follows from near-chance attacker performance.

## Current repository status

**This repository is not yet a complete reproducibility deposit.** The prepared research archive contains 67 available source/results/figure files, but the original complete synthetic datasets, raw prompts and responses, full checkpoint collection, and verified model-version and decoding metadata still need reconciliation with the researcher's Google Drive.

The aggregate and per-sample scored tables in the prepared archive can be audited, but do not substitute for the complete original plaintext, key and ciphertext source files.

See `RELEASE_CHECKLIST.md` for the outstanding verification requirements.

## Publication and research integrity

- This is a **standalone research study**, not a description of post-conference work. The manuscript and confidential reviewer correspondence are **not** part of this repository.
- Do not upload credentials, private API keys or confidential reviewer correspondence.
- No repository DOI, Zenodo release, author-approved license, or final reproducibility claim exists yet.
- Repository contents should remain private until all authors approve publication and integrity checks are complete.

## Intended full folder structure

```text
Training/V1/                  Original Conv1D and MLP experiments
Training/V2/                  Modified variants
Dataset_Generation/           Generation and split scripts
Datasets/                     Synthetic known/unknown pairs and withheld answers
LLM_Prompts/                  Exact prompts and response provenance
LLM_Predictions/              Verbatim responses and scored outputs
Scoring/                      Scoring and consistency checks
Conventional_ML/              Independent supervised attackers
Statistical_Analysis/         Confidence intervals and paired comparisons
Control_Experiments/          Positive and negative controls
Data_Leakage_Audit/           Overlap and correlation checks
Results/                      Derived CSV tables
Figures/                      Reproducible figures
```

**Please do not cite this repository as a complete public code/data deposit until it has been verified, archived, and assigned an actual DOI.**
