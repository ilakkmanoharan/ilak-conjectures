import Std

namespace FractalDynamicsAtlas

def control (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3*n+5)/2

theorem control_cycle_one :
    control 1 = 4 ∧ control 4 = 2 ∧ control 2 = 1 := by decide

theorem control_cycle_five :
    control 5 = 10 ∧ control 10 = 5 := by decide

theorem uniform_slope_product_neg : 1 * 3 < 2 ^ 2 := by decide

def deletedCell4 (n : Nat) : Nat :=
  let q := n / 81
  let r := n % 81
  let count := (if r % 3 = 1 then 1 else 0) +
    (if (r / 3) % 3 = 1 then 1 else 0) +
    (if (r / 9) % 3 = 1 then 1 else 0) +
    (if (r / 27) % 3 = 1 then 1 else 0)
  if r = 0 then q else if count >= 2 then 82*q+r+1 else q+40

theorem deletion_cycle :
    deletedCell4 40 = 41 ∧ deletedCell4 41 = 42 ∧
    deletedCell4 42 = 43 ∧ deletedCell4 43 = 44 ∧
    deletedCell4 44 = 45 ∧ deletedCell4 45 = 40 := by decide

def mapA (n : Nat) : Nat := if n = 2 then 3 else 1
def mapB (n : Nat) : Nat := if n = 3 then 2 else 1

theorem switch_witness : mapA 2 = 3 ∧ mapB 3 = 2 := by decide

theorem product_preserves
    {X Y : Type} (f : X → X) (g : Y → Y)
    (A : X → Prop) (B : Y → Prop)
    (hf : ∀ x, A x → A (f x)) (hg : ∀ y, B y → B (g y))
    (x : X) (y : Y) (h : A x ∧ B y) :
    A (f x) ∧ B (g y) :=
  ⟨hf x h.1, hg y h.2⟩

#print axioms control_cycle_one
#print axioms control_cycle_five
#print axioms uniform_slope_product_neg
#print axioms deletion_cycle
#print axioms switch_witness
#print axioms product_preserves

end FractalDynamicsAtlas


namespace FractalDynamicsAtlas

def trajectory {X : Type} (f : X → X) (x : X) : Nat → X
  | 0 => x
  | n+1 => f (trajectory f x n)

theorem trajectory_add {X : Type} (f : X → X) (x : X) (m n : Nat) :
    trajectory f x (m+n) = trajectory f (trajectory f x m) n := by
  induction n with
  | zero => simp [trajectory]
  | succ n ih => simp [Nat.add_succ, trajectory, ih]

theorem trajectory_stays {X : Type} (f : X → X) (C : X → Prop)
    (h : ∀ x, C x → C (f x)) (x : X) (hx : C x) (n : Nat) :
    C (trajectory f x n) := by
  induction n with
  | zero => exact hx
  | succ n ih => exact h _ ih

theorem finite_joint_entry {X : Type} (f : Nat → X → X)
    (x : Nat → X) (C : Nat → X → Prop)
    (hclose : ∀ i y, C i y → C i (f i y))
    (hentry : ∀ i, ∃ t, C i (trajectory (f i) (x i) t)) :
    ∀ N : Nat, ∃ t, ∀ i, i < N → C i (trajectory (f i) (x i) t) := by
  intro N
  induction N with
  | zero =>
    exact ⟨0, fun i hi => False.elim (Nat.not_lt_zero i hi)⟩
  | succ N ih =>
    obtain ⟨m, hm⟩ := ih
    obtain ⟨n, hn⟩ := hentry N
    refine ⟨m+n, ?_⟩
    intro i hi
    by_cases hlt : i < N
    · rw [trajectory_add]
      exact trajectory_stays (f i) (C i) (hclose i) _ (hm i hlt) n
    · have heq : i = N := by omega
      subst i
      rw [Nat.add_comm m n, trajectory_add]
      exact trajectory_stays (f N) (C N) (hclose N) _ hn m

theorem descent_implies_entry (f : Nat → Nat) (C : Nat → Prop)
    (hstep : ∀ n, ¬ C n → ∃ k, C (trajectory f n k) ∨ trajectory f n k < n) :
    ∀ n, ∃ t, C (trajectory f n t) := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : C n
    · exact ⟨0, hn⟩
    · obtain ⟨k, hk⟩ := hstep n hn
      rcases hk with hit | smaller
      · exact ⟨k, hit⟩
      · obtain ⟨l, hl⟩ := ih _ smaller
        refine ⟨k+l, ?_⟩
        rw [trajectory_add]
        exact hl

theorem affine_step_recurrence (D A B m a c x y z : Int)
    (h : D*y = A*x+B) (hs : m*z = a*y+c) :
    (m*D)*z = (a*A)*x+(a*B+c*D) := by
  calc
    (m*D)*z = D*(m*z) := by ac_rfl
    _ = D*(a*y+c) := by rw [hs]
    _ = a*(D*y)+c*D := by rw [Int.mul_add]; congr 1 <;> ac_rfl
    _ = a*(A*x+B)+c*D := by rw [h]
    _ = (a*A)*x+(a*B+c*D) := by rw [Int.mul_add, Int.mul_assoc, Int.add_assoc]

#print axioms trajectory_add
#print axioms trajectory_stays
#print axioms finite_joint_entry
#print axioms descent_implies_entry
#print axioms affine_step_recurrence

end FractalDynamicsAtlas


namespace FractalDynamicsAtlas

/-- Shortcut clock; all statements below are unconditional arithmetic lemmas. -/
def shortcut (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3*n+1)/2

theorem shortcut_positive (n : Nat) (h : 0 < n) :
    0 < shortcut n := by
  unfold shortcut
  split <;> omega

theorem shortcut_odd_avoids_three (n : Nat) (h : n % 2 = 1) :
    shortcut n % 3 ≠ 0 := by
  unfold shortcut
  split <;> omega

theorem shortcut_preserves_nonmultiple_three (n : Nat) (h : n % 3 ≠ 0) :
    shortcut n % 3 ≠ 0 := by
  unfold shortcut
  split <;> omega

theorem trajectory_avoids_three (n : Nat) (h : n % 3 ≠ 0) (k : Nat) :
    trajectory shortcut n k % 3 ≠ 0 := by
  induction k with
  | zero => exact h
  | succ k ih => exact shortcut_preserves_nonmultiple_three _ ih

theorem odd_nonmultiple_three_residue (n : Nat)
    (hodd : n % 2 = 1) (hthree : n % 3 ≠ 0) :
    n % 6 = 1 ∨ n % 6 = 5 := by omega

/-- Any three distinct increasing integers in the two permitted residue
classes span at least six units. -/
theorem coprime_six_spacing (x y z : Nat)
    (hx : x % 6 = 1 ∨ x % 6 = 5)
    (hy : y % 6 = 1 ∨ y % 6 = 5)
    (hz : z % 6 = 1 ∨ z % 6 = 5)
    (hxy : x < y) (hyz : y < z) :
    x + 6 ≤ z := by
  rcases hx with hx | hx <;> rcases hy with hy | hy <;>
    rcases hz with hz | hz <;> omega

#print axioms shortcut_positive
#print axioms shortcut_odd_avoids_three
#print axioms shortcut_preserves_nonmultiple_three
#print axioms trajectory_avoids_three
#print axioms odd_nonmultiple_three_residue
#print axioms coprime_six_spacing

end FractalDynamicsAtlas
