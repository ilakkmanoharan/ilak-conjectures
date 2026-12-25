import Std

namespace RecordGrowthInterfaces

/-- Total Hamming-distance budget of a finite collection of windows. -/
def totalDistance : List Nat → Nat
  | [] => 0
  | d :: ds => d + totalDistance ds

/-- Count windows whose distance reaches the integral threshold q. -/
def largeCount (q : Nat) : List Nat → Nat
  | [] => 0
  | d :: ds => (if q ≤ d then 1 else 0) + largeCount q ds

/-- The elementary counting inequality used before the Hamming-ball estimate. -/
theorem large_count_budget (q : Nat) (ds : List Nat) :
    q * largeCount q ds ≤ totalDistance ds := by
  induction ds with
  | nil => simp [largeCount, totalDistance]
  | cons d ds ih =>
    by_cases h : q ≤ d
    · simp only [largeCount, totalDistance, if_pos h, Nat.mul_add, Nat.mul_one]
      omega
    · simp only [largeCount, totalDistance, if_neg h, Nat.zero_add]
      omega

/-- An abstract natural-valued cofinal upper bound cannot coexist with an
eventually arbitrarily large additive lower gap. This is only an order
interface, not a formalization of the real logarithmic Collatz estimate. -/
theorem cofinal_gap_exclusion (base record gap : Nat → Nat) (C : Nat)
    (hlower : ∃ B, ∀ n, B ≤ n → base n + gap n ≤ record n)
    (hgap : ∃ B, ∀ n, B ≤ n → C < gap n)
    (hupper : ∀ B, ∃ n, B ≤ n ∧ record n ≤ base n + C) :
    False := by
  obtain ⟨B₁, h₁⟩ := hlower
  obtain ⟨B₂, h₂⟩ := hgap
  obtain ⟨n, hn, hrecord⟩ := hupper (B₁+B₂)
  have ha := h₁ n (by omega)
  have hb := h₂ n (by omega)
  omega

/-- Distinct states below a coding modulus cannot give equal residues. -/
theorem residue_factor_collision (D x y : Nat)
    (hx : x < D) (hy : y < D) (he : x % D = y % D) : x = y := by
  simpa [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy] using he

#print axioms large_count_budget
#print axioms cofinal_gap_exclusion
#print axioms residue_factor_collision

end RecordGrowthInterfaces
