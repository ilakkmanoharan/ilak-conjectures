import Lean

/-! Division-free scalar consequences of the multiscale certificate. These
are not formalizations of Gibbs comparison, Hilbert spaces or Wilson laws. -/
namespace LemmaPilot.Multiscale

/-- Numerator of the finite geometric sum at denominator d^(n-1), n>0. -/
def geoNum (a d : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => d^n + a * geoNum a d n

theorem finite_geometric_budget (a d : Nat) (h : a ≤ d) (n : Nat) :
    (d-a)*geoNum a d n ≤ d^n := by
  induction n with
  | zero => simp [geoNum]
  | succ n ih =>
    change (d-a)*(d^n+a*geoNum a d n) ≤ d^(n+1)
    calc
      (d-a)*(d^n+a*geoNum a d n) =
          (d-a)*d^n+a*((d-a)*geoNum a d n) := by
            rw [Nat.mul_add]
            ac_rfl
      _ ≤ (d-a)*d^n+a*d^n :=
        Nat.add_le_add_left (Nat.mul_le_mul_left a ih) _
      _ = (d-a+a)*d^n := by rw [Nat.add_mul]
      _ = d^(n+1) := by rw [Nat.sub_add_cancel h, Nat.pow_succ, Nat.mul_comm]

theorem scaled_tail_budget (a d : Nat) (h : a ≤ d) (ell n : Nat) :
    (d-a)*(a^ell*geoNum a d n) ≤ a^ell*d^n := by
  calc
    (d-a)*(a^ell*geoNum a d n) = a^ell*((d-a)*geoNum a d n) := by ac_rfl
    _ ≤ a^ell*d^n := Nat.mul_le_mul_left _ (finite_geometric_budget a d h n)

theorem screen_strict (a d : Nat) (h : a+a < d) : a < d-a := by omega

/-- One scale of the max-diagonal plus additive leakage estimate. -/
theorem recursive_leakage_budget (q E old fine new eps : Nat)
    (hOld : old ≤ q+E) (hFine : fine ≤ q)
    (hStep : new ≤ max old fine + eps) :
    new ≤ q+(E+eps) := by
  by_cases h : old ≤ fine
  · rw [Nat.max_eq_right h] at hStep
    omega
  · have hh : fine ≤ old := by omega
    rw [Nat.max_eq_left hh] at hStep
    omega

#print axioms finite_geometric_budget
#print axioms scaled_tail_budget
#print axioms screen_strict
#print axioms recursive_leakage_budget

end LemmaPilot.Multiscale
