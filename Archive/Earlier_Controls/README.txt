
STEP 4 — POSITIVE AND NEGATIVE CONTROLS

Configurations: 9
Dataset seed: 49
Shuffles per dataset/method: 20

Previous six configurations preserved.
New configurations: MLP 32, 64, 128.

New original condition:
Reused Step 3 dataset-level scores.

Positive control:
Identity mapping, X = plaintext.
Deliberately recoverable toy mapping.

Negative control:
Permute complete known plaintext rows
within each dataset.
Test ciphertext and labels unchanged.

New estimators use random_state=49.
New permutation seeds use SHA256.
Original exact seed derivation not verified.

Ridge: alpha=10, StandardScaler.
Logistic: C=1, liblinear,
max_iter=1000, StandardScaler.
Random Forest: 100 trees, max_depth=8,
min_samples_leaf=2, multi-output.

Scikit-learn: 1.6.1

Inference:
Average 20 shuffled repetitions per dataset.
Paired two-sided t-tests across 10 datasets.
Holm correction across 27 comparisons.
Confidence intervals are unadjusted 95% t intervals.

Previous RF original results may differ from
Step 3 because the historical estimator seed
schedule has not been independently verified.

Step 3 source:
/content/drive/MyDrive/ANC_Research/Step3_Conventional_ML_9_Configs_20261215_182026

Controls assess conventional ML pipeline only.
They do not directly validate LLM behavior.
They do not prove absence of data leakage
or cryptographic security.

MLP 256 excluded: pending.
