# Adversarial Neural Cryptography: LLM and ML Cryptanalysis — Research Materials (Draft)

**Status: incomplete research reproducibility package; not a final public data release.**

This repository package contains source-code variants and *available archived aggregate and per-sample results* from nine externally evaluated Conv1D/MLP settings under the fresh-key protocol. It is not a security proof. Two 256-bit MLP configurations were trained but excluded from external attacker evaluation because authorized reconstruction did not meet the research objective.

## Directories
- `Training/V1`, `Training/V2`: archived Conv1D and MLP training scripts, including alternative versions and failed configurations. **Scripts are archived implementations, not independently verified reruns.**
- `Results/LLM_and_Baselines`: scored LLM output table, baseline predictions, statistics, and comparison outputs.
- `Results/Conventional_ML`: attacker predictions, summaries, comparisons.
- `Results/Controls`: positive controls, shuffled-label negative controls, paired tests.
- `Results/Leakage_Audit`: exact overlap and coordinate-correlation diagnostics; not evidence of absence of all leakage.
- `Results/Bob_Eve`: training validation metrics across available variants.
- `Figures`: selected research figures.
- `Analysis_Scripts`: available supporting scripts (not guaranteed to regenerate every included result).

## Experimental scope
- External evaluation: 9 configurations, 10 datasets each, 100 known / 10 held-out samples per dataset, 16/32/64/128/256 bits as applicable.
- Fresh-key setting: key drawn for each pair (possible natural collisions in short keys); **not equivalent to a fixed-key chosen-plaintext attack.**
- LLM predictions: 1,800; conventional ML predictions: 2,700.
- No original raw prompts or raw LLM response transcripts are included in this draft. Exact model versions and generation settings have not been independently audited.

## Important missing files
- Original `*_fresh_data_PRIVATE.csv` source datasets and matching `*_answers_PRIVATE.csv` for all nine evaluated configurations; per-sample tables here include the actual labels needed to *audit* prediction scoring, but they do not fully replace source datasets/keys/ciphertexts.
- Full original prompt and response transcripts and verified LLM model/version/settings metadata.
- Full training checkpoints, individual raw Colab run logs, complete independent reproduction scripts, and multi-seed validation.
- MLP 256 V2 training metrics file is absent from this archive; reported values are supplied separately in the research record.

## Data ethics and release
These are synthetic experiments. Nevertheless, check raw files for credentials, personal data, collaborator permissions and unpublished findings before any public release. The `PRIVATE` suffix on original answer files refers to *being hidden from attackers during testing*; later publication requires explicit review. This draft does not include confidential reviewer correspondence or an unpublished manuscript.

## Citation and archival
No Zenodo DOI has been minted. A DOI must not be claimed before a release is deposited and archived. Author consent, version pinning and appropriate licensing remain pending.
