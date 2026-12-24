import Lean

/-!
# QIEU: finite-model mathematical certificates
These are exact discrete or symbolic reductions, not a verification of
the physical ontology, continuum limits, gravity, or biology.
-/
namespace QIEU

-- 01: computational basis configurations of n two-level factors.
def Config (n : Nat) := Fin n → Bool
def pairConfig {n m : Nat} (a : Config n) (b : Config m) : Config (n + m) :=
  fun i => if h : i.val < n then a ⟨i.val, h⟩ else b ⟨i.val - n, by omega⟩
theorem q01_left_restriction {n m : Nat} (a : Config n) (b : Config m)
    (i : Fin n) : pairConfig a b ⟨i.val, by omega⟩ = a i := by
  simp [pairConfig, i.isLt]
theorem q01_right_restriction {n m : Nat} (a : Config n) (b : Config m)
    (i : Fin m) : pairConfig a b ⟨n + i.val, by omega⟩ = b i := by
  simp [pairConfig]
  intro h
  omega

-- 02: exact light cone of a nearest-neighbor circuit, represented by paths.
inductive Reach : Nat → Int → Int → Prop
  | zero (x : Int) : Reach 0 x x
  | step {t : Nat} {x y z : Int} : Reach t x y →
      y - 1 ≤ z → z ≤ y + 1 → Reach (t+1) x z
theorem q02_light_cone {t : Nat} {x y : Int} (h : Reach t x y) :
    x - (t : Int) ≤ y ∧ y ≤ x + (t : Int) := by
  induction h with
  | zero x => simp
  | step h hlow hhigh ih => omega

-- 03: exact right-moving lattice shift.
def shift (f : Int → Int) : Int → Int := fun x => f (x-1)
def evolveShift : Nat → (Int → Int) → (Int → Int)
  | 0, f => f
  | n+1, f => shift (evolveShift n f)
theorem q03_traveling_wave (n : Nat) (f : Int → Int) (x : Int) :
    evolveShift n f x = f (x - (n : Int)) := by
  induction n generalizing x with
  | zero => simp [evolveShift]
  | succ n ih =>
    simp only [evolveShift, shift, ih]
    congr 1
    omega

-- 04: compact dark mode of a three-site star with equal hopping.
def star (v : Int × Int × Int) : Int × Int × Int :=
  (v.2.1 + v.2.2, v.1, v.1)
theorem q04_dark_mode (a : Int) : star (0,a,-a) = (0,0,0) := by
  simp [star]
  omega

-- 05: energy conserved for an energy-preserving local update.
def iterate {S : Type} (u : S → S) : Nat → S → S
  | 0, s => s
  | n+1, s => u (iterate u n s)
theorem q05_energy_conservation {S : Type} (u : S → S) (E : S → Int)
    (h : ∀ s, E (u s) = E s) (n : Nat) (s : S) :
    E (iterate u n s) = E s := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [iterate, h, ih]

-- 06: zero-total-momentum example; integer units c = 1.
def invariantMassSq (E p : Int) := E*E - p*p
theorem q06_counterpropagating (k : Int) :
    invariantMassSq (k+k) (k + -k) = (k+k)*(k+k) := by
  have h : k + -k = 0 := by omega
  simp [invariantMassSq, h]
theorem q06_single_null (k : Int) : invariantMassSq k k = 0 := by
  simp [invariantMassSq]

-- 07: exact charge sectors for a commuting observable on an abstract state.
theorem q07_sector_invariance {S : Type} (H Q : S → S)
    (comm : ∀ s, Q (H s) = H (Q s)) (s : S) (h : Q s = s) :
    Q (H s) = H s := by rw [comm, h]

-- 08: discrete wave equation in the massless right-moving sector.
def pulse (f : Int → Int) (t x : Int) := f (x-t)
theorem q08_discrete_wave (f : Int → Int) (t x : Int) :
    pulse f (t+1) x + pulse f (t-1) x =
    pulse f t (x-1) + pulse f t (x+1) := by
  unfold pulse
  have h1 : x - (t+1) = x-1-t := by omega
  have h2 : x - (t-1) = x+1-t := by omega
  rw [h1,h2]

-- 09: weighted shortest path construction: triangle inequality
-- for distances attained by admissible paths and closed under concatenation.
theorem q09_triangle {V : Type} (d : V → V → Nat)
    (Path : V → V → Nat → Prop)
    (attain : ∀ a b, Path a b (d a b))
    (least : ∀ a b k, Path a b k → d a b ≤ k)
    (concat : ∀ a b c k l, Path a b k → Path b c l → Path a c (k+l))
    (a b c : V) : d a c ≤ d a b + d b c :=
  least a c _ (concat a b c _ _ (attain a b) (attain b c))

-- 10: scale consistency of integer lattice distances.
theorem q10_scale (a b : Nat) (h : a ≤ b) :
    (2*b - 2*a) = 2*(b-a) := by omega

-- 11: discrete Lorentz-type transformation in null coordinates.
-- (u,v) -> (2u,v/2) on the sublattice where v is even.
theorem q11_null_invariant (u w : Int) :
    (2*u)*w = u*(2*w) := by
  grind

-- 12: combinatorial curvature deficit of an equilateral triangular star.
def deficit (degree : Nat) : Int := 6 - (degree : Int)
theorem q12_deficit_difference (d : Nat) :
    deficit (d+1) = deficit d - 1 := by
  simp [deficit]
  omega

-- 13: discrete Bianchi consistency: if geometric and source terms
-- agree and geometric divergence vanishes, source divergence vanishes.
theorem q13_conservation_constraint {T : Type} (div : T → Int)
    (G S : T) (fieldEq : G = S) (bianchi : div G = 0) :
    div S = 0 := by simpa [← fieldEq] using bianchi

-- 14: exact binary instrument on nonnegative integer weights.
def weight (p : Nat × Nat) := p.1 + p.2
theorem q14_measurement_partition (a b : Nat) :
    weight (a,0) + weight (0,b) = weight (a,b) := by simp [weight]

-- 15: observer rendering factors through the accessible record.
theorem q15_access_equivalence {S R X : Type} (access : S → R)
    (render : R → X) (a b : S) (h : access a = access b) :
    render (access a) = render (access b) := congrArg render h

-- 16: two correct observers of the same copied classical record agree.
theorem q16_record_consistency {R : Type} (r a b : R)
    (ha : a = r) (hb : b = r) : a = b := ha.trans hb.symm

-- 17: complete binary history tree has twice the leaves at each step.
def leaves : Nat → Nat
  | 0 => 1
  | n+1 => 2 * leaves n
theorem q17_branch_count (n : Nat) : leaves n = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [leaves, ih, Nat.pow_succ, Nat.mul_comm]

-- 18: abstraction followed by refinement preserves coarse variables.
theorem q18_coarse_idempotence {F C : Type} (coarse : F → C)
    (refine : C → F) (h : ∀ c, coarse (refine c) = c) (x : F) :
    refine (coarse (refine (coarse x))) = refine (coarse x) := by
  rw [h]

-- 19: population accounting in a minimal reaction model.
theorem q19_reaction_conservation (a b k : Nat) (h : k ≤ a) :
    (a-k) + (b+k) = a+b := by omega

-- 20: genetically distinct configurations may have equal rendered output.
def sensor (genome : Bool × Bool) : Bool := genome.1
theorem q20_noninjective_sensor :
    (false,false) ≠ (false,true) ∧
      sensor (false,false) = sensor (false,true) := by decide

-- 21: independent binary registers: dense basis size doubling.
theorem q21_dense_size (n : Nat) : 2^(n+1) = 2^n + 2^n := by
  rw [Nat.pow_succ]
  omega

-- 22: if predictions agree pointwise, no one-event discriminator differs.
theorem q22_observational_equivalence {Experiment Outcome Weight : Type}
    (p q : Experiment → Outcome → Weight)
    (same : ∀ e o, p e o = q e o) :
    ¬ ∃ e o, p e o ≠ q e o := by
  intro h
  obtain ⟨e,o,hn⟩ := h
  exact hn (same e o)

-- Additional exact amplitude and measurement certificates.
-- Real integer numerators, with normalization denominators kept separate.
theorem q01_bell_not_product (a b c d : Int)
    (h00 : a*c = 1) (h01 : a*d = 0) (h10 : b*c = 0)
    (h11 : b*d = 1) : False := by
  have h : (a*c)*(b*d) = (a*d)*(b*c) := by grind
  rw [h00,h01,h10,h11] at h
  omega

theorem q02_hadamard_norm (a b : Int) :
    (a+b)*(a+b) + (a-b)*(a-b) = 2*(a*a+b*b) := by grind

theorem q02_hadamard_twice (a b : Int) :
    (a+b + (a-b), a+b - (a-b)) = (2*a,2*b) := by
  congr 1 <;> omega

-- Interference: coherent plus/minus input with common denominator sqrt(2).
theorem q14_interference :
    (1+1 : Int)^2 = 4 ∧ (1-1 : Int)^2 = 0 := by decide

-- A three-dimensional cone is not required to see an actual integer
-- Lorentz boost with rational coefficients 5/3 and 4/3.
theorem q11_boost_scaled (E p : Int) :
    (5*E-4*p)^2 - (5*p-4*E)^2 = 9*(E^2-p^2) := by grind

end QIEU
