# ANC V2 experimental variants

These three programs are **modified experimental variants**, not direct replacements for the baseline scripts. Original V1 checkpoints are incompatible with V2, by design.

Changes:
- Conv1D 128/256: hidden LeakyReLU instead of hidden sigmoid.
- MLP 256: hidden LeakyReLU and 4x rather than 3x width multiplier.
- All: reconstruction-first stage (2500 epochs), gradual adversarial loss ramp (5000 epochs), cosine learning-rate decay to 20% of initial rate, gradient clipping at norm 1.0. Eve still trains during reconstruction-first stage.
- The adversarial loss weight ramps to 1.0 (baseline weight was 1.5); this is a deliberate hyperparameter change.

The checkpoint stores `best_bob_accuracy` on a repeated fixed validation sample. This is **not** an independent test result. Use `evaluate_v2.py` after training to obtain independent test results. Bob bit accuracy, Bob full-message accuracy, Eve accuracy and wrong-key Bob accuracy should all be reported. A low Eve accuracy does not prove cryptographic security; further attacks are needed.

## Colab example

Upload all four `.py` files to `/content/anc_project/` and mount Drive. Then run:

```python
!python /content/anc_project/conv_anc_128bit_v2.py --mode train --seed 49 --epochs 30000 --output /content/drive/MyDrive/ANC_Research/v2_conv_128_seed49
!python /content/anc_project/conv_anc_256bit_v2.py --mode train --seed 49 --epochs 35000 --output /content/drive/MyDrive/ANC_Research/v2_conv_256_seed49
!python /content/anc_project/mlp_anc_256bit_v2.py --mode train --seed 49 --epochs 30000 --output /content/drive/MyDrive/ANC_Research/v2_mlp_256_seed49
```

Independent evaluation example:

```python
!python /content/anc_project/evaluate_v2.py --script /content/anc_project/conv_anc_128bit_v2.py --checkpoint /content/drive/MyDrive/ANC_Research/v2_conv_128_seed49/best_bob.pt --samples 4096 --output /content/drive/MyDrive/ANC_Research/v2_conv_128_seed49/independent_test.csv
```

Note: V2 can produce worse results than V1; do not assume any improvement until tests are completed. For statistical reliability, multiple seeds remain recommended even if a single run is successful.
