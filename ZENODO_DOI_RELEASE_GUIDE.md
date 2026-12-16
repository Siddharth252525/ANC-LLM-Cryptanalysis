# Create a DOI for this ANC Research Repository

## Status
The repository is publicly visible and ready to **begin** Zenodo archiving. DOI issued: **https://doi.org/10.5281/zenodo.25275547**.

## Recommended release metadata

- **Software title:** ANC-LLM Cryptanalysis: Adversarial Neural Cryptography Research Code and Experimental Data
- **Release tag:** `v1.0.0`
- **Release name:** `ANC-LLM Cryptanalysis Research Archive v1.0.0`
- **Type:** Software (with accompanying experimental datasets)
- **Repository:** https://github.com/Siddharth252525/ANC-LLM-Cryptanalysis
- **Keywords:** adversarial neural cryptography; neural encryption; large language models; cryptanalysis; Conv1D; multilayer perceptron; fresh-key protocol; reproducibility
- **Creators:** Enter the actual code/data creators and verified affiliations in Zenodo. Do not assume manuscript author order or list unconfirmed contributors.
- **License:** Choose deliberately in GitHub/Zenodo. Public availability is not equivalent to granting an open-source license.

## Published archive record

Zenodo displayed GitHub release **v1.0.1** as **Published** with DOI **https://doi.org/10.5281/zenodo.25275547** on 16 December 2026. This is an archival code-and-data DOI, not a DOI for a journal article.

## Original release procedure (completed)

1. Open https://zenodo.org/ and sign in via GitHub, authorizing Zenodo's GitHub integration.
2. Open the Zenodo account profile menu > GitHub, click **Sync now**, and enable the `Siddharth252525/ANC-LLM-Cryptanalysis` repository. Confirm it shows enabled.
3. Open https://github.com/Siddharth252525/ANC-LLM-Cryptanalysis/releases/new
4. Create a new tag **v1.0.0**, target **main**.
5. Set release name to **ANC-LLM Cryptanalysis Research Archive v1.0.0**.
6. Paste the release notes below, and choose **Publish release** (not a draft).
7. In Zenodo > GitHub, locate the repository's new archived release and open its **record DOI**.
8. Verify DOI resolution, creators, title, available files, license, and visible scientific limitations before inserting `https://doi.org/<actual-doi>` in the manuscript.

## Suggested release notes

### Contents

- Available Conv1D and MLP adversarial neural cryptography V1/V2 training source code.
- Original synthetic fresh-key datasets for nine externally evaluated configurations.
- Scored ChatGPT and Claude plaintext reconstructions, conventional machine-learning attacks and elementary baselines.
- Statistical, positive/negative control, dataset overlap and correlation analyses.
- MLP 256-bit V1/V2 unsuccessful reconstruction experiment records and analysis figures.

### Important limitations

- Reported scores were verified against original answer tables but the complete experimental pipeline has not been independently rerun end-to-end.
- The exact original LLM model versions, untouched prompt/response provenance and decoding settings are incomplete.
- Large trained model checkpoints are not all included.
- Historical Random Forest Step 3 vs Step 4 control differences are disclosed in `Audit_Misc/RF_DISCREPANCY_RECONCILIATION_2026-12-16.md`.
- The archive does not establish the cryptographic security of evaluated architectures.

## DOI links in journal

After the DOI is issued, provide a **real URL** in Data Availability and Code Availability, e.g.:

> Data availability: The synthetic datasets, scored predictions and derived analyses supporting this study are available in the versioned research archive at https://doi.org/10.5281/zenodo.25275547. Availability limitations are described in the repository README.

> Code availability: The archived ANC implementations and associated evaluation scripts are available at https://doi.org/10.5281/zenodo.25275547. Model weights and exact original LLM inference provenance have the limitations noted in the archive.

Never submit placeholder DOI text as if it is real.

## Sources

- https://help.zenodo.org/docs/vcs/enable-repository/
- https://help.zenodo.org/docs/vcs/archive-software/vcs-upload/
- https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content
