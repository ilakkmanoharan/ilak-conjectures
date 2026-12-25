import Std

namespace SlidingWindowInterfaces

def shortcut (x : Nat) : Nat :=
  if x % 2 = 0 then x / 2 else (3*x+1)/2

def orbit (n : Nat) : Nat → Nat
  | 0 => n
  | k+1 => shortcut (orbit n k)

theorem odd_shift (x : Nat) (h : x % 2 = 1) :
    2 * (shortcut x + 1) = 3 * (x+1) := by
  have hn : ¬ x % 2 = 0 := by omega
  simp only [shortcut, if_neg hn]
  omega

theorem even_shift_le (x : Nat) (h : x % 2 = 0) :
    shortcut x + 1 ≤ x + 1 := by
  simp only [shortcut, if_pos h]
  omega

/-- Exact affine identity for an all-odd shortcut run. -/
theorem odd_run_shifted (n k : Nat)
    (h : ∀ j, j < k → orbit n j % 2 = 1) :
    2^k * (orbit n k + 1) = 3^k * (n+1) := by
  induction k with
  | zero => simp [orbit]
  | succ k ih =>
    have hh : ∀ j, j < k → orbit n j % 2 = 1 := by
      intro j hj
      exact h j (by omega)
    have hk := odd_shift (orbit n k) (h k (by omega))
    have hprev := ih hh
    rw [orbit, Nat.pow_succ, Nat.pow_succ]
    calc
      (2^k*2)*(shortcut (orbit n k)+1) =
          2^k*(2*(shortcut (orbit n k)+1)) := by ac_rfl
      _ = 2^k*(3*(orbit n k+1)) := by rw [hk]
      _ = 3*(2^k*(orbit n k+1)) := by ac_rfl
      _ = 3*(3^k*(n+1)) := by rw [hprev]
      _ = (3^k*3)*(n+1) := by ac_rfl

/-- Nonnegative version of the affine shifted-coordinate identity for A>D. -/
theorem affine_shift_exact (A D d b x y : Nat)
    (hd : A = d+D) (h : D*y = A*x+b) :
    D*(d*y+b) = A*(d*x+b) := by
  calc
    D*(d*y+b) = d*(D*y)+D*b := by
      rw [Nat.mul_add]
      congr 1
      ac_rfl
    _ = d*(A*x+b)+D*b := by rw [h]
    _ = A*(d*x)+(d+D)*b := by
      rw [Nat.mul_add, Nat.add_mul]
      ac_rfl
    _ = A*(d*x+b) := by rw [← hd, Nat.mul_add]

/-- Exact one-step weighted path-count budget for a binary graph. -/
theorem weighted_row_bound (p q x y M : Nat)
    (hx : x ≤ M) (hy : y ≤ M) :
    p*x+q*y ≤ (p+q)*M := by
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_left p hx) (Nat.mul_le_mul_left q hy)

#print axioms odd_shift
#print axioms even_shift_le
#print axioms odd_run_shifted
#print axioms affine_shift_exact
#print axioms weighted_row_bound

end SlidingWindowInterfaces
