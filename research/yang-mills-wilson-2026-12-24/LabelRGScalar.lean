import Lean

/-! Division-free scalar certificate arithmetic for integrated chart tails
and conditional collar removal. No Wilson or measure-theory formalization. -/
namespace LemmaPilot.LabelRG

theorem extend_collar (a d n m w budget : Nat)
    (ha : a ≤ d) (hBudget : w*a^n ≤ budget*d^n) :
    w*a^(n+m) ≤ budget*d^(n+m) := by
  induction m with
  | zero => simpa using hBudget
  | succ m ih =>
    simp only [Nat.add_succ, Nat.pow_succ]
    calc
      w*(a^(n+m)*a) = (w*a^(n+m))*a := by ac_rfl
      _ ≤ (budget*d^(n+m))*a := Nat.mul_le_mul_right a ih
      _ ≤ (budget*d^(n+m))*d := Nat.mul_le_mul_left _ ha
      _ = budget*(d^(n+m)*d) := by ac_rfl

theorem collar_defect_identity (D s c : Nat)
    (hs : s ≤ D) (hc : c ≤ D) :
    D*D - (D*s+(D-s)*c) = (D-s)*(D-c) := by
  have hcs : c+(D-c)=D := by omega
  have hss : s+(D-s)=D := by omega
  have hsum : D*s+(D-s)*c+(D-s)*(D-c)=D*D := by
    calc
      D*s+(D-s)*c+(D-s)*(D-c) = D*s+(D-s)*(c+(D-c)) := by
        rw [Nat.mul_add]
        ac_rfl
      _ = D*s+(D-s)*D := by rw [hcs]
      _ = (s+(D-s))*D := by rw [Nat.add_mul, Nat.mul_comm D s]
      _ = D*D := by rw [hss]
  omega

theorem collar_strict_contraction (D s c : Nat)
    (hs : s < D) (hc : c < D) :
    D*s+(D-s)*c < D*D := by
  have hpos : 0 < (D-s)*(D-c) :=
    Nat.mul_pos (by omega) (by omega)
  have h := collar_defect_identity D s c (Nat.le_of_lt hs) (Nat.le_of_lt hc)
  omega

theorem collar_defect_monotone (D s c s0 c0 : Nat)
    (hs : s ≤ s0) (hc : c ≤ c0) :
    (D-s0)*(D-c0) ≤ (D-s)*(D-c) :=
  Nat.mul_le_mul (by omega) (by omega)

#print axioms extend_collar
#print axioms collar_defect_identity
#print axioms collar_strict_contraction
#print axioms collar_defect_monotone

end LemmaPilot.LabelRG
