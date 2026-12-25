# Code for "Erdős #50: tube bound log log(1/t)/log(1/t)"

```sh
python3 -I verify_v3.py              # all checks; ends with "TODO OK", exit code 0
python3 -I verify_v3.py --sabotaje    # control: must end with "HAY FALLOS", exit code 1
```

Requirements: Python ≥ 3.10 and NumPy (tested with Python 3.13.11 and NumPy 2.3.0). Runtime is a few seconds. The Monte Carlo seed is fixed (20261223).

| Check | Supports | Kind |
|---|---|---|
| C1 | Lemma 2 (tail) | exact sum over primes ≤ 10^7, plus a bound for the rest |
| C2 | Lemma 4, (∗) | exact rational enumeration, 2^15 configurations |
| C3 | Lemma 5(c), bit flip | exact, 208 cases (104 non-trivial) |
| C4 | (M) and the window sum | real primes ≤ e^16 |
| C5 | Lemmas 5–6 | the constants of the text (C₁ = 2, N₁, D₀ = 90 + 256C₁) and the exact worst case of the recurrence up to N = 10^6 |
| C6 | Remark 4.7.2 | Monte Carlo, evidence only |

The sabotage control replaces the factor 1/(q−1) by 1/q in C3. Both runs are saved in `salidas/`.

The proofs are in §4 of the note. These checks test the probabilistic steps on finite models and on real primes; they do not replace the proofs.
