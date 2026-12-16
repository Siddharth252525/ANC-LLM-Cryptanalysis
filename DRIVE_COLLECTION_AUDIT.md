# Data collection and validation audit — 2026-12-16

Source: author-provided Google Drive collection ZIP `ANC_COMPLETE_RESEARCH_20261216_063443.zip`.

## Collected archive

- 452 research files (315 CSV, 57 TXT, 27 PDF, 27 PNG, 16 JSON, 8 TEX, 4 Python and 1 Markdown).
- Source folders represented: `ANC_Research` and `ANC_Improved_V2`.
- Original ZIP integrity: PASS.
- Source collection explicitly excluded model checkpoints and original ZIP archives.
- Ready-to-import private research archive: 3 ZIP parts with 452 SHA-256 manifests.
- Canonical nine external-attack datasets validated: **9/9 PASS**.
- Every evaluated fresh-key configuration has 1,100 source rows (1,000 known + 100 unknown), 100 matching private answer rows, valid bit lengths, and the expected dataset/sample IDs 1–10 and 101–110.
- Conventional ML per-prediction table contains 2,700 rows.
- Step 2 master summary contains 45 method/configuration rows.
- MLP 256-bit V1 and V2 are reconstruction-only records, not external attack datasets.

## Important boundaries

- The source contains additional exploratory fixed-key files; they are archived separately and do **not** form part of the reported fresh-key LLM evaluations.
- Earlier/intermediate analysis versions are preserved under `Archive/`.
- Dataset integrity does **not** establish that every paper claim was independently reproduced, that training data cannot overlap, or that the original model weights and complete LLM response provenance have been supplied.
- The release is incomplete until checkpoints, validated prompt provenance, code environment, author approval and DOI archiving are handled.
- Do not publish private answer data publicly without all author approvals.

## Import instructions

Upload `ANC_DATA_PART_01.zip`, `ANC_DATA_PART_02.zip` and `ANC_DATA_PART_03.zip` to `incoming/`, then manually trigger the `Import ANC Research Archive` workflow under GitHub Actions. It validates each content hash and refuses differing existing-file overwrites.
