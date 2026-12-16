# Data and code availability status

The repository is **private** and the assembled archive has **not yet been fully uploaded**. This status document is not a data availability assertion or a public release.

## Prepared offline material

A local research archive was assembled with 67 files: 14 training/evaluation Python programs, one supporting CPU analysis script, tables from LLM and baseline evaluation, conventional ML attacks, shuffled-label controls, leakage/correlation audits, Bob/Eve checkpoint summaries, and selected figures.

## Missing for complete reproducibility

1. Complete original plaintext/key/ciphertext datasets and matching answer tables for nine configurations.
2. Exact prompts, untouched LLM outputs and model/version/settings provenance.
3. All training checkpoints and a verified complete reproduction environment.
4. End-to-end clean reproduction, integrity audit and author approval.

## Experimental scope and limitations

Nine fresh-key configurations (Conv1D 16, 32, 64, 128 V2, 256 V2; MLP 16, 32, 64, 128 V1) underwent external attack evaluation. Both MLP 256 V1 and V2 were **excluded** because Bob reconstruction was insufficient; therefore they have **no** external LLM accuracy. Fresh keys were generated per pair, subject to possible accidental repeated keys. Training-time Eve and external attackers are different experimental protocols.

No DOI has been minted. A GitHub URL alone is not a DOI.
