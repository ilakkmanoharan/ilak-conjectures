import Lean

/-! Division-free arithmetic consequences of relative posterior and
coarse/fine defect estimates. Not a physical Wilson formalization. -/
namespace LemmaPilot.CollarRemoval

theorem relative_posterior_slack (D eps : Nat) (h : eps < D) :
    0 < D-eps := by omega

theorem posterior_variance_factor (D eps Lp Lq : Nat)
    (he : eps < D) (hp : 0 < Lp) (hq : 0 < Lq) :
    0 < (D-eps)*(Lp*Lq) := by
  exact Nat.mul_pos (relative_posterior_slack D eps he) (Nat.mul_pos hp hq)

theorem orthogonal_defect_budget (fine coarse Kf Kc E : Nat)
    (hf : fine ≤ Kf*E) (hc : coarse ≤ Kc*E) :
    fine+coarse ≤ (Kf+Kc)*E := by
  calc
    fine+coarse ≤ Kf*E+Kc*E := Nat.add_le_add hf hc
    _ = (Kf+Kc)*E := by rw [Nat.add_mul]

theorem defect_strict (m D r : Nat) (h : 0 < m) (hr : r+m ≤ D) :
    r < D := by omega

theorem collar_obstruction_budget (loss prediction numerator denominator : Nat)
    (h : loss+prediction=denominator) (hsmall : loss ≤ numerator) :
    denominator-numerator ≤ prediction := by omega

#print axioms relative_posterior_slack
#print axioms posterior_variance_factor
#print axioms orthogonal_defect_budget
#print axioms defect_strict
#print axioms collar_obstruction_budget

end LemmaPilot.CollarRemoval
