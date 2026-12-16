# Random Forest discrepancy: targeted independent reproduction (16 December 2026)

## Finding

The **conventional-ML original ANC scores are reproducible** for the **40 checked datasets** in the four 16–64-bit/16-bit configurations, using the author-supplied original ciphertext/plaintext files and a multioutput `RandomForestClassifier(n_estimators=100, max_depth=8, min_samples_leaf=2, random_state=49, n_jobs=1)`.

- Configurations checked: Conv1D V1 16, 32, 64-bit; MLP V1 16-bit.
- `random_state=49`: **40/40 exact matches** to the archived Step 3 Random Forest accuracies.
- `random_state=0`: **3/40 matches** to the archived Step 4 original-condition Random Forest accuracies. Thus **do not claim** Step 4 used a universal seed 0; this explanation is disproved by the broader test.
- Among all 270 Step 3 versus Step 4 original-condition comparisons, **58 rows differ**, all Random Forest in the six earlier configurations. Logistic Regression and Ridge comparisons agree.
- Exact original Step 4 Random Forest seed schedule / original implementation **cannot be conclusively established** from the uploaded research archive because the original Step 4 control-run Python code is not present.
- These are separately executed Random Forest pipelines; do not present them as matching repeated runs.

## Independent audit methodology

The audit read the canonical `*_fresh_data_PRIVATE.csv` files using `dtype={'plaintext':str,'key':str}` to preserve leading zeros. It selected datasets 1–10, known sample IDs 1–100, and unknown sample IDs 101–110, parsed each ciphertext string as a numeric vector, learned one multioutput random-forest classifier from the 100 known labels, and evaluated against the 10 held-out private plaintexts. No answer labels were supplied to the estimator during fit.

The exact-match pattern supports the conclusion that Step 3's original Random Forest is reproducible with the recorded settings for the 40 audited datasets. It does **not** independently reproduce training-time Eve or ChatGPT/Claude queries, nor has it established Step 4's original RF random-state implementation.

## Journal reporting decision

1. Use **Step 3 results** for primary external Random Forest attacker comparison.
2. Use **Step 4 results** only as the original-versus-shuffled-label control analysis from its own pipeline; explicitly state it is a distinct run and do not claim identical Original ANC RF scores between pipelines.
3. Keep source audit rows unmodified. Do not overwrite one experiment's results with another experiment's values.
4. Disclose that the exact RF seed schedule of the archived control experiment has not been recovered. Repeat/standardize the Step 4 RF experiments only if strictly required for publication.
5. The other eight/non-RF comparisons and the overall 9-configuration results remain as archived; the focused independent replay covered 40 cases, not all 90 RF datasets.

## Additional reproducibility limitations

Full model checkpoints excluded from Drive ZIP, exact commercial LLM model/version/settings provenance incomplete, some original prompt–response transcripts unverified, and clean end-to-end reproduction not yet carried out.

**Status:** Step 3 RF original score reproducibility for 40 datasets established; Step 4 RF seed specification remains unresolved. No new training or LLM predictions needed to document these findings.
