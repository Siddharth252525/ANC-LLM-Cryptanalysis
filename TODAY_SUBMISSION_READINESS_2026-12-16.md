# What is verified and what is still required for submission (16 December 2026)

## Finished evidence audit

- [x] Import archive hash verification (452/452 source members)
- [x] Nine canonical fresh-key datasets (ten datasets each, 100 known and ten unknown samples each)
- [x] 900 withheld plaintext answers reconciled with source data
- [x] 4,500 LLM/simple baseline scoring records and 2,700 conventional-ML scoring records checked
- [x] Dataset-level summary values, reported confidence intervals and paired mean differences checked
- [x] MLP 256-bit V1/V2 training failures documented, no unmeasured LLM results claimed
- [x] Random Forest original Step 3 **40/40 replay checked** at random_state 49 (Conv V1 16/32/64; MLP V1 16)
- [x] Random Forest historical Step 3-versus-Step 4 discrepancy acknowledged, not hidden

## Deliberately not marked complete

- [ ] Independent replay of remaining 50 Step 3 Random Forest dataset scores
- [ ] Original Step 4 Random Forest seed schedule/script reconciliation (the control run remains a separate RF experiment)
- [ ] Untouched exact LLM transcripts and model/version/generation-setting provenance
- [ ] Full training checkpoints and their SHA-256 hashes
- [ ] Independent end-to-end evaluation in a dependency-pinned clean environment
- [ ] Author-by-author contributions, funding and competing-interest confirmations
- [ ] Author approval to release full withheld plaintext answers and synthetic keys publicly
- [ ] Final verified literature references and reviewer response
- [ ] Approved GitHub release archived to Zenodo and real DOI inserted into manuscript

## Interpretation for the paper

The current archive supports internally consistent recorded results, not a formal cryptographic security claim. The primary external Random Forest results (Step 3) are distinct from historical Random Forest original/shuffled comparisons (Step 4). The expanded journal manuscript discloses this distinction and explains the fresh-key threat model and MLP 256 reconstruction exclusion.

## Shortest path to final submission

1. Authors verify manuscript and declarations; record the actual LLM versions and settings **if recoverable**, otherwise state the provenance limitation.
2. Collect model checkpoints if data/code reproducibility deposit requires them; otherwise explain availability limits accurately.
3. Approve the code/data public release and license.
4. Archive a versioned GitHub release through a DOI service such as Zenodo, then replace manuscript DOI placeholders with the real URL.
5. Do not claim complete peer-reviewed replication or novelty beyond the supported experiment.

This checklist separates what is truly verified from manuscript/post-publication administrative tasks. No new ChatGPT/Claude predictions or neural training is required just to document the current results.
