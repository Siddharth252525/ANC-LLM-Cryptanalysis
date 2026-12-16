
STEP 3 — CONVENTIONAL ML COMPARISON

Protocol: Fresh-key
Dataset seed: 49
Configurations: 9
Previous predictions reused: 1800
New predictions: 900

Known pairs per dataset: 100
Held-out samples per dataset: 10

New experiments:
Ridge alpha=10, StandardScaler
Logistic Regression C=1, liblinear,
max_iter=1000, StandardScaler
Random Forest 100 trees, max_depth=8,
min_samples_leaf=2, multi-output

New estimator random_state: 49
Original estimator seed schedule not verified.
Original six configurations preserved.

Input: ciphertext only
Training labels: known plaintext only
Unknown plaintext: scoring only
No secret keys used as features
No held-out hyperparameter tuning

Scikit-learn version: 1.6.1

Confidence intervals:
Dataset-level Student t intervals, n=10.

Step 2 source:
/content/drive/MyDrive/ANC_Research/Step2_Statistical_Analysis_9_Configs_20261215_181253

MLP 256-bit excluded: pending.

Near-chance accuracy does not prove security.
High accuracy requires leakage investigation.
