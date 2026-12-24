import Lean

/-! Exact integer complex numerators with common denominators kept explicit.
    No physical continuum or quantum-gravity claim is assumed. -/
namespace QIEUAdvanced

structure CInt where
  re : Int
  im : Int
  deriving DecidableEq, Repr

def add (a b : CInt) : CInt := ⟨a.re+b.re,a.im+b.im⟩
def neg (a : CInt) : CInt := ⟨-a.re,-a.im⟩
def sub (a b : CInt) : CInt := add a (neg b)
def mul (a b : CInt) : CInt :=
  ⟨a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re⟩
def conj (a : CInt) : CInt := ⟨a.re,-a.im⟩
def normSq (a : CInt) : Int := a.re*a.re+a.im*a.im
def z : CInt := ⟨0,0⟩
def one : CInt := ⟨1,0⟩
def ii : CInt := ⟨0,1⟩
def scale (k : Int) (a : CInt) : CInt := ⟨k*a.re,k*a.im⟩

theorem normSq_nonnegative (a : CInt) : 0 ≤ normSq a := by
  unfold normSq
  have h1 : 0 ≤ a.re*a.re := by simpa [Int.pow_succ] using Int.sq_nonneg a.re
  have h2 : 0 ≤ a.im*a.im := by simpa [Int.pow_succ] using Int.sq_nonneg a.im
  omega

theorem complex_norm_product (a b : CInt) :
    normSq (mul a b) = normSq a * normSq b := by
  simp [normSq,mul]
  grind

theorem conjugation_norm (a : CInt) : normSq (conj a) = normSq a := by
  simp [normSq,conj]
  grind

theorem unit_phase_norm (a : CInt) : normSq (mul ii a) = normSq a := by
  rw [complex_norm_product]
  simp [normSq,ii]

theorem parallelogram (a b : CInt) :
    normSq (add a b) + normSq (sub a b) = 2*(normSq a + normSq b) := by
  simp [normSq,add,sub,neg]
  grind

theorem complex_mul_comm (a b : CInt) : mul a b = mul b a := by
  cases a; cases b
  simp [mul]
  constructor <;> grind

theorem determinant_product_zero (a b c d : CInt) :
    mul (mul a c) (mul b d) = mul (mul a d) (mul b c) := by
  cases a; cases b; cases c; cases d
  simp [mul]
  constructor <;> grind

-- Entanglement certificate: complex integer products, not just real products.
theorem bell_nonproduct (a b c d : CInt)
    (h00 : mul a c = one) (h01 : mul a d = z)
    (h10 : mul b c = z) (h11 : mul b d = one) : False := by
  have h := determinant_product_zero a b c d
  rw [h00,h01,h10,h11] at h
  contradiction

structure Qubit where
  a : CInt
  b : CInt
  deriving DecidableEq, Repr

def qnorm (q : Qubit) := normSq q.a + normSq q.b
def had (q : Qubit) : Qubit := ⟨add q.a q.b,sub q.a q.b⟩
def pauliX (q : Qubit) : Qubit := ⟨q.b,q.a⟩
def pauliZ (q : Qubit) : Qubit := ⟨q.a,neg q.b⟩
def phaseS (q : Qubit) : Qubit := ⟨q.a,mul ii q.b⟩

theorem hadamard_scaled_unitarity (q : Qubit) : qnorm (had q) = 2*qnorm q :=
  parallelogram q.a q.b

theorem hadamard_square (q : Qubit) : had (had q) = ⟨scale 2 q.a,scale 2 q.b⟩ := by
  cases q with
  | mk a b =>
    cases a; cases b
    simp [had,add,sub,neg,scale]
    constructor <;> constructor <;> omega

theorem x_unitarity (q : Qubit) : qnorm (pauliX q) = qnorm q := by
  simp [qnorm,pauliX]; omega

theorem z_unitarity (q : Qubit) : qnorm (pauliZ q) = qnorm q := by
  simp [qnorm,pauliZ,normSq,neg]; grind

theorem s_unitarity (q : Qubit) : qnorm (phaseS q) = qnorm q := by
  simp [qnorm,phaseS,unit_phase_norm]

structure TwoQ where
  a00 : CInt
  a01 : CInt
  a10 : CInt
  a11 : CInt
  deriving DecidableEq, Repr

def tensor (q r : Qubit) : TwoQ :=
  ⟨mul q.a r.a,mul q.a r.b,mul q.b r.a,mul q.b r.b⟩
def total (s : TwoQ) : Int :=
  normSq s.a00 + normSq s.a01 + normSq s.a10 + normSq s.a11
def margA0 (s : TwoQ) : Int := normSq s.a00+normSq s.a01
def margA1 (s : TwoQ) : Int := normSq s.a10+normSq s.a11
def margB0 (s : TwoQ) : Int := normSq s.a00+normSq s.a10
def margB1 (s : TwoQ) : Int := normSq s.a01+normSq s.a11
def xB (s : TwoQ) : TwoQ := ⟨s.a01,s.a00,s.a11,s.a10⟩
def hB (s : TwoQ) : TwoQ :=
  ⟨add s.a00 s.a01,sub s.a00 s.a01,add s.a10 s.a11,sub s.a10 s.a11⟩
def cnot (s : TwoQ) : TwoQ := ⟨s.a00,s.a01,s.a11,s.a10⟩
def bell : TwoQ := ⟨one,z,z,one⟩

theorem tensor_norm (q r : Qubit) : total (tensor q r) = qnorm q*qnorm r := by
  simp [total,tensor,qnorm,complex_norm_product]
  grind

theorem cnot_norm (s : TwoQ) : total (cnot s) = total s := by
  simp [total,cnot]; omega

theorem cnot_involution (s : TwoQ) : cnot (cnot s) = s := by cases s; rfl

theorem bell_preparation :
    cnot (tensor (had ⟨one,z⟩) ⟨one,z⟩) = bell := by decide

theorem bell_equal_outcomes : margA0 bell = 1 ∧ margA1 bell = 1 ∧
    margB0 bell = 1 ∧ margB1 bell = 1 ∧ total bell = 2 := by decide

theorem marginal_partition (s : TwoQ) : margA0 s + margA1 s = total s := by
  unfold margA0 margA1 total
  omega

-- Bob's local Pauli X cannot modify Alice's computational-basis probabilities.
theorem xB_no_signal (s : TwoQ) :
    margA0 (xB s) = margA0 s ∧ margA1 (xB s) = margA1 s := by
  simp [margA0,margA1,xB]; omega

-- Hadamard uses denominator sqrt(2), so compare numerator weights.
theorem hB_no_signal (s : TwoQ) :
    margA0 (hB s) = 2*margA0 s ∧ margA1 (hB s) = 2*margA1 s := by
  exact ⟨parallelogram s.a00 s.a01,parallelogram s.a10 s.a11⟩

theorem hB_total (s : TwoQ) : total (hB s) = 2*total s := by
  have p := marginal_partition (hB s)
  have q := marginal_partition s
  have r := hB_no_signal s
  omega

-- Classical local deterministic CHSH bound, with the absolute bound.
def sign (b : Bool) : Int := if b then 1 else -1
def chsh (a0 a1 b0 b1 : Bool) : Int :=
  sign a0*sign b0 + sign a0*sign b1 + sign a1*sign b0 - sign a1*sign b1

theorem local_chsh_bound (a0 a1 b0 b1 : Bool) :
    -2 ≤ chsh a0 a1 b0 b1 ∧ chsh a0 a1 b0 b1 ≤ 2 := by
  cases a0 <;> cases a1 <;> cases b0 <;> cases b1 <;> decide

-- A rational-axis Bell-pair witness: B0=(3Z+4X)/5, B1=(3Z-4X)/5.
-- Correlators for |Phi+> are 3/5, 3/5, 4/5, -4/5.
theorem rational_axis_normalization : (3:Int)^2 + 4^2 = 5^2 := by decide
theorem rational_chsh_violation : (3:Int)+3+4-(-4) > 2*5 := by decide

-- Exact wave dispersion algebra for two anticommuting matrices.
-- H = [[m,p],[p,-m]], so H^2=(m^2+p^2)I.
def dirac (m p : Int) (a b : Int) : Int × Int := (m*a+p*b,p*a-m*b)
theorem dirac_square (m p a b : Int) :
    dirac m p (dirac m p a b).1 (dirac m p a b).2 =
      ((m*m+p*p)*a,(m*m+p*p)*b) := by
  simp [dirac]
  constructor <;> grind

-- Compact mode after changing unequal couplings, provided equal leaf energies.
def weightedStar (j k : Int) (c a b : Int) : Int × Int × Int :=
  (j*a+k*b,j*c,k*c)
theorem weighted_dark_mode (j k : Int) :
    weightedStar j k 0 k (-j) = (0,0,0) := by
  simp [weightedStar]; grind

-- Integrated angle deficit on closed triangulations, in units pi/3.
theorem triangulated_gauss_bonnet (V E F D : Int)
    (incidence : D = 3*F) (closed : 3*F = 2*E) :
    6*V-D = 6*(V-E+F) := by omega

-- Source conservation for a discrete antisymmetric flux.
theorem flux_cancel (j01 j10 j12 j21 j20 j02 : Int)
    (h01 : j01 = -j10) (h12 : j12 = -j21) (h20 : j20 = -j02) :
    (j01+j02)+(j10+j12)+(j20+j21)=0 := by omega

-- Unnormalized branching weights: sum of all descendants is (a+b)^n.
def weightedLeaves (a b : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => a*weightedLeaves a b n + b*weightedLeaves a b n
theorem branching_weight_total (a b n : Nat) :
    weightedLeaves a b n = (a+b)^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [weightedLeaves,ih,Nat.pow_succ]
    grind

-- Repeated independent experiments: products of likelihood weights.
def likelihood {O : Type} (p : O → Nat) : List O → Nat
  | [] => 1
  | x::xs => p x*likelihood p xs
theorem repeated_observational_equivalence {O : Type} (p q : O → Nat)
    (h : ∀ x, p x = q x) (xs : List O) :
    likelihood p xs = likelihood q xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [likelihood,h x,ih]


-- Reduced density matrix entries are integer numerators with a shared
-- positive denominator equal to total amplitude weight.
def coherenceA (s : TwoQ) : CInt :=
  add (mul s.a00 (conj s.a10)) (mul s.a01 (conj s.a11))
theorem hB_coherence (s : TwoQ) :
    coherenceA (hB s) = scale 2 (coherenceA s) := by
  cases s with
  | mk a b c d =>
    cases a; cases b; cases c; cases d
    simp [coherenceA,hB,add,sub,neg,mul,conj,scale]
    constructor <;> grind

theorem xB_coherence (s : TwoQ) :
    coherenceA (xB s) = coherenceA s := by
  cases s
  simp [coherenceA,xB,add]
  constructor <;> grind

-- Arbitrary rational real rotation, numerator matrix [[u,v],[-v,u]].
def rotate (u v : Int) (q : Qubit) : Qubit :=
  ⟨add (scale u q.a) (scale v q.b),
    sub (scale u q.b) (scale v q.a)⟩

theorem rotate_norm (u v : Int) (q : Qubit) :
    qnorm (rotate u v q) = (u*u+v*v)*qnorm q := by
  simp [qnorm,rotate,normSq,add,sub,scale,neg]
  grind

-- Bell-state correlation numerators in the X,Z plane.
def xA (s : TwoQ) : TwoQ := ⟨s.a10,s.a11,s.a00,s.a01⟩
def zA (s : TwoQ) : TwoQ := ⟨s.a00,s.a01,neg s.a10,neg s.a11⟩
def zB (s : TwoQ) : TwoQ := ⟨s.a00,neg s.a01,s.a10,neg s.a11⟩
def innerRe (s t : TwoQ) : Int :=
  (mul (conj s.a00) t.a00).re + (mul (conj s.a01) t.a01).re +
  (mul (conj s.a10) t.a10).re + (mul (conj s.a11) t.a11).re

theorem bell_correlations :
    innerRe bell (zA (zB bell)) = 2 ∧
    innerRe bell (xA (xB bell)) = 2 ∧
    innerRe bell (zA (xB bell)) = 0 ∧
    innerRe bell (xA (zB bell)) = 0 := by decide

-- The four numerators with common denominator 5*total(bell)=10.
def corrZ (u v : Int) : Int :=
  u*innerRe bell (zA (zB bell)) + v*innerRe bell (zA (xB bell))
def corrX (u v : Int) : Int :=
  u*innerRe bell (xA (zB bell)) + v*innerRe bell (xA (xB bell))

theorem bell_chsh_exact :
    corrZ 3 4 + corrZ 3 (-4) + corrX 3 4 - corrX 3 (-4) = 28 := by decide

theorem bell_chsh_exceeds_local :
    corrZ 3 4 + corrZ 3 (-4) + corrX 3 4 - corrX 3 (-4) > 2*(5*total bell) := by decide


-- Nonnegative weighted mixtures of local strategies also obey CHSH.
structure LocalStrategy where
  a0 : Bool
  a1 : Bool
  b0 : Bool
  b1 : Bool
  weight : Nat

def strategySum : List LocalStrategy → Int
  | [] => 0
  | s::ss => (s.weight : Int)*chsh s.a0 s.a1 s.b0 s.b1 + strategySum ss
def weightSum : List LocalStrategy → Int
  | [] => 0
  | s::ss => (s.weight : Int) + weightSum ss

theorem mixture_chsh_bound (ss : List LocalStrategy) :
    -2*weightSum ss ≤ strategySum ss ∧ strategySum ss ≤ 2*weightSum ss := by
  induction ss with
  | nil => decide
  | cons s ss ih =>
    have hw : 0 ≤ (s.weight : Int) := by omega
    have hb := local_chsh_bound s.a0 s.a1 s.b0 s.b1
    have hl := Int.mul_le_mul_of_nonneg_left hb.1 hw
    have hu := Int.mul_le_mul_of_nonneg_left hb.2 hw
    simp only [weightSum,strategySum]
    grind

-- A two-component local quantum walk, exact complex numerators.
-- Rotate at each site; then shift opposite components one site.
def walk (u v : Int) (f : Int → Qubit) (x : Int) : Qubit :=
  ⟨(rotate u v (f (x-1))).a,(rotate u v (f (x+1))).b⟩
def zeroQ : Qubit := ⟨z,z⟩
theorem rotate_zero (u v : Int) : rotate u v zeroQ = zeroQ := by
  simp [rotate,zeroQ,z,add,sub,neg,scale]

def supported (f : Int → Qubit) (r : Nat) : Prop :=
  ∀ x, x < -(r : Int) ∨ (r : Int) < x → f x = zeroQ

theorem walk_support (u v : Int) (f : Int → Qubit) (r : Nat)
    (h : supported f r) : supported (walk u v f) (r+1) := by
  intro x hx
  have h1 : x-1 < -(r : Int) ∨ (r : Int) < x-1 := by omega
  have h2 : x+1 < -(r : Int) ∨ (r : Int) < x+1 := by omega
  unfold walk
  rw [h _ h1,h _ h2,rotate_zero]

def walkN (u v : Int) : Nat → (Int → Qubit) → (Int → Qubit)
  | 0, f => f
  | n+1, f => walk u v (walkN u v n f)

theorem walkN_support (u v : Int) (f : Int → Qubit) (r n : Nat)
    (h : supported f r) : supported (walkN u v n f) (r+n) := by
  induction n with
  | zero => simpa [walkN] using h
  | succ n ih =>
    rw [Nat.add_succ]
    exact walk_support u v (walkN u v n f) (r+n) ih

end QIEUAdvanced
