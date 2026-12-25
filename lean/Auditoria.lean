import RecurrenceBound

/-! Audit: axioms of each theorem of `RecurrenceBound.lean`.
The expected answer is exactly `[propext, Classical.choice, Quot.sound]`. -/

#print axioms Erdos50Rec.half_floor_ge
#print axioms Erdos50Rec.case_b
#print axioms Erdos50Rec.case_c
#print axioms Erdos50Rec.recurrence
#print axioms Erdos50Rec.rec_bound

/-! Statements, so that the reviewer sees them exactly as Lean checks them. -/
#check @Erdos50Rec.case_b
#check @Erdos50Rec.case_c
#check @Erdos50Rec.recurrence
#check @Erdos50Rec.rec_bound

/-- Rejection test: with `D = 70` the induction constant fails at `N = 12`
(`70·10 < 70·11`), so the hypothesis `80 ≤ D` is not vacuous. -/
example : ¬ ((70 : ℝ) * (12 - 2) ≥ 70 * (12 - 1)) := by norm_num
