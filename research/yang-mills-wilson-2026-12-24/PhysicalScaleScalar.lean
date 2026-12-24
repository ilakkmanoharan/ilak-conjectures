import Lean

/-! Division-free scalar consequences only; no Hilbert-space or gauge-theory
formalization. -/
namespace LemmaPilot.PhysicalScale

theorem screen_remaining (d s e base hist bad good : Nat)
    (hs : s ≤ d) (he : e ≤ d-s)
    (hHist : (d-s)*base ≤ d*hist)
    (hBad : d*bad ≤ e*base)
    (hSplit : good+bad = hist) :
    (d-s-e)*base ≤ d*good := by
  have h₁ : (d-s-e)*base + e*base = (d-s)*base := by
    rw [← Nat.add_mul, Nat.sub_add_cancel he]
  have h₂ : d*good+d*bad = d*hist := by
    rw [← Nat.mul_add, hSplit]
  omega

theorem recursive_two_level (p q v a b a1 a2 b1 b2 : Nat)
    (h₀ : p*v ≤ q*(a+b))
    (h₁ : p*a ≤ q*(a1+a2))
    (h₂ : p*b ≤ q*(b1+b2)) :
    p*p*v ≤ q*q*(a1+a2+b1+b2) := by
  have hsum : p*(a+b) ≤ q*(a1+a2+b1+b2) := by
    rw [Nat.mul_add p a b]
    rw [show a1+a2+b1+b2 = (a1+a2)+(b1+b2) by ac_rfl, Nat.mul_add q (a1+a2) (b1+b2)]
    exact Nat.add_le_add h₁ h₂
  calc
    p*p*v = p*(p*v) := by ac_rfl
    _ ≤ p*(q*(a+b)) := Nat.mul_le_mul_left _ h₀
    _ = q*(p*(a+b)) := by ac_rfl
    _ ≤ q*(q*(a1+a2+b1+b2)) := Nat.mul_le_mul_left _ hsum
    _ = q*q*(a1+a2+b1+b2) := by ac_rfl

#print axioms screen_remaining
#print axioms recursive_two_level

end LemmaPilot.PhysicalScale
