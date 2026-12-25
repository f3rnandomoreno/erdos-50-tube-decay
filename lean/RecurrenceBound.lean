import Mathlib

/-!
# Erdős #50, version 3: the deterministic core of Lemmas 5 and 6

This file checks the arithmetic of Lemma 5 (the three-case split) and the
induction of Lemma 6 of the note. The probabilistic inputs are hypotheses here
and are *not* formalized: the optional-stopping bound (∗), the bit-flip
identity, and Mertens' estimate.

Notation: `β ≥ 0` is the barrier depth, `a = β + 1/2`, `C₁ ≥ 0` is the Mertens
constant, `N` is an integer horizon, and `K = N / 2` (natural-number division).
-/

namespace Erdos50Rec

/-- `K = ⌊N/2⌋` satisfies `(N - 1)/2 ≤ K` as real numbers. -/
lemma half_floor_ge (N : ℕ) : ((N : ℝ) - 1) / 2 ≤ ((N / 2 : ℕ) : ℝ) := by
  have h : N ≤ 2 * (N / 2) + 1 := by omega
  have h' : (N : ℝ) ≤ 2 * ((N / 2 : ℕ) : ℝ) + 1 := by exact_mod_cast h
  linarith

/-- Case (b) of Lemma 5: if `N ≥ 6β + 12 C₁`, then `N - C₁ - β - K - C₁ ≥ N/3`
whenever `K ≤ N/2`. -/
theorem case_b (β C₁ N K : ℝ) (hK : K ≤ N / 2) (hN : 6 * β + 12 * C₁ ≤ N) :
    N / 3 ≤ N - C₁ - β - K - C₁ := by
  linarith

/-- Case (c) of Lemma 5: the bit-flip factor is at most `1/4`.
Here `ℓ = β + N/32` is the window length, and the factor is `(2/K)(ℓ + 2C₁)`. -/
theorem case_c (β C₁ N K : ℝ) (hβ : 0 ≤ β) (hC : 0 ≤ C₁)
    (hN : 64 * (β + 2 * C₁) + 11 ≤ N) (hK : (N - 1) / 2 ≤ K) :
    (2 / K) * (β + N / 32 + 2 * C₁) ≤ 1 / 4 := by
  have hN0 : (11 : ℝ) ≤ N := by nlinarith
  have hKpos : 0 < K := by linarith
  rw [div_mul_eq_mul_div, div_le_div_iff₀ hKpos (by norm_num)]
  nlinarith

/-- Lemma 5, assembled: from the three case bounds to the recurrence.
`Pa`, `Pb` and `Pc` are the probabilities of the three cases, and `PK = P(K)`. -/
theorem recurrence (β N PN Pa Pb Pc PK : ℝ) (hβ : 0 ≤ β) (hN : 0 < N)
    (hsplit : PN ≤ Pa + Pb + Pc)
    (ha : Pa ≤ (β + 1 / 2) / (N / 32))
    (hb : Pb ≤ (β + 1 / 2) / (N / 3))
    (hc : Pc ≤ PK * (1 / 4)) :
    PN ≤ 35 * (β + 1 / 2) / N + PK / 4 := by
  have e1 : (β + 1 / 2) / (N / 32) = 32 * (β + 1 / 2) / N := by
    field_simp
  have e2 : (β + 1 / 2) / (N / 3) = 3 * (β + 1 / 2) / N := by
    field_simp
  have e3 : 35 * (β + 1 / 2) / N = 32 * (β + 1 / 2) / N + 3 * (β + 1 / 2) / N := by
    rw [← add_div]; ring_nf
  rw [e1] at ha
  rw [e2] at hb
  rw [e3]
  linarith

/-- Lemma 6 (induction). If `P ≤ 1` everywhere and
`P N ≤ 35 a / N + P (N/2) / 4` for every `N ≥ N₁`, with `N₁ ≥ 12`,
`D ≥ 80` and `N₁ ≤ D a`, then `P N ≤ D a / N` for every `N ≥ 1`. -/
theorem rec_bound (a D : ℝ) (N₁ : ℕ) (P : ℕ → ℝ)
    (ha : 0 < a) (hN₁ : 12 ≤ N₁) (hD : 80 ≤ D) (hbase : (N₁ : ℝ) ≤ D * a)
    (hP1 : ∀ N, P N ≤ 1)
    (hrec : ∀ N, N₁ ≤ N → P N ≤ 35 * a / N + P (N / 2) / 4) :
    ∀ N, 1 ≤ N → P N ≤ D * a / N := by
  intro N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    intro hN
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    by_cases h : N < N₁
    · have hlt : (N : ℝ) < D * a := lt_of_lt_of_le (by exact_mod_cast h) hbase
      calc P N ≤ 1 := hP1 N
        _ ≤ D * a / N := by rw [le_div_iff₀ hNpos]; linarith
    · replace h : N₁ ≤ N := Nat.le_of_not_lt h
      have hK1 : 1 ≤ N / 2 := by omega
      have hKlt : N / 2 < N := by omega
      have hK := ih (N / 2) hKlt hK1
      have hr := hrec N h
      have hNr : (12 : ℝ) ≤ N := by exact_mod_cast le_trans hN₁ h
      have hKr := half_floor_ge N
      have hKpos : (0 : ℝ) < ((N / 2 : ℕ) : ℝ) := by linarith
      have hDa : 0 ≤ D * a := by positivity
      -- `P (N/2) ≤ D a / K ≤ 2 D a / (N - 1)`
      have h1 : D * a / ((N / 2 : ℕ) : ℝ) ≤ 2 * (D * a) / ((N : ℝ) - 1) := by
        rw [div_le_div_iff₀ hKpos (by linarith)]
        nlinarith
      -- `35 a / N + (2 D a / (N - 1)) / 4 ≤ D a / N`, because `D (N - 2) ≥ 70 (N - 1)`
      have h2 : 35 * a / N + (2 * (D * a) / ((N : ℝ) - 1)) / 4 ≤ D * a / N := by
        have hN1 : (0 : ℝ) < (N : ℝ) - 1 := by linarith
        have key : D * ((N : ℝ) - 2) ≥ 70 * ((N : ℝ) - 1) := by nlinarith
        rw [div_div, div_add_div _ _ (ne_of_gt hNpos) (by positivity),
          div_le_div_iff₀ (by positivity) hNpos]
        nlinarith [mul_le_mul_of_nonneg_left key (le_of_lt ha), mul_pos ha hNpos]
      linarith
