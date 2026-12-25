# Lean: deterministic core of Lemmas 5–6

`RecurrenceBound.lean` proves, with no `sorry`, `admit` or new axioms:

| Theorem | Content |
|---|---|
| `half_floor_ge` | `(N − 1)/2 ≤ ⌊N/2⌋` |
| `case_b` | case (b) of Lemma 5: `N ≥ 6β + 12C₁` and `K ≤ N/2` imply `N − C₁ − β − K − C₁ ≥ N/3` |
| `case_c` | case (c) of Lemma 5: `N ≥ 64(β + 2C₁) + 11` and `K ≥ (N − 1)/2` imply `(2/K)(β + N/32 + 2C₁) ≤ 1/4` |
| `recurrence` | the three case bounds give `P(N) ≤ 35(β + 1/2)/N + P(K)/4` |
| `rec_bound` | Lemma 6: the recurrence for `N ≥ N₁ ≥ 12`, `P ≤ 1`, `D ≥ 80` and `N₁ ≤ D a` give `P(N) ≤ D a/N` for all `N ≥ 1` |

**Not formalized.** These enter as hypotheses: the optional-stopping bound (∗), the bit-flip identity, Mertens' estimate (M), Lemmas 1–3, and the packing argument of Corollary 2.

## Reproduce

```sh
lake build                     # Lean 4.36.0 (lean-toolchain), Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842
lake env lean Auditoria.lean   # #print axioms for each theorem
```

Each theorem depends only on `[propext, Classical.choice, Quot.sound]`. `Auditoria.lean` also contains a rejection test: with `D = 70` the induction inequality fails at `N = 12`.

The full log is in `compilacion.txt`. The first build of Mathlib takes a while; with a cached Mathlib, `RecurrenceBound` builds in about four minutes because it imports all of Mathlib.
