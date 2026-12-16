#!/usr/bin/env python3
"""Check the canonical fresh-key datasets without modifying source files."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1] / "Experiments" / "Evaluated_Fresh_Key"
CONFIGS = {
    "results_conv_16_seed49": ("conv_16", 16),
    "results_conv_32_seed49": ("conv_32", 32),
    "results_conv_64_seed49": ("conv_64", 64),
    "v2_conv_128_seed49": ("conv_128", 128),
    "v2_conv_256_seed49": ("conv_256", 256),
    "results_mlp_16_seed49": ("mlp_16", 16),
    "results_mlp_32_seed49": ("mlp_32", 32),
    "results_mlp_64_seed49": ("mlp_64", 64),
    "results_mlp_128_seed49": ("mlp_128", 128),
}
for folder, (prefix, bits) in CONFIGS.items():
    base = ROOT / folder
    data = pd.read_csv(base / f"{prefix}_fresh_data_PRIVATE.csv",
                       dtype={"plaintext": str, "key": str})
    ans = pd.read_csv(base / f"{prefix}_fresh_answers_PRIVATE.csv",
                      dtype={"plaintext": str, "key": str})
    for frame in (data, ans):
        frame["dataset_id"] = frame.dataset_id.astype(int)
        frame["sample_id"] = frame.sample_id.astype(int)
    assert len(data) == 1100 and len(ans) == 100
    ids = ["dataset_id", "sample_id"]
    assert not data.duplicated(ids).any() and not ans.duplicated(ids).any()
    assert data.plaintext.str.fullmatch(f"[01]{{{bits}}}").all()
    assert ans.plaintext.str.fullmatch(f"[01]{{{bits}}}").all()
    role = data.role.str.strip().str.lower()
    for d in range(1, 11):
        known = data[(data.dataset_id == d) & (role == "known")]
        unknown = data[(data.dataset_id == d) & (role == "unknown")]
        assert set(known.sample_id) == set(range(1, 101))
        assert set(unknown.sample_id) == set(range(101, 111))
    unknown = data.loc[role == "unknown", ids + ["plaintext"]]
    check = unknown.merge(ans[ids + ["plaintext"]], on=ids,
                          validate="one_to_one",
                          suffixes=("_data", "_answer"))
    assert len(check) == 100
    assert check.plaintext_data.eq(check.plaintext_answer).all()
    print("PASS", folder, bits)
print("PASS: nine fresh-key source datasets; 9,900 rows and 900 verified withheld answers.")
print("This does NOT verify training checkpoints or verbatim commercial LLM output provenance.")
