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


namespace FractalDynamicsAtlas

/-- Shortcut odd count before the time k. -/
def shortcutOddCount (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => shortcutOddCount n k +
      (if trajectory shortcut n k % 2 = 0 then 0 else 1)

/-- Finite affine upper bound, including the additive term. -/
theorem shortcut_scaled_upper (n k : Nat) :
    2^k * (trajectory shortcut n k + 1) ≤
      3^(shortcutOddCount n k) * (n + 2^k) := by
  induction k with
  | zero => simp [trajectory, shortcutOddCount]
  | succ k ih =>
    let x := trajectory shortcut n k
    let D := 2^k
    let A := 3^(shortcutOddCount n k)
    have h : D*(x+1) ≤ A*(n+D) := ih
    have hA : 0 < A := Nat.pow_pos (by decide)
    by_cases he : x % 2 = 0
    · have hs : 2*(shortcut x+1) = x+2 := by
        simp only [shortcut, if_pos he]
        omega
      have hc : shortcutOddCount n (k+1) = shortcutOddCount n k := by
        change shortcutOddCount n k + (if x % 2 = 0 then 0 else 1) = _
        simp [he]
      rw [trajectory, hc, Nat.pow_succ]
      change (D*2)*(shortcut x+1) ≤ A*(n+D*2)
      have hAD : D ≤ A*D := by
        simpa using Nat.mul_le_mul_right D (show 1 ≤ A by omega)
      calc
        (D*2)*(shortcut x+1) = D*(x+1)+D := by
          rw [Nat.mul_assoc, hs, show x+2=(x+1)+1 by omega, Nat.mul_add, Nat.mul_one]
        _ ≤ A*(n+D)+D := Nat.add_le_add_right h D
        _ ≤ A*(n+D)+A*D := Nat.add_le_add_left hAD _
        _ = A*(n+D*2) := by rw [← Nat.mul_add]; congr 1 <;> omega
    · have hs : 2*(shortcut x+1) = 3*(x+1) := by
        simp only [shortcut, if_neg he]
        omega
      have hc : shortcutOddCount n (k+1) = shortcutOddCount n k+1 := by
        change shortcutOddCount n k + (if x % 2 = 0 then 0 else 1) = _
        simp [he]
      rw [trajectory, hc, Nat.pow_succ, Nat.pow_succ]
      change (D*2)*(shortcut x+1) ≤ (A*3)*(n+D*2)
      calc
        (D*2)*(shortcut x+1) = 3*(D*(x+1)) := by
          rw [Nat.mul_assoc, hs]; ac_rfl
        _ ≤ 3*(A*(n+D)) := Nat.mul_le_mul_left 3 h
        _ = (A*3)*(n+D) := by ac_rfl
        _ ≤ (A*3)*(n+D*2) := Nat.mul_le_mul_left _ (by omega)

/-- Any affine branch envelope meeting the quarter-slope threshold
lands in the lower half of the dyadic interval. -/
theorem half_image_of_scaled_bound (D A x y : Nat)
    (hD : 0 < D) (hx : x ≤ D) (hA : 4*A ≤ D)
    (h : D*y ≤ A*(x+D)) : 2*y ≤ D := by
  have hstep : A*(x+D) ≤ A*(2*D) :=
    Nat.mul_le_mul_left A (by omega)
  have hb : D*y ≤ D*(2*A) := by
    calc
      D*y ≤ A*(x+D) := h
      _ ≤ A*(2*D) := hstep
      _ = D*(2*A) := by ac_rfl
  have hy : y ≤ 2*A := Nat.le_of_mul_le_mul_left hb hD
  omega

theorem shortcut_quarter_slope_half_image (n k : Nat)
    (hn : n ≤ 2^k)
    (hg : 4*3^(shortcutOddCount n k) ≤ 2^k) :
    2*trajectory shortcut n k ≤ 2^k := by
  have hD : 0 < 2^k := Nat.pow_pos (by decide)
  have h := shortcut_scaled_upper n k
  have h' : 2^k * trajectory shortcut n k ≤
      3^(shortcutOddCount n k) * (n+2^k) :=
    Nat.le_trans (Nat.mul_le_mul_left _ (by omega)) h
  exact half_image_of_scaled_bound _ _ _ _ hD hn hg h'

/-- A common finite clock is injective on any nonrepeating orbit. -/
theorem common_clock_injective_of_nonrepetition {X : Type}
    (f : X → X) (n : X)
    (h : ∀ i j, trajectory f n i = trajectory f n j → i = j)
    (i j k : Nat)
    (he : trajectory f (trajectory f n i) k =
          trajectory f (trajectory f n j) k) : i = j := by
  rw [← trajectory_add, ← trajectory_add] at he
  exact Nat.add_right_cancel (h _ _ he)

/-- Conditional arithmetic ingredient of factor uniqueness: two distinct
states below the modulus cannot share a residue. -/
theorem residue_collision_below_modulus (D x y : Nat)
    (hx : x < D) (hy : y < D) (h : x % D = y % D) : x = y := by
  simpa [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy] using h

#print axioms shortcut_scaled_upper
#print axioms half_image_of_scaled_bound
#print axioms shortcut_quarter_slope_half_image
#print axioms common_clock_injective_of_nonrepetition
#print axioms residue_collision_below_modulus

end FractalDynamicsAtlas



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



namespace FDASpectral

/-- A binary weighted transfer operator; zero coefficients represent missing edges. -/
def step {ι : Type} (a b : ι → Nat) (f g : ι → ι)
    (v : ι → Nat) (i : ι) : Nat :=
  a i * v (f i) + b i * v (g i)

theorem step_mono {ι : Type} (a b : ι → Nat) (f g : ι → ι)
    (v w : ι → Nat) (h : ∀ i, v i ≤ w i) (i : ι) :
    step a b f g v i ≤ step a b f g w i := by
  unfold step
  exact Nat.add_le_add (Nat.mul_le_mul_left _ (h _)) (Nat.mul_le_mul_left _ (h _))

theorem step_scale {ι : Type} (a b : ι → Nat) (f g : ι → ι)
    (v : ι → Nat) (c : Nat) (i : ι) :
    step a b f g (fun j => c * v j) i = c * step a b f g v i := by
  simp only [step, Nat.mul_add]
  ac_rfl

def paths {ι : Type} (a b : ι → Nat) (f g : ι → ι)
    (v : ι → Nat) : Nat → ι → Nat
  | 0 => v
  | k+1 => step a b f g (paths a b f g v k)

/-- Exact induction of a rational super-vector inequality over arbitrary horizons. -/
theorem rational_path_bound {ι : Type} (a b : ι → Nat) (f g : ι → ι)
    (v : ι → Nat) (d r : Nat)
    (h : ∀ i, d * step a b f g v i ≤ r * v i) (k : Nat) (i : ι) :
    d^k * paths a b f g v k i ≤ r^k * v i := by
  induction k generalizing i with
  | zero => simp [paths]
  | succ k ih =>
    have hstep : d^k * step a b f g (paths a b f g v k) i ≤
        r^k * step a b f g v i := by
      simpa only [step_scale] using
        (step_mono a b f g (fun j => d^k * paths a b f g v k j)
          (fun j => r^k * v j) ih i)
    rw [paths, Nat.pow_succ, Nat.pow_succ]
    calc
      d^k * d * step a b f g (paths a b f g v k) i =
          d * (d^k * step a b f g (paths a b f g v k) i) := by ac_rfl
      _ ≤ d * (r^k * step a b f g v i) := Nat.mul_le_mul_left _ hstep
      _ = r^k * (d * step a b f g v i) := by ac_rfl
      _ ≤ r^k * (r * v i) := Nat.mul_le_mul_left _ (h i)
      _ = r^k * r * v i := by ac_rfl

/-- Reverse inequality for a nonnegative sub-vector. -/
theorem rational_path_lower {ι : Type} (a b : ι → Nat) (f g : ι → ι)
    (v : ι → Nat) (d r : Nat)
    (h : ∀ i, r * v i ≤ d * step a b f g v i) (k : Nat) (i : ι) :
    r^k * v i ≤ d^k * paths a b f g v k i := by
  induction k generalizing i with
  | zero => simp [paths]
  | succ k ih =>
    have hstep : r^k * step a b f g v i ≤
        d^k * step a b f g (paths a b f g v k) i := by
      simpa only [step_scale] using
        (step_mono a b f g (fun j => r^k * v j)
          (fun j => d^k * paths a b f g v k j) ih i)
    rw [paths, Nat.pow_succ, Nat.pow_succ]
    calc
      r^k * r * v i = r^k * (r*v i) := by ac_rfl
      _ ≤ r^k * (d * step a b f g v i) := Nat.mul_le_mul_left _ (h i)
      _ = d * (r^k * step a b f g v i) := by ac_rfl
      _ ≤ d * (d^k * step a b f g (paths a b f g v k) i) := Nat.mul_le_mul_left _ hstep
      _ = d^k * d * step a b f g (paths a b f g v k) i := by ac_rfl

/-- Count clean and spoiled windows, even when the window length exceeds the prefix. -/
theorem mismatch_budget (N L m clean bad : Nat)
    (hN : N ≤ L + clean + bad) (hc : clean ≤ L) (hb : bad ≤ m*L) :
    N ≤ (m+2)*L := by
  rw [Nat.add_mul]
  omega

/-- If two distinct values have a congruence witness their span is at least the modulus. -/
theorem congruence_span (x y modulus k : Nat)
    (hk : 1 ≤ k) (h : y = x + modulus*k) :
    x+modulus ≤ y := by
  have hh := Nat.mul_le_mul_left modulus hk
  rw [Nat.mul_one] at hh
  omega

/-- The odd-run correction is bounded by the start plus one. -/
theorem odd_run_correction (x y r : Nat)
    (h : 2^r * (y+1) = 3^r * (x+1)) :
    2^r * y ≤ 3^r * (x+1) := by
  calc
    2^r * y ≤ 2^r * (y+1) := Nat.mul_le_mul_left _ (by omega)
    _ = 3^r * (x+1) := h

#print axioms step_mono
#print axioms step_scale
#print axioms rational_path_bound
#print axioms rational_path_lower
#print axioms mismatch_budget
#print axioms congruence_span
#print axioms odd_run_correction
end FDASpectral



namespace FDACoefficient

/-- A finite sequence in any total transitive reflexive relation has a minimum. -/
theorem finite_minimum {α : Type} (f : Nat → α) (rel : α → α → Prop)
    (hr : ∀ x, rel x x) (ht : ∀ x y z, rel x y → rel y z → rel x z)
    (hlin : ∀ x y, rel x y ∨ rel y x) (N : Nat) :
    ∃ k, k ≤ N ∧ ∀ j, j ≤ N → rel (f k) (f j) := by
  induction N with
  | zero =>
    refine ⟨0, Nat.le_refl _, ?_⟩
    intro j hj
    have h : j = 0 := by omega
    rw [h]
    exact hr _
  | succ N ih =>
    obtain ⟨k, hk, hm⟩ := ih
    rcases hlin (f k) (f (N+1)) with h | h
    · refine ⟨k, by omega, ?_⟩
      intro j hj
      by_cases he : j = N+1
      · rw [he]
        exact h
      · exact hm j (by omega)
    · refine ⟨N+1, by omega, ?_⟩
      intro j hj
      by_cases he : j = N+1
      · rw [he]
        exact hr _
      · exact ht _ _ _ h (hm j (by omega))

/-- A finite prefix contains a global minimum if the tail dominates the first value. -/
theorem attained_minimum {α : Type} (f : Nat → α) (rel : α → α → Prop)
    (hr : ∀ x, rel x x) (ht : ∀ x y z, rel x y → rel y z → rel x z)
    (hlin : ∀ x y, rel x y ∨ rel y x) (N : Nat)
    (tail : ∀ j, N ≤ j → rel (f 0) (f j)) :
    ∃ k, ∀ j, rel (f k) (f j) := by
  obtain ⟨k, hk, hm⟩ := finite_minimum f rel hr ht hlin N
  refine ⟨k, ?_⟩
  intro j
  by_cases hj : j ≤ N
  · exact hm j hj
  · exact ht _ _ _ (hm 0 (by omega)) (tail j (by omega))

/-- A noncontracting multiplicative coefficient in a nonnegative affine map prevents descent. -/
theorem affine_no_descent (A D C x y : Nat) (hD : 0 < D)
    (hc : D ≤ A) (he : D*y = A*x+C) : x ≤ y := by
  have h := Nat.mul_le_mul_right x hc
  have h' : D*x ≤ D*y := by omega
  exact Nat.le_of_mul_le_mul_left h' hD

/-- A closed positive affine chain with positive additive part is contracting. -/
theorem closed_affine_contracts (A D C x : Nat)
    (hC : 0 < C) (he : D*x = A*x+C) : A < D := by
  by_cases h : A < D
  · exact h
  · have hlo : D ≤ A := by omega
    have hh := Nat.mul_le_mul_right x hlo
    omega

/-- Lifting by the modulus changes next parity because the endpoint multiplier is odd. -/
theorem lift_parity_flip (y A : Nat) (hA : A % 2 = 1) :
    (y+A)%2 ≠ y%2 := by omega

/-- The affine endpoint moves by A when the starting representative is lifted by D. -/
theorem affine_lift_endpoint (A D C r y z : Nat) (hD : 0 < D)
    (hy : D*y = A*r+C) (hz : D*z = A*(r+D)+C) : z = y+A := by
  have hh : D*z = D*(y+A) := by
    rw [hz, Nat.mul_add, Nat.mul_add, hy]
    ac_rfl
  exact Nat.le_antisymm
    (Nat.le_of_mul_le_mul_left (Nat.le_of_eq hh) hD)
    (Nat.le_of_mul_le_mul_left (Nat.le_of_eq hh.symm) hD)

/-- Two successive positive residue representatives either stay or lift.
    A sub-modulus next representative rules out the lift. -/
theorem small_representative_stays (r s modulus : Nat)
    (h : s = r ∨ s = r+modulus) (hs : s < modulus) : s = r := by
  rcases h with h | h
  · exact h
  · omega

/-- A binary lift ray is monotone. -/
theorem lift_ray_monotone (r : Nat → Nat)
    (h : ∀ k, r (k+1) = r k ∨ r (k+1) = r k + 2^k)
    (i j : Nat) (hij : i ≤ j) : r i ≤ r j := by
  induction j with
  | zero =>
    have he : i = 0 := by omega
    rw [he]
    exact Nat.le_refl _
  | succ j ih =>
    by_cases he : i = j+1
    · rw [he]
      exact Nat.le_refl _
    · have hs : r j ≤ r (j+1) := by
        rcases h j with hv | hv
        · rw [hv]
          exact Nat.le_refl _
        · rw [hv]
          exact Nat.le_add_right _ _
      exact Nat.le_trans (ih (by omega)) hs

/-- A bounded lift ray eventually stabilizes: the finite-integer bridge. -/
theorem bounded_lift_ray_stabilizes (r : Nat → Nat)
    (h : ∀ k, r (k+1) = r k ∨ r (k+1) = r k + 2^k)
    (B : Nat) (hb : ∀ k, r k ≤ B) :
    ∃ k, ∀ j, k ≤ j → r j = r k := by
  induction B with
  | zero =>
    refine ⟨0, ?_⟩
    intro j hj
    have h1 := hb j
    have h0 := hb 0
    omega
  | succ B ih =>
    by_cases hit : ∃ k, r k = B+1
    · obtain ⟨k,hk⟩ := hit
      refine ⟨k, ?_⟩
      intro j hj
      have h1 := lift_ray_monotone r h k j hj
      have h2 := hb j
      omega
    · apply ih
      intro k
      have h1 := hb k
      have h2 : r k ≠ B+1 := fun he => hit ⟨k,he⟩
      omega

/-- If two different one-step representatives are offered, one must lift. -/
theorem distinct_extensions_force_lift (r s t D : Nat)
    (hs : s = r ∨ s = r+D) (ht : t = r ∨ t = r+D)
    (hne : s ≠ t) : s = r+D ∨ t = r+D := by
  rcases hs with hs | hs
  · rcases ht with ht | ht
    · exact False.elim (hne (hs.trans ht.symm))
    · exact Or.inr ht
  · exact Or.inl hs

#print axioms finite_minimum
#print axioms attained_minimum
#print axioms affine_no_descent
#print axioms closed_affine_contracts
#print axioms lift_parity_flip
#print axioms affine_lift_endpoint
#print axioms small_representative_stays
#print axioms lift_ray_monotone
#print axioms bounded_lift_ray_stabilizes
#print axioms distinct_extensions_force_lift
end FDACoefficient



namespace FDALiftBudget

/-- A prefix with no lifts leaves its positive representative unchanged. -/
theorem zero_run_constant (r b : Nat → Nat)
    (hr : ∀ j, r (j+1) = r j + 2^j * b j)
    (L H : Nat) (hz : ∀ k, k < H → b (L+k) = 0) :
    r (L+H) = r L := by
  induction H with
  | zero => simp
  | succ H ih =>
    have hb : b (L+H) = 0 := hz H (by omega)
    have hi := ih (fun k hk => hz k (by omega))
    rw [show L + (H+1) = (L+H)+1 by omega, hr, hb, Nat.mul_zero, Nat.add_zero, hi]

/-- If the representative at a bounded future horizon exceeds the current bound,
    a nonzero lift inside that finite interval is compulsory. -/
theorem bounded_representative_forces_lift (r b : Nat → Nat)
    (hr : ∀ j, r (j+1) = r j + 2^j * b j)
    (L H B : Nat) (hL : r L ≤ B) (hH : B < r (L+H)) :
    ∃ k, k < H ∧ b (L+k) ≠ 0 := by
  classical
  by_cases h : ∃ k, k < H ∧ b (L+k) ≠ 0
  · exact h
  · have hz : ∀ k, k < H → b (L+k) = 0 := by
      intro k hk
      by_cases hb : b (L+k) = 0
      · exact hb
      · exact False.elim (h ⟨k,hk,hb⟩)
    have he := zero_run_constant r b hr L H hz
    omega

/-- Abstract finite failure-window rule. A surviving future prefix cannot equal
    a representative known to fail at that horizon. This does not prove failure. -/
theorem failed_representative_forces_lift (r b : Nat → Nat)
    (hr : ∀ j, r (j+1) = r j + 2^j * b j)
    (survives : Nat → Nat → Prop) (L H : Nat)
    (hbad : ¬ survives (L+H) (r L))
    (hgood : survives (L+H) (r (L+H))) :
    ∃ k, k < H ∧ b (L+k) ≠ 0 := by
  classical
  by_cases h : ∃ k, k < H ∧ b (L+k) ≠ 0
  · exact h
  · have hz : ∀ k, k < H → b (L+k) = 0 := by
      intro k hk
      by_cases hb : b (L+k) = 0
      · exact hb
      · exact False.elim (h ⟨k,hk,hb⟩)
    have he := zero_run_constant r b hr L H hz
    rw [he] at hgood
    exact False.elim (hbad hgood)

def liftCount (b : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k+1 => liftCount b k + b k

/-- Count of nonzero binary lifts is nondecreasing. -/
theorem count_monotone (b : Nat → Nat) (i j : Nat) (hij : i ≤ j) :
    liftCount b i ≤ liftCount b j := by
  induction j with
  | zero =>
    have he : i = 0 := by omega
    subst i
    exact Nat.le_refl _
  | succ j ih =>
    by_cases he : i = j+1
    · subst i
      exact Nat.le_refl _
    · have hh := ih (by omega)
      simp only [liftCount]
      omega

/-- A lift at one position raises every subsequent cumulative count. -/
theorem count_increases_after_nonzero (b : Nat → Nat) (k H : Nat)
    (hk : k < H) (hb : b k ≠ 0) :
    liftCount b k < liftCount b H := by
  have hh := count_monotone b (k+1) H (by omega)
  simp only [liftCount] at hh
  omega

/-- An abstract finite certificate with a bounded count proves a further lift.
    The finite arithmetic certificate itself must be established separately. -/
theorem finite_budget_certificate (b : Nat → Nat) (B H : Nat)
    (certificate : liftCount b H ≤ B → False) :
    B+1 ≤ liftCount b H := by
  by_cases h : B+1 ≤ liftCount b H
  · exact h
  · exact False.elim (certificate (by omega))

/-- Quantifier needed for the infinite arithmetic conjecture: an unbounded
    family of finite budget certificates, not just a single finite search. -/
theorem all_budgets_unbounded (b : Nat → Nat)
    (cert : ∀ B, ∃ H, B+1 ≤ liftCount b H) :
    ¬ ∃ B, ∀ H, liftCount b H ≤ B := by
  intro h
  obtain ⟨B,hB⟩ := h
  obtain ⟨H,hH⟩ := cert B
  have hb := hB H
  omega

def shortcut (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3*n+1)/2

def oddCount (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => n % 2 + oddCount (shortcut n) k

def survives (n : Nat) : Nat → Bool
  | 0 => true
  | k+1 => survives n k && decide (2^(k+1) < 3^(oddCount n (k+1)))

def bitCount (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => n % 2 + bitCount (n/2) k

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
/-- Exhaustive seven-bit check in the Lean kernel: every surviving positive
    representative r at horizon 7 has at least three ones in r-1.
    Larger lift-depth certificates use external exact-integer replay instead. -/
theorem seven_bit_check :
    (List.range 128).all
      (fun k => !(survives (k+1) 7) || decide (3 ≤ bitCount k 7)) = true := by
  decide

#print axioms zero_run_constant
#print axioms bounded_representative_forces_lift
#print axioms failed_representative_forces_lift
#print axioms count_monotone
#print axioms count_increases_after_nonzero
#print axioms finite_budget_certificate
#print axioms all_budgets_unbounded
#print axioms seven_bit_check
end FDALiftBudget



namespace FDALiftPropagation

/-- From a finite parent failure and suffix multiplier at least 1/V,
    the parent prefix coefficient is strictly below V. -/
theorem parent_prefix_budget (P Q U V : Nat)
    (hu : 1 ≤ U) (hf : P*U < Q*V) : P < Q*V := by
  have hm : P ≤ P*U := by
    simpa using (Nat.mul_le_mul_left P hu)
  exact Nat.lt_of_le_of_lt hm hf

/-- Applying an odd/even alternate branch with positive numerator M
    turns the prefix bound 2*D into a strict budget M*D. -/
theorem alternate_branch_budget (P Q D M : Nat)
    (hm : 0 < M) (hp : P < Q*(2*D)) :
    M*P < (M*D)*(2*Q) := by
  calc
    M*P < M*(Q*(2*D)) := Nat.mul_lt_mul_of_pos_left hp hm
    _ = (M*D)*(2*Q) := by ac_rfl

/-- A suffix contraction at most 1/B discharges a strict rational budget B. -/
theorem discharge_budget (P Q B U V : Nat)
    (hu : 0 < U) (hp : P < B*Q) (ht : B*U ≤ V) :
    P*U < Q*V := by
  calc
    P*U < (B*Q)*U := Nat.mul_lt_mul_of_pos_right hp hu
    _ = Q*(B*U) := by ac_rfl
    _ ≤ Q*V := Nat.mul_le_mul_left Q ht

/-- On a synchronized suffix, the downward alternate branch removes one
    odd factor, so the child's numerator fails when the parent's fails. -/
theorem downward_matching_failure (A D : Nat) (hf : 3*A < D) :
    A < D := by omega

/-- A terminal lift replaces the parent's final even step by an odd step.
    It cannot fail at the parent's failure horizon. -/
theorem terminal_lift_survives (A Q : Nat)
    (hprev : Q < A) (hf : A < 2*Q) :
    2*Q < 3*A ∧ 3*A < 6*Q := by omega

/-- Two subsequent even steps are enough for a terminal lift. -/
theorem terminal_two_even_failure (A Q : Nat)
    (hf : A < 2*Q) : 3*A < 8*Q := by omega

/-- An odd endpoint shift flips its parity. -/
theorem odd_shift_flips (x A : Nat) (ha : A % 2 = 1) :
    (x+A)%2 = 1-x%2 := by omega

/-- The terminal endpoint (3*(x+A)+1)/2 is divisible by four
    if x+A is congruent to five modulo eight. -/
theorem terminal_two_even_residue (y : Nat) (hy : y%8 = 5) :
    ((3*y+1)/2)%4 = 0 := by omega

def next (n : Nat) : Nat := if n%2 = 0 then n/2 else (3*n+1)/2

def prefixBudget (B x A D : Nat) : Nat → Bool
  | 0 => false
  | k+1 =>
    let A' := if x%2 = 0 then A else 3*A
    let D' := 2*D
    decide (B*A' ≤ D') || prefixBudget B (next x) A' D' k

def certificateCount (B H : Nat) : Nat :=
  (List.range (2^H)).foldl
    (fun c x => if prefixBudget B x 1 1 H then c+1 else c) 0

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
/-- Kernel check: exactly 177 out of 256 eight-bit suffix residues
    discharge a terminal lift's uniform budget B=3. -/
theorem terminal_eight_bit_count : certificateCount 3 8 = 177 := by decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
/-- Exact example: parent 11 fails at horizon 5, its terminal lift
    27 fails at horizon 59, not at the parent's horizon. -/
theorem delayed_terminal_example :
    prefixBudget 1 11 1 1 4 = false ∧
    prefixBudget 1 11 1 1 5 = true ∧
    prefixBudget 1 27 1 1 58 = false ∧
    prefixBudget 1 27 1 1 59 = true := by decide

#print axioms parent_prefix_budget
#print axioms alternate_branch_budget
#print axioms discharge_budget
#print axioms downward_matching_failure
#print axioms terminal_lift_survives
#print axioms terminal_two_even_failure
#print axioms odd_shift_flips
#print axioms terminal_two_even_residue
#print axioms terminal_eight_bit_count
#print axioms delayed_terminal_example
end FDALiftPropagation


namespace FDAPrefixSplice

def next (n : Nat) : Nat := if n%2 = 0 then n/2 else (3*n+1)/2

def iter (n : Nat) : Nat → Nat
  | 0 => n
  | k+1 => iter (next n) k

def oddCount (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => n%2 + oddCount (next n) k

def failureAt (n k : Nat) : Prop := 3^(oddCount n k) < 2^k

theorem iter_add (n t k : Nat) : iter n (t+k) = iter (iter n t) k := by
  induction t generalizing n with
  | zero => simp [iter]
  | succ t ih =>
    rw [show t+1+k=t+k+1 by omega]
    simp only [iter]
    exact ih (next n)

theorem oddCount_add (n t k : Nat) :
    oddCount n (t+k) = oddCount n t + oddCount (iter n t) k := by
  induction t generalizing n with
  | zero => simp [oddCount,iter]
  | succ t ih =>
    rw [show t+1+k=t+k+1 by omega]
    simp only [oddCount,iter]
    rw [ih]
    omega

/-- Cross-multiplied domination of prefixes transfers a strict suffix failure. -/
theorem rational_gain_transfer (A D P Q U V : Nat)
    (hd : 0 < D) (hdom : A*Q ≤ P*D) (hf : P*U < Q*V) :
    A*U < D*V := by
  have hh : (A*U)*Q < (D*V)*Q := by
    calc
      (A*U)*Q = (A*Q)*U := by ac_rfl
      _ ≤ (P*D)*U := Nat.mul_le_mul_right U hdom
      _ = (P*U)*D := by ac_rfl
      _ < (Q*V)*D := Nat.mul_lt_mul_of_pos_right hf hd
      _ = (D*V)*Q := by ac_rfl
  by_cases h : A*U < D*V
  · exact h
  · have hle : D*V ≤ A*U := by omega
    exact False.elim ((Nat.not_le_of_lt hh) (Nat.mul_le_mul_right Q hle))

/-- Fully orbit-level splice: matching endpoints and dominant replacement
    prefix imply a failure at the corresponding suffix horizon. -/
theorem splice_failure (n m t s k : Nat)
    (hjoin : iter n t = iter m s)
    (hdom : 3^(oddCount n t)*2^s ≤ 3^(oddCount m s)*2^t)
    (hm : failureAt m (s+k)) : failureAt n (t+k) := by
  unfold failureAt at hm ⊢
  rw [oddCount_add, Nat.pow_add, Nat.pow_add] at hm ⊢
  rw [hjoin]
  exact rational_gain_transfer _ _ _ _ _ _
    (Nat.pow_pos (by decide)) hdom hm

/-- If the replacement prefix survives, any finite replacement failure
    transfers at a finite suffix horizon. -/
theorem splice_eventual_failure (n m t s : Nat)
    (hjoin : iter n t = iter m s)
    (hdom : 3^(oddCount n t)*2^s ≤ 3^(oddCount m s)*2^t)
    (hpre : ∀ i, i ≤ s → ¬ failureAt m i)
    (hm : ∃ i, failureAt m i) : ∃ i, failureAt n i := by
  obtain ⟨i,hi⟩ := hm
  have hs : s ≤ i := by
    by_cases h : i ≤ s
    · exact False.elim (hpre i h hi)
    · omega
  have he : s+(i-s)=i := by omega
  refine ⟨t+(i-s),splice_failure n m t s (i-s) hjoin hdom ?_⟩
  rwa [he]

/-- A fixed positive residual gives a strict reduction. -/
theorem residual_strict (n m R : Nat) (hR : 0 < R)
    (h : m+R = n) : m<n := by omega

/-- An initial odd run is exact on the shifted integer n+1. -/
theorem odd_run (l q n : Nat) (hn : n+1 = 2^l*q) :
    iter n l+1 = 3^l*q ∧ oddCount n l=l := by
  induction l generalizing q n with
  | zero => simp [iter,oddCount] at hn ⊢
            exact hn
  | succ l ih =>
    have hbase : n+1=2*(2^l*q) := by
      rw [hn,Nat.pow_succ]
      ac_rfl
    have hw : n%2=1 := by omega
    have hv : next n+1=3*(2^l*q) := by
      simp only [next,hw,Nat.one_ne_zero,ite_false]
      omega
    have hv' : next n+1=2^l*(3*q) := by
      rw [hv]
      ac_rfl
    obtain ⟨he,ho⟩ := ih (3*q) (next n) hv'
    constructor
    · change iter (next n) l+1=3^(l+1)*q
      rw [he,Nat.pow_succ]
      ac_rfl
    · change n%2+oddCount (next n) l=l+1
      omega

/-- The 00 / 01 suffix synchronization on shifted endpoints. -/
theorem two_even_splice (x y : Nat) (hxy : x=3*y+2) (hx : x%4=0) :
    iter x 2=iter y 2 ∧ oddCount x 2=0 ∧ oddCount y 2=1 := by
  have hxe : x%2=0 := by omega
  have hye : y%2=0 := by omega
  have hx2 : (x/2)%2=0 := by omega
  have hy2 : (y/2)%2=1 := by omega
  have hxnext : next x=x/2 := by simp [next,hxe]
  have hynext : next y=y/2 := by simp [next,hye]
  have hxnext2 : next (x/2)=(x/2)/2 := by simp [next,hx2]
  have hynext2 : next (y/2)=(3*(y/2)+1)/2 := by simp [next,hy2]
  have hdiv : x/2=3*(y/2)+1 := by omega
  refine ⟨?_,?_,?_⟩
  · change next (next x)=next (next y)
    rw [hxnext,hynext,hxnext2,hynext2,hdiv]
  · change x%2+((next x)%2+0)=0
    rw [hxnext,hxe,hx2]
  · change y%2+((next y)%2+0)=1
    rw [hynext,hye,hy2]

/-- Parametric splice: initial odd run of a+2 steps, then two even steps,
    is replaced from m by a odds followed by even/odd. -/
theorem initial_run_splice (a q n m : Nat)
    (hn : n+1=2^(a+2)*q) (hm : m+1=2^a*(3*q))
    (he : (iter n (a+2))%4=0) :
    m<n ∧ iter n (a+4)=iter m (a+2) ∧
    oddCount n (a+4)=a+2 ∧ oddCount m (a+2)=a+1 := by
  obtain ⟨hx,hox⟩ := odd_run (a+2) q n hn
  obtain ⟨hy,hoy⟩ := odd_run a (3*q) m hm
  have hn' : n+1=4*(2^a*q) := by
    rw [hn,Nat.pow_add, show (2:Nat)^2=4 by decide]
    ac_rfl
  have hm' : m+1=3*(2^a*q) := by
    rw [hm]
    ac_rfl
  have hpow : 3^(a+2)*q=3*(3^a*(3*q)) := by
    rw [show a+2=(a+1)+1 by omega,Nat.pow_succ,Nat.pow_succ]
    ac_rfl
  have hxy : iter n (a+2)=3*iter m a+2 := by omega
  obtain ⟨hj,hj1,hj2⟩ := two_even_splice _ _ hxy he
  refine ⟨by omega,?_,?_,?_⟩
  · rw [show a+4=(a+2)+2 by omega,iter_add n (a+2) 2,iter_add m a 2]
    exact hj
  · rw [show a+4=(a+2)+2 by omega,oddCount_add,hox,hj1]
  · rw [oddCount_add,hoy,hj2]

/-- The replacement gain is at least the original gain (in fact 4/3 as large). -/
theorem family_gain_dominates (a : Nat) :
    3^(a+2)*2^(a+2) ≤ 3^(a+1)*2^(a+4) := by
  have hl : 3^(a+2)*2^(a+2) = (3^a*2^a)*36 := by
    rw [Nat.pow_add,Nat.pow_add,show (3:Nat)^2=9 by decide,
      show (2:Nat)^2=4 by decide]
    calc
      (3^a*9)*(2^a*4) = (3^a*2^a)*(9*4) := by ac_rfl
      _ = (3^a*2^a)*36 := by rfl
  have hr : 3^(a+1)*2^(a+4) = (3^a*2^a)*48 := by
    rw [Nat.pow_succ,Nat.pow_add,show (2:Nat)^4=16 by decide]
    calc
      (3^a*3)*(2^a*16) = (3^a*2^a)*(3*16) := by ac_rfl
      _ = (3^a*2^a)*48 := by rfl
  rw [hl,hr]
  exact Nat.mul_le_mul_left _ (by decide)

/-- Actual family failure transfer, conditional on the replacement's
    finite coefficient failure and the strict replacement prefix. -/
theorem initial_run_eventual_failure (a q n m : Nat)
    (hn : n+1=2^(a+2)*q) (hm : m+1=2^a*(3*q))
    (he : (iter n (a+2))%4=0)
    (hpre : ∀ i, i ≤ a+2 → ¬ failureAt m i)
    (hfinite : ∃ i, failureAt m i) :
    ∃ i, failureAt n i := by
  obtain ⟨_,hjoin,ho1,ho2⟩ := initial_run_splice a q n m hn hm he
  apply splice_eventual_failure n m (a+4) (a+2) hjoin _ hpre hfinite
  rw [ho1,ho2]
  exact family_gain_dominates a

/-- The explicit 64q+15 -> 48q+11 splice is an arithmetic identity. -/
theorem fixed_class_smaller (q : Nat) : 48*q+11 < 64*q+15 := by omega

/-- Finite kernel regression checks, not the general CRT search. -/
theorem concrete_splice :
    iter 15 6=iter 11 4 ∧ oddCount 15 6=4 ∧ oddCount 11 4=3 ∧
    failureAt 11 5 ∧ failureAt 15 7 := by
  unfold failureAt
  decide

theorem divisible_three_splice :
    iter 273 1=iter 191 10 ∧ oddCount 273 1=1 ∧ oddCount 191 10=7 ∧
    191<273 := by decide

/-- The half-size replacement has the same odd count and one fewer step. -/
theorem half_run_splice (a q n m : Nat)
    (hn : n+1=2^(a+1)*q) (hm : m+1=2^a*q)
    (he : (iter n (a+1))%4=0) :
    m<n ∧ iter n (a+3)=iter m (a+2) ∧
    oddCount n (a+3)=a+1 ∧ oddCount m (a+2)=a+1 := by
  obtain ⟨hx,hox⟩ := odd_run (a+1) q n hn
  obtain ⟨hy,hoy⟩ := odd_run a q m hm
  have hn' : n+1=2*(2^a*q) := by
    rw [hn,Nat.pow_succ]
    ac_rfl
  have hpow : 3^(a+1)*q=3*(3^a*q) := by
    rw [Nat.pow_succ]
    ac_rfl
  have hxy : iter n (a+1)=3*iter m a+2 := by omega
  obtain ⟨hj,hj1,hj2⟩ := two_even_splice _ _ hxy he
  refine ⟨by omega,?_,?_,?_⟩
  · rw [show a+3=(a+1)+2 by omega,iter_add n (a+1) 2,iter_add m a 2]
    exact hj
  · rw [show a+3=(a+1)+2 by omega,oddCount_add,hox,hj1]
  · rw [oddCount_add,hoy,hj2]

theorem half_run_gain (a : Nat) :
    3^(a+1)*2^(a+2) ≤ 3^(a+1)*2^(a+3) := by
  have hh : 2^(a+3)=2^(a+2)*2 := by
    rw [show a+3=(a+2)+1 by omega,Nat.pow_succ]
  rw [hh, ← Nat.mul_assoc]
  omega

theorem half_run_eventual_failure (a q n m : Nat)
    (hn : n+1=2^(a+1)*q) (hm : m+1=2^a*q)
    (he : (iter n (a+1))%4=0)
    (hpre : ∀ i, i ≤ a+2 → ¬ failureAt m i)
    (hfinite : ∃ i, failureAt m i) :
    ∃ i, failureAt n i := by
  obtain ⟨_,hjoin,ho1,ho2⟩ := half_run_splice a q n m hn hm he
  apply splice_eventual_failure n m (a+3) (a+2) hjoin _ hpre hfinite
  rw [ho1,ho2]
  exact half_run_gain a

#print axioms half_run_splice
#print axioms half_run_gain
#print axioms half_run_eventual_failure
#print axioms iter_add
#print axioms oddCount_add
#print axioms rational_gain_transfer
#print axioms splice_failure
#print axioms splice_eventual_failure
#print axioms residual_strict
#print axioms odd_run
#print axioms two_even_splice
#print axioms initial_run_splice
#print axioms family_gain_dominates
#print axioms initial_run_eventual_failure
#print axioms fixed_class_smaller
#print axioms concrete_splice
#print axioms divisible_three_splice
end FDAPrefixSplice


namespace FDALiftWeight

def liftedEndpoint (A x b : Nat) : Nat :=
  if x % 2 = b then x else x + A

/-- Lifting a canonical endpoint by its odd numerator selects either parity,
    while keeping the pre-step endpoint in [1,2A]. -/
theorem canonical_lift_interval (A x b : Nat)
    (ha : A%2=1) (hx : 0<x) (hxa : x≤A) (hb : b≤1) :
    0 < liftedEndpoint A x b ∧ liftedEndpoint A x b ≤ 2*A ∧
    liftedEndpoint A x b % 2=b := by
  unfold liftedEndpoint
  split <;> omega

theorem canonical_even_bound (A y : Nat)
    (hy : 0<y) (hya : y≤2*A) (he : y%2=0) :
    0<y/2 ∧ y/2≤A := by omega

theorem canonical_odd_bound (A y : Nat)
    (hy : 0<y) (hya : y≤2*A) (ho : y%2=1) :
    0<(3*y+1)/2 ∧ (3*y+1)/2≤3*A := by omega

/-- Both actual parity choices preserve the endpoint interval invariant. -/
theorem canonical_step_bound (A x b : Nat)
    (ha : A%2=1) (hx : 0<x) (hxa : x≤A) (hb : b≤1) :
    let y := liftedEndpoint A x b
    if b=0 then 0<y/2 ∧ y/2≤A
    else 0<(3*y+1)/2 ∧ (3*y+1)/2≤3*A := by
  obtain ⟨hl,hu,hp⟩ := canonical_lift_interval A x b ha hx hxa hb
  dsimp
  split
  · apply canonical_even_bound A _ hl hu
    omega
  · apply canonical_odd_bound A _ hl hu
    omega

/-- Congruent positive canonical endpoints for the same odd count coincide. -/
theorem canonical_residue_unique (A x y : Nat)
    (hx : 0<x) (hy : 0<y) (hxa : x≤A) (hya : y≤A)
    (he : x%A=y%A) : x=y := by
  by_cases hxl : x<A
  · by_cases hyl : y<A
    · rwa [Nat.mod_eq_of_lt hxl,Nat.mod_eq_of_lt hyl] at he
    · have hyA : y=A := by omega
      rw [hyA,Nat.mod_self,Nat.mod_eq_of_lt hxl] at he
      omega
  · have hxA : x=A := by omega
    by_cases hyl : y<A
    · rw [hxA,Nat.mod_self,Nat.mod_eq_of_lt hyl] at he
      omega
    · omega

theorem canonical_quotient (B x y : Nat)
    (hx : 0<x) (hy : 0<y)
    (h : (x-1)%B = y-1) :
    x=y+B*((x-1)/B) := by
  have ht := Nat.mod_add_div (x-1) B
  rw [h] at ht
  omega

/-- Exact endpoint alignment for a full dyadic cylinder, assuming A=B*c. -/
theorem cylinder_join (A B x y c d q : Nat)
    (hA : A=B*c) (hxy : x=y+B*d) :
    x+A*q=y+B*(d+c*q) := by
  calc
    x+A*q=(y+B*d)+(B*c)*q := by rw [hxy,hA]
    _=y+B*(d+c*q) := by rw [Nat.mul_add,Nat.mul_assoc,Nat.add_assoc]

/-- A list of exponents is an additive binary-power representation.
    Repetitions are allowed; carrying can only reduce its number of terms. -/
def value : List Nat → Nat
  | [] => 0
  | a::as => 2^a+value as

def shift (k : Nat) : List Nat → List Nat
  | [] => []
  | a::as => (k+a)::shift k as

def product : List Nat → List Nat → List Nat
  | [], _ => []
  | a::as, bs => shift a bs ++ product as bs

theorem value_append (xs ys : List Nat) :
    value (xs++ys)=value xs+value ys := by
  induction xs with
  | nil => simp [value]
  | cons a xs ih => simp [value,ih,Nat.add_assoc]

theorem value_shift (k : Nat) (xs : List Nat) :
    value (shift k xs)=2^k*value xs := by
  induction xs with
  | nil => simp [shift,value]
  | cons a xs ih =>
    simp only [shift,value,ih]
    rw [Nat.pow_add,Nat.mul_add]

theorem length_shift (k : Nat) (xs : List Nat) :
    (shift k xs).length=xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [shift,ih]

theorem value_product (xs ys : List Nat) :
    value (product xs ys)=value xs*value ys := by
  induction xs with
  | nil => simp [product,value]
  | cons a xs ih =>
    simp only [product,value_append,value_shift,ih,value]
    rw [Nat.add_mul]

theorem length_product (xs ys : List Nat) :
    (product xs ys).length=xs.length*ys.length := by
  induction xs with
  | nil => simp [product]
  | cons a xs ih =>
    simp only [product,List.length_append,length_shift,ih,List.length_cons]
    rw [Nat.add_mul,Nat.one_mul]
    omega

/-- The mixed-odd-count splice has an explicit binary-power witness for the
    replacement seed's shifted integer, at the asserted term budget. -/
theorem replacement_weight_witness (r d c q : List Nat) (s K : Nat)
    (hb : r.length+d.length+c.length*q.length<K) :
    ∃ z : List Nat,
      value z=value r+2^s*(value d+value c*value q) ∧ z.length<K := by
  refine ⟨r++shift s (d++product c q),?_,?_⟩
  · rw [value_append,value_shift,value_append,value_product]
  · rw [List.length_append,length_shift,List.length_append,length_product]
    omega

/-- Exact instance with a smaller odd count: 3039+4096q joins
    2279+3072q at 4696+6561q, using 12 and 10 steps respectively. -/
theorem mixed_example_alignment (q : Nat) :
    4870+6561*q = 496+2187*(2+3*q) := by omega

def step (n : Nat) : Nat := if n%2=0 then n/2 else (3*n+1)/2

def iterate (n : Nat) : Nat → Nat
  | 0 => n
  | k+1 => iterate (step n) k

theorem mixed_example_orbits :
    iterate 3039 12=4870 ∧ iterate 2279 10=4870 ∧
    iterate 231 10=496 := by decide

def oddCount (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => n%2 + oddCount (step n) k

theorem step_shift (x d : Nat) :
    step (x+2*d)=step x+(if x%2=0 then d else 3*d) := by
  by_cases h : x%2=0
  · have hp : (x+2*d)%2=0 := by omega
    simp only [step,h,hp,ite_true]
    omega
  · have hp : (x+2*d)%2≠0 := by omega
    simp only [step,h,hp,ite_false]
    omega

/-- Exact arbitrary-horizon shift: low k bits determine the k-step odd count,
    and discarded high bits shift the endpoint by the odd numerator. -/
theorem prefix_shift (k x q : Nat) :
    iterate (x+2^k*q) k=iterate x k+3^(oddCount x k)*q ∧
    oddCount (x+2^k*q) k=oddCount x k := by
  induction k generalizing x q with
  | zero => simp [iterate,oddCount]
  | succ k ih =>
    let c := if x%2=0 then 1 else 3
    have hpow : 2^(k+1)*q=2*(2^k*q) := by
      rw [Nat.pow_succ]
      ac_rfl
    have hp : (x+2^(k+1)*q)%2=x%2 := by rw [hpow]; omega
    have hs : step (x+2^(k+1)*q)=step x+2^k*(c*q) := by
      rw [hpow,step_shift]
      by_cases h : x%2=0
      · simp [h,c]
      · simp only [h,c,ite_false]
        ac_rfl
    have hc : 3^(x%2)=c := by
      by_cases h : x%2=0
      · simp [h,c]
      · have hx : x%2=1 := by omega
        simp [hx,c]
    obtain ⟨he,ho⟩ := ih (step x) (c*q)
    simp only [iterate,oddCount,hs,hp]
    rw [he,ho]
    constructor
    · rw [Nat.pow_add,hc]
      ac_rfl
    · rfl

/-- If a competing prefix's gain is at least the endpoint/start ratio,
    its positive additive correction forces a strictly smaller seed. -/
theorem endpoint_gain_smaller (A D C x n m : Nat)
    (hC : 0<C) (he : D*x=A*m+C) (hg : D*x≤A*n) :
    m<n := by
  by_cases h : m<n
  · exact h
  · have hnm : n≤m := by omega
    have hm := Nat.mul_le_mul_left A hnm
    omega

/-- For the all-odd inverse seed m=P*q-1, P=2^d with d≥1, the
    low and high blocks of m-1 separate exactly. -/
theorem inverse_weight_split (P q m : Nat)
    (hP : 2≤P) (hq : 0<q) (hm : m+1=P*q) :
    m-1=P*(q-1)+(P-2) := by
  have hq' : q=q-1+1 := by omega
  have ht : P*q=P*(q-1)+P := by
    calc
      P*q=P*(q-1+1) := congrArg (fun z => P*z) hq'
      _=P*(q-1)+P := by rw [Nat.mul_add,Nat.mul_one]
  omega

#print axioms step_shift
#print axioms prefix_shift
#print axioms endpoint_gain_smaller
#print axioms inverse_weight_split
#print axioms mixed_example_orbits
#print axioms canonical_lift_interval
#print axioms canonical_even_bound
#print axioms canonical_odd_bound
#print axioms canonical_step_bound
#print axioms canonical_residue_unique
#print axioms canonical_quotient
#print axioms cylinder_join
#print axioms value_append
#print axioms value_shift
#print axioms length_shift
#print axioms value_product
#print axioms length_product
#print axioms replacement_weight_witness
#print axioms mixed_example_alignment
end FDALiftWeight


namespace FDALexRank

/-- Abstract well-founded rank induction in the lexicographic pair (weight n,n). -/
theorem lex_rank_induction (weight : Nat → Nat) (P : Nat → Prop)
    (hs : ∀ n, (∀ m, weight m < weight n ∨
      (weight m=weight n ∧ m<n) → P m) → P n) : ∀ n, P n := by
  have hall : ∀ k n, weight n=k → P n := by
    intro k
    refine Nat.strongRecOn k ?_
    intro k ih n
    refine Nat.strongRecOn n ?_
    intro n jh hn
    apply hs n
    intro m hm
    rcases hm with hlt | ⟨heq,hlt⟩
    · exact ih (weight m) (by omega) m rfl
    · exact jh m hlt (heq.trans hn)
  intro n
  exact hall (weight n) n rfl

/-- Exact popcount of the low k bits, with no library popcount dependency. -/
def bits (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => n%2 + bits (n/2) k

theorem bits_zero (k : Nat) : bits 0 k=0 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [bits,ih]

/-- Concatenation of disjoint binary blocks gives exactly additive weight. -/
theorem bits_concat (k n q w : Nat) (hn : n<2^k) :
    bits (n+2^k*q) (k+w)=bits n k+bits q w := by
  induction k generalizing n q with
  | zero =>
    have hz : n=0 := by simp at hn; omega
    subst n
    simp [bits]
  | succ k ih =>
    have hp : 2^(k+1)*q=2*(2^k*q) := by
      rw [Nat.pow_succ]
      ac_rfl
    have hd : (n+2^(k+1)*q)/2=n/2+2^k*q := by rw [hp]; omega
    have hm : (n+2^(k+1)*q)%2=n%2 := by rw [hp]; omega
    have hn' : n/2<2^k := by rw [Nat.pow_succ] at hn; omega
    rw [show k+1+w=(k+w)+1 by omega]
    simp only [bits,hd,hm]
    rw [ih (n/2) q hn']
    omega

theorem bits_pad (k n w : Nat) (hn : n<2^k) :
    bits n (k+w)=bits n k := by
  simpa [bits_zero] using bits_concat k n 0 w hn

/-- Repeat a p-bit block A exactly k times. -/
def repeatBlock (p A : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => A+2^p*repeatBlock p A k

theorem repeat_weight (p A k : Nat) (hA : A<2^p) :
    bits (repeatBlock p A k) (p*k)=k*bits A p := by
  induction k with
  | zero => simp [repeatBlock,bits]
  | succ k ih =>
    rw [show p*(k+1)=p+p*k by rw [Nat.mul_succ]; omega]
    simp only [repeatBlock]
    rw [bits_concat p A (repeatBlock p A k) (p*k) hA,ih,Nat.succ_mul]
    omega

/-- If M*A+1=2^p, the repeated block is the exact geometric quotient. -/
theorem repeat_quotient (M p A k : Nat) (hA : M*A+1=2^p) :
    M*repeatBlock p A k+1=2^(p*k) := by
  induction k with
  | zero => simp [repeatBlock]
  | succ k ih =>
    calc
      M*repeatBlock p A (k+1)+1 = (M*A+1)+2^p*(M*repeatBlock p A k) := by
        simp only [repeatBlock,Nat.mul_add]
        ac_rfl
      _ = 2^p*(M*repeatBlock p A k+1) := by rw [hA,Nat.mul_add,Nat.mul_one]; omega
      _ = 2^p*2^(p*k) := by rw [ih]
      _ = 2^(p*(k+1)) := by rw [← Nat.pow_add,Nat.mul_succ]; congr 1; omega

/-- Nonzero block weight in its allotted width. -/
theorem bits_positive (k n : Nat) (hn : 0<n) (hbound : n<2^k) :
    0<bits n k := by
  induction k generalizing n with
  | zero => simp at hbound; omega
  | succ k ih =>
    by_cases hp : n%2=0
    · have hd : 0<n/2 := by omega
      have hb : n/2<2^k := by rw [Nat.pow_succ] at hbound; omega
      simpa [bits,hp] using ih (n/2) hd hb
    · have ho : n%2=1 := by omega
      simp only [bits,ho]
      omega

/-- Repetition forces at least one set bit per repeated nonzero block. -/
theorem repeat_weight_lower (p A k : Nat) (hA : A<2^p) (hpos : 0<A) :
    k≤bits (repeatBlock p A k) (p*k) := by
  rw [repeat_weight p A k hA]
  have hh : 1≤bits A p := bits_positive p A hpos hA
  simpa using Nat.mul_le_mul_left k hh

/-- A numerator with a remainder between 1 and M-1 cannot cross a
    leading-block boundary under a signed perturbation of magnitude < P.
    Encode the signed perturbation by E,F each < P. -/
theorem forced_high_block (M P k r q E F : Nat)
    (hM : 0<M) (hP : 0<P) (hr : 1≤r) (hrM : r<M)
    (hE : E<P) (hF : F<P)
    (h : M*q+E=P*(M*k+r)+F) : P*k≤q ∧ q<P*(k+1) := by
  have hl : P≤P*r := by simpa using Nat.mul_le_mul_left P hr
  have hu := Nat.mul_le_mul_left P (show r+1≤M by omega)
  rw [Nat.mul_add,Nat.mul_one] at hu
  have he : M*q+E=M*(P*k)+P*r+F := by
    rw [h,Nat.mul_add]
    ac_rfl
  have hm : M*(P*(k+1))=M*(P*k)+P*M := by
    rw [Nat.mul_succ,Nat.mul_add]
    ac_rfl
  have hq1 : M*(P*k)≤M*q := by omega
  have hq2 : M*q<M*(P*(k+1)) := by rw [hm]; omega
  constructor
  · by_cases hx : P*k≤q
    · exact hx
    · have ht := Nat.mul_lt_mul_of_pos_left (show q<P*k by omega) hM
      omega
  · by_cases hx : q<P*(k+1)
    · exact hx
    · have ht := Nat.mul_le_mul_left M (show P*(k+1)≤q by omega)
      omega

/-- The full-width leading block is uniquely identified by this interval. -/
theorem block_unique (P q k z e : Nat) (hP : 0<P) (he : e<P)
    (hq : q=P*z+e) (hl : P*k≤q) (hu : q<P*(k+1)) : z=k := by
  by_cases hz : z<k
  · have hm := Nat.mul_le_mul_left P (show z+1≤k by omega)
    rw [Nat.mul_succ] at hm
    omega
  · by_cases hk : k<z
    · have hm := Nat.mul_le_mul_left P (show k+1≤z by omega)
      omega
    · omega

/-- Alternate child's admissibility is determined by the current slack
    and the single threshold increment, before taking the parent step. -/
theorem alternate_slack (o th d w : Nat) (ho : th≤o) (hw : w≤1) :
    (th+d≤o+(1-w)) ↔ (d+w≤o-th+1) := by omega

theorem terminal_alternate (o th d w : Nat) (ho : th≤o)
    (hd : d≤1) (hw : w≤1) (hf : o+w<th+d) :
    w=0 ∧ th+d≤o+(1-w) := by omega

theorem repeated_third_block (k : Nat) :
    bits (repeatBlock 2 1 k) (2*k)=k := by
  simpa [bits] using repeat_weight 2 1 k (by decide)

/-- Infinite same-weight, strictly smaller-magnitude family at lift weight 11.
    The parameters are the two seeds minus one. The widths include all bits. -/
theorem rank_tie_family (L : Nat) :
    bits (56730+2^(22+L)) ((22+L)+1)=11 ∧
    bits (31910+2^(18+L)*9) ((18+L)+4)=11 ∧
    31910+2^(18+L)*9 < 56730+2^(22+L) := by
  have h22 : 56730<2^(22+L) := by
    have hp : 1≤2^L := Nat.pow_pos (by decide)
    rw [Nat.pow_add]
    have hh := Nat.mul_le_mul_left (2^22) hp
    omega
  have h18 : 31910<2^(18+L) := by
    have hp : 1≤2^L := Nat.pow_pos (by decide)
    rw [Nat.pow_add]
    have hh := Nat.mul_le_mul_left (2^18) hp
    omega
  have ht : 2^(22+L)=16*2^(18+L) := by
    rw [show 22+L=4+(18+L) by omega,Nat.pow_add]
  refine ⟨?_,?_,?_⟩
  · have he := bits_concat (22+L) 56730 1 1 h22
    rw [Nat.mul_one,bits_pad 22 56730 L (by decide)] at he
    simpa [bits] using he
  · rw [bits_concat (18+L) 31910 9 4 h18,
      bits_pad 18 31910 L (by decide)]
    decide
  · rw [ht]
    omega

theorem rank_tie_endpoint_alignment (q : Nat) :
    80777+729*(8192*q)=80777+81*(73728*q) := by omega

#print axioms rank_tie_family
#print axioms rank_tie_endpoint_alignment
#print axioms lex_rank_induction
#print axioms bits_zero
#print axioms bits_concat
#print axioms bits_pad
#print axioms repeat_weight
#print axioms repeat_quotient
#print axioms bits_positive
#print axioms repeat_weight_lower
#print axioms forced_high_block
#print axioms block_unique
#print axioms alternate_slack
#print axioms terminal_alternate
#print axioms repeated_third_block
end FDALexRank
