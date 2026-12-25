import Lean

/-! Scalar bookkeeping for the Wilson entropy, frame-defect and sector-return
gates. These are not Lean formalizations of Haar integration or Wilson mixing. -/
namespace LemmaPilot.SectorTwist

theorem entropy_half_budget (sp temporal budget : Nat)
    (h : 2*sp+temporal ≤ budget) : sp+temporal ≤ budget := by omega

theorem sector_return_product (d p floor : Nat)
    (hd : 0 < d) (hp : floor ≤ p) :
    d*d*floor ≤ d*d*p := Nat.mul_le_mul_left _ hp

theorem exit_control_product (d p r c : Nat)
    (h : r ≤ c*(d*d*d*p)) :
    d*r ≤ (c*d)*(d*d*d*p) := by
  calc
    d*r ≤ d*(c*(d*d*d*p)) := Nat.mul_le_mul_left _ h
    _ = (c*d)*(d*d*d*p) := by ac_rfl

theorem gauge_deficit_budget (weighted full deficit : Nat)
    (h : full ≤ weighted+deficit) (hd : deficit ≤ weighted) :
    full ≤ 2*weighted := by omega

theorem temporal_subtraction_budget (sp temp cutoff : Nat)
    (hsp : 2*cutoff ≤ sp) (ht : temp ≤ cutoff) :
    cutoff+temp ≤ sp := by omega

theorem tree_defect_budget (tree loop temporal C : Nat)
    (ht : tree = 0) (h : loop+temporal ≤ C) :
    tree+loop+temporal ≤ C := by omega

theorem transport_product_budget (beta d cross bound : Nat)
    (h : d+cross ≤ bound) :
    beta*d+beta*cross ≤ beta*bound := by
  rw [← Nat.mul_add]
  exact Nat.mul_le_mul_left _ h

#print axioms entropy_half_budget
#print axioms sector_return_product
#print axioms exit_control_product
#print axioms gauge_deficit_budget
#print axioms temporal_subtraction_budget
#print axioms tree_defect_budget
#print axioms transport_product_budget

end LemmaPilot.SectorTwist
