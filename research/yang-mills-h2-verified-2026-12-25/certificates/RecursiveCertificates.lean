import Lean

/-!
Core Lean candidate proofs, independent of gauge-theory axioms.
These are exact finite arithmetic / induction lemmas, not Yang-Mills results.
-/
namespace LemmaPilot.YMRecursion

/-- Cross-multiplied contraction over n equal blocks. No division or
floating-point arithmetic. a/b is the candidate contraction ratio. -/
theorem block_bound (a b : Nat) (u : Nat → Nat)
    (step : ∀ n, b * u (n + 1) ≤ a * u n) :
    ∀ n, b^n * u n ≤ a^n * u 0 := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      b^(n+1) * u (n+1) = b^n * (b * u (n+1)) := by
        simp [Nat.pow_succ, Nat.mul_assoc]
      _ ≤ b^n * (a * u n) := Nat.mul_le_mul_left _ (step n)
      _ = a * (b^n * u n) := by ac_rfl
      _ ≤ a * (a^n * u 0) := Nat.mul_le_mul_left _ ih
      _ = a^(n+1) * u 0 := by rw [Nat.pow_succ]; ac_rfl

/-- Varying block multipliers: exact cross-multiplied accumulation. -/
def prodPrefix (f : Nat → Nat) : Nat → Nat
  | 0 => 1
  | n+1 => prodPrefix f n * f n

theorem variable_block_bound (a b u : Nat → Nat)
    (step : ∀ n, b n * u (n+1) ≤ a n * u n) :
    ∀ n, prodPrefix b n * u n ≤ prodPrefix a n * u 0 := by
  intro n
  induction n with
  | zero => simp [prodPrefix]
  | succ n ih =>
    calc
      prodPrefix b (n+1) * u (n+1) =
          prodPrefix b n * (b n * u (n+1)) := by
            simp [prodPrefix, Nat.mul_assoc]
      _ ≤ prodPrefix b n * (a n * u n) := Nat.mul_le_mul_left _ (step n)
      _ = a n * (prodPrefix b n * u n) := by ac_rfl
      _ ≤ a n * (prodPrefix a n * u 0) := Nat.mul_le_mul_left _ ih
      _ = prodPrefix a (n+1) * u 0 := by simp [prodPrefix]; ac_rfl

/-- Natural-valued strict descent is incompatible with infinite survival.
This illustrates what must be constructed, not assumed, for bad blocks. -/
theorem no_infinite_rank_descent (rank : Nat → Nat)
    (step : ∀ n, rank (n+1) < rank n) : False := by
  have h : ∀ n, rank n + n ≤ rank 0 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have hs := step n
      omega
  have hx := h (rank 0 + 1)
  omega

/-- A nested finite family need not lose its least surviving representative.
The distinguished seed survives every depth. -/
def survivor (n x : Nat) : Prop := x = 1 ∨ n ≤ x

theorem nested_survivors (n x : Nat) :
    survivor (n+1) x → survivor n x := by
  intro h
  cases h with
  | inl h => exact Or.inl h
  | inr h => exact Or.inr (by omega)

theorem fixed_survivor (n : Nat) : survivor n 1 := Or.inl rfl

#print axioms block_bound
#print axioms variable_block_bound
#print axioms no_infinite_rank_descent
#print axioms nested_survivors
#print axioms fixed_survivor
end LemmaPilot.YMRecursion
