import Lean

/-!
Adverse examples that any uniform-gap proof must defeat.
Mass is represented below by the rational 1/(n+1), without division:
it is positive at every n, but is at most 1/(k+1) at arbitrarily large n.
These are finite arithmetic demonstrations, not spectral calculations.
-/
namespace LemmaPilot.YMScaleObstructions

theorem finite_positive_denominator (n : Nat) : 0 < n+1 := by omega

theorem no_uniform_positive_reciprocal :
    ∀ k : Nat, ∃ n : Nat, k+1 < n+1 := by
  intro k
  exact ⟨k+1, by omega⟩

/-- Stronger than "each finite system has a positive gap":
there is no finite bound on these denominators. -/
theorem denominators_unbounded : ¬ ∃ M : Nat, ∀ n : Nat, n+1 ≤ M := by
  intro h
  obtain ⟨M, hM⟩ := h
  have h := hM M
  omega

/-- If time steps shrink while q is allowed to approach 1 too quickly,
positivity of the dimensionless decay parameter alone is insufficient.
At mesh 1/(n+1), a putative dimensionless mass 1/(n+1)^2 has
physical mass 1/(n+1), again with no uniform lower bound. -/
theorem squared_denominator_factor (n : Nat) :
    (n+1)*(n+1) = (n+1)^2 := by
  simp [Nat.pow_succ, Nat.mul_assoc]

#print axioms finite_positive_denominator
#print axioms no_uniform_positive_reciprocal
#print axioms denominators_unbounded
#print axioms squared_denominator_factor
end LemmaPilot.YMScaleObstructions
