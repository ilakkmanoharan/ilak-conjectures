import Mathlib

/-!
Standalone supporting-lemma candidates for YM-40 and YM-42.
Status: authored Lean source, NOT kernel-checked in this environment.
These are abstract real inequalities, not assertions about Wilson dynamics.
-/

namespace LemmaPilot.SpectralBlockCandidates

def prefixProduct (w : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | n + 1 => prefixProduct w n * w n

theorem prefixProduct_nonneg (w : ℕ → ℝ) (hw : ∀ n, 0 ≤ w n) :
    ∀ n, 0 ≤ prefixProduct w n := by
  intro n
  induction n with
  | zero => simp [prefixProduct]
  | succ n ih =>
    exact mul_nonneg ih (hw n)

/-- Telescoping path potential. The endpoint potential stays inside the bound,
so there is no division by a possibly zero quantity. -/
theorem path_potential (w h : ℕ → ℝ) (q : ℝ)
    (hw : ∀ n, 0 ≤ w n) (hq : 0 ≤ q)
    (step : ∀ n, w n * h (n + 1) ≤ q * h n) :
    ∀ n, prefixProduct w n * h n ≤ q^n * h 0 := by
  intro n
  induction n with
  | zero => simp [prefixProduct]
  | succ n ih =>
    calc
      prefixProduct w (n+1) * h (n+1) =
          prefixProduct w n * (w n * h (n+1)) := by
            simp only [prefixProduct, mul_assoc]
      _ ≤ prefixProduct w n * (q * h n) :=
        mul_le_mul_of_nonneg_left (step n) (prefixProduct_nonneg w hw n)
      _ = q * (prefixProduct w n * h n) := by ring
      _ ≤ q * (q^n * h 0) := mul_le_mul_of_nonneg_left ih hq
      _ = q^(n+1) * h 0 := by rw [pow_succ]; ring

/-- If an additive error δ is absorbed in a fixed level b, the excess
    over that level contracts. No assumption that the original F tends to 0. -/
theorem affine_recurrence_shift (F : ℕ → ℝ) (q δ b : ℝ) (hq : 0 ≤ q)
    (hb : q*b + δ ≤ b) (step : ∀ n, F (n+1) ≤ q*F n + δ) :
    ∀ n, F n - b ≤ q^n * (F 0 - b) := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      F (n+1) - b ≤ q * (F n - b) := by
        linarith [step n]
      _ ≤ q * (q^n * (F 0 - b)) := mul_le_mul_of_nonneg_left ih hq
      _ = q^(n+1) * (F 0-b) := by rw [pow_succ]; ring

end LemmaPilot.SpectralBlockCandidates
