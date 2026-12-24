# QIEU: Advanced Mathematical Foundations

## Supplement I - Exact quantum amplitudes, Bell correlations, causal quantum walks and discrete geometry

**Ilakkuvaselvi Manoharan (Ilak)**  
LemmaPilot research program | December 2026

This supplement extends the first QIEU manuscript without replacing it. It provides 41 new compiler-verified Lean theorem declarations. Together with the original 29 theorems, this gives 70 declarations across the two independent source files.

## Abstract

The first QIEU manuscript proposed that interacting quantum information could underlie emergent energy, matter, geometry, measurement and biological information processing. Its initial certificates intentionally used restricted finite models. This work strengthens those foundations using exact complex integer amplitudes, explicitly normalized gate operators, two-qubit tensor products, reduced density matrix entries, Bell correlations, rational local quantum walks, a two-component Dirac-like algebra, weighted dark modes, combinatorial curvature and conservation identities. In particular, the finite quantum model realizes a CHSH value of 14/5, exceeding the local classical bound of 2, while selected operations on one subsystem preserve the complete reduced state of the other. The results show that the proposed research model can incorporate several indispensable features of conventional quantum mechanics. They do not provide an independent derivation of the laws of quantum mechanics, an emergent spacetime, a multiverse or biological branch selection. The purpose is to make progress on mathematical proof obligations while maintaining a clear separation between verified facts, conditional analytical derivations and open physical hypotheses.

## 1. Exact complex amplitudes (QIEU-01)

### Definition 1: Complex integer numerator

A complex integer is a pair (a,b) of integers interpreted as a+ib. Addition is componentwise, multiplication is (ac−bd,ad+bc), conjugation sends (a,b) to (a,−b), and the squared norm is N(a,b)=a²+b². The formal type CInt uses these operations directly. These are not all complex numbers; they give an exact algebra of numerators. A nonzero finite vector with total squared norm D represents the normalized state obtained by dividing every amplitude by √D. This allows rational relative amplitudes and exact calculation of Born probabilities through ratios of integer weights. A normalized complex vector can be approximated by such representations, but a density or approximation theorem has not yet been formalized.

### Theorem 1. Norm factorization and phase invariance

For a,b in the complex integer algebra, N(ab)=N(a)N(b). Expanding,
$$ (ac−bd)²+(ad+bc)²=(a²+b²)(c²+d²). $$
The mixed terms cancel. Conjugation preserves the squared norm because replacing b with −b does not change b². Multiplication by i also preserves the norm because N(i)=1. For A and B, N(A+B)+N(A−B)=2[N(A)+N(B)]. The latter is the parallelogram identity and supplies the gate-normalization proof below.

**Checked in Lean:** normSq_nonnegative, complex_norm_product, conjugation_norm, unit_phase_norm, parallelogram and complex_mul_comm.

### Theorem 2. Nonfactorization of Bell amplitudes

For a product state with complex numerator vectors (a,b) and (c,d), the amplitudes are (ac,ad,bc,bd). Commutativity of multiplication gives (ac)(bd)=(ad)(bc). The Bell numerator (1,0,0,1) violates this determinant identity. Therefore no complex integer product numerator gives this vector. The same polynomial contradiction works over the complex field for the normalized Bell vector: its determinant is 1/2. The formal certificate is explicitly restricted to the integer complex algebra and does not by itself quantify over arbitrary complex Hilbert spaces.

**Checked in Lean:** determinant_product_zero and bell_nonproduct.

**Research obligation:** Extend to general finite-dimensional complex vector spaces, characterize Schmidt rank, prove the Schmidt decomposition and formalize von Neumann entropy. A state-space algebra is necessary for the QIEU graph, but it does not establish the ontology of physical qubits.

## 2. Quantum gates with exact normalization (QIEU-02)

### Definition 2: One-qubit state and scaled gates

A Qubit contains two CInt numerators A,B. Its weight is D=N(A)+N(B). The Hadamard numerator gate sends (A,B) to (A+B,A−B); the physical gate includes a factor 1/√2. Pauli X swaps A and B, Pauli Z flips the sign of B, and phase S multiplies B by i.

### Theorem 3. Gate normalization

The unnormalized Hadamard doubles weight, by the parallelogram identity. After including its 1/√2 denominator the normalized probability remains one. Applying it twice sends (A,B) to (2A,2B); the two factors 1/√2 cancel that scale, giving the identity. X, Z and S preserve weight directly. For an integer rotation matrix with rows (u,v) and (−v,u), the weight of the result is (u²+v²)D. Dividing amplitudes by √(u²+v²) makes it an orthogonal, hence unitary on complex amplitudes, gate when the denominator is nonzero. The 3-4-5 choice makes both coefficients rational.

**Checked in Lean:** hadamard_scaled_unitarity, hadamard_square, x_unitarity, z_unitarity, s_unitarity and rotate_norm.

The norm preservation identity checks the input vectors, not merely a selected eigenstate. Full complex finite-dimensional linearity and unitarity as a property of matrix adjoints are still separate formalization objectives. The positivity of the norm is now checked for all CInt amplitudes, not assumed.

## 3. Bipartite systems, entanglement preparation and records (QIEU-01, 07, 14)

### Definition 3: Tensor encoding

A TwoQ state stores amplitudes (s00,s01,s10,s11). The tensor of two Qubit records is the four pairwise products. CNOT swaps the last two components and leaves the first two unchanged.

### Theorem 4. Tensor norm and Bell preparation

The weight of a tensor product is D_A D_B. Proof: use multiplicativity of N for each product, sum the four products of real weights, and factor the two sums. CNOT preserves the total because it permutes amplitudes, and CNOT squared is the identity. Initializing two |0⟩ numerators, applying a Hadamard to the first, taking the tensor and applying CNOT gives (1,0,0,1). Its denominator squared is 2. Both single-qubit computational-basis marginal weights are (1,1), so both local outcomes have probability 1/2.

In this state joint measurement in the computational basis gives 00 or 11, each with probability 1/2. The two other outcomes have zero probability. This correlation is a property of a composite state, not evidence that one observer can choose the other's measurement result. The two-qubit gate model supplies a concrete starting point for studying correlated records rather than assuming that separate observers render unrelated worlds.

**Checked in Lean:** tensor_norm, cnot_norm, cnot_involution, bell_preparation, bell_equal_outcomes and marginal_partition. The fixed Bell preparation uses exact decidable equality.

## 4. Observer access and no-signalling (QIEU-14, 15, 16)

### Definition 4: Reduced density matrix

Write the global vector as a 2×2 coefficient matrix M with Alice indexing rows and Bob indexing columns. The reduced state on Alice is ρ_A=MM†/D, where D is the total squared norm. Its diagonal entries are the row weights divided by D. The upper off-diagonal entry is (s00 conjugate(s10)+s01 conjugate(s11))/D. The lower entry is its conjugate. In the code coherenceA stores the upper numerator.

### Theorem 5. Local gates do not change Alice's state

An X gate on Bob swaps the columns of M. Both row norms and their cross-product remain unchanged. A scaled Hadamard on Bob sends each row (a,b) to (a+b,a−b). Both row weights double, and the cross-product also doubles:
$$ (a+b)conj(c+d)+(a−b)conj(c−d)=2[a conj(c)+b conj(d)]. $$
The total D doubles as well, so every reduced-state entry is unchanged once divided by the common denominator. Because every local measurement probability is determined by this reduced density matrix, Alice cannot distinguish whether Bob applied these operations. The result extends analytically to any unitary on Bob by invariance of the partial trace. More generally a local trace-preserving quantum channel preserves the other subsystem's reduced state; the full channel theorem is not part of this Lean file.

**Checked in Lean:** xB_no_signal, hB_no_signal, hB_total, hB_coherence and xB_coherence.

**Consequence for the proposed rendering concept.** QIEU must distinguish the actual joint quantum correlations from an observer's accessible subsystem. A renderer implemented by a local physical operation cannot arbitrarily manipulate remote outcomes. The fact that observers may access different information does not permit communication through an inaccessible quantum branch. This is a concrete restriction on any proposed new physical rendering law.

A measurement may condition an observer's description after learning an outcome; this postselection is not the same as changing an unconditional remote marginal. A future formal model should explicitly separate conditioning, communication, local instruments and unconditioned outcomes.

## 5. Bell inequality: a nonclassical constraint (QIEU-01, 14, 16, 22)

The first manuscript's binary outcomes and history trees could be interpreted purely classically. A credible quantum-information model needs an example exhibiting correlations beyond a joint classical local deterministic assignment. CHSH provides this test [1,2].

### Theorem 6. Bound for local deterministic assignments and mixtures

Let A0,A1,B0,B1 each take the value +1 or −1. The deterministic CHSH expression is S=A0B0+A0B1+A1B0−A1B1. Factor it as A0(B0+B1)+A1(B0−B1). Exactly one of the two parenthesized terms vanishes and the other equals ±2. Hence −2≤S≤2. For any nonnegative mixture of local assignments with weights w_j and positive total W, multiplying each bound by w_j and summing gives −2W≤Σ w_j S_j≤2W. Dividing by W gives the same normalized bound.

Lean checks all 16 assignments by ordinary decidable proof and proves the finite mixture bound by induction, using order-preserving multiplication by nonnegative weights. The mixture proof is stronger than testing individual assignments and remains exact for integer weights; rational mixtures can be scaled to integer weights.

### Theorem 7. Exact rational quantum violation

Take |Φ+⟩=(|00⟩+|11⟩)/√2 and choose Alice's two observables Z and X. Choose Bob's B0=(3Z+4X)/5 and B1=(3Z−4X)/5. They have eigenvalues ±1 because X²=Z²=I, XZ+ZX=0 and 3²+4²=5². In the Bell state the expectation values of Z⊗Z and X⊗X are both 1, while those of Z⊗X and X⊗Z are zero. The four CHSH correlations are therefore 3/5, 3/5, 4/5 and −4/5.

$$ S=3/5+3/5+4/5−(−4/5)=14/5=2.8>2. $$

This exceeds the classical local bound by 0.8, without using floating-point approximations. The formal implementation explicitly computes Bell-state correlation numerators with Pauli actions and a real inner product. The numerator sum is 28 and the shared denominator is 10. The formal proof of the bound and the formal computation of the quantum witness are separate declarations.

**Checked in Lean:** local_chsh_bound, mixture_chsh_bound, rational_axis_normalization, rational_chsh_violation, bell_correlations, bell_chsh_exact and bell_chsh_exceeds_local.

The particular witness is not the maximal quantum violation of 2√2, and there is no need to approximate irrational coefficients to demonstrate a violation. The result does not experimentally confirm QIEU. It is a conventional quantum benchmark that rules out local hidden-variable models satisfying the relevant Bell assumptions. It does not rule out every deterministic theory, establish a multiverse, or enable superluminal communication.

## 6. Local quantum walk: a stronger propagation model (QIEU-02, 03, 08, 11)

### Definition 5: Two-component walk

At position x∈ℤ, let f(x)=(a(x),b(x)) be a complex two-component numerator. Apply the rotation with parameters u,v to each site, then move the first component right one site and the second left one site. Formally:
$$ f′(x)=[u a(x−1)+v b(x−1),−v a(x+1)+u b(x+1)]. $$
For u=3,v=4 divide the amplitudes by 5 at each step. The rotation preserves normalized weight and the conditional shift is a permutation of component positions; for finite-support functions the global sum of squared norms is preserved. The latter finite-sum statement is supplied here analytically, not as a Lean finite-sum theorem.

### Theorem 8. Exact causal support

If f(x)=0 for |x|>r, then f′(x)=0 for |x|>r+1. Proof: a site outside the expanded interval can only receive amplitudes from x−1,x+1, both outside the original interval. Rotation of the zero vector is zero. Induction shows that after n steps all nonzero amplitudes lie within |x|≤r+n.

**Checked in Lean:** rotate_zero, walk_support and walkN_support. Unlike the preceding paper's purely combinatorial path bound, this theorem directly refers to complex amplitude evolution. It applies even when different paths interfere and cancel.

### Exact numerical experiment

The accompanying Python experiment starts with a localized unit first-component amplitude at position zero, sets u=3,v=4 and evolves for 20 steps. Integer numerators are retained, so the normalization denominator squared is 25ⁿ. Assertions verify the total weight equals 25ⁿ and every occupied position lies between −n and n at all 21 sampled steps. Selected output follows.

```
 t  occupied  norm   extent     P(return)
 0      1      1     [0,0]      1
 1      2      1     [-1,1]     0
 2      3      1     [-2,2]     16/25
 5      6      1     [-5,5]     0
10     11      1     [-10,10]  293388837904/3814697265625
20     21      1     [-20,20]  14798224174493712913966096/
                               363797880709171295166015625
```

The odd-time return probability vanishes because every step changes parity of position. The even-time return exhibits interference. The experiment is an exact software test of the stated walk, not experimental evidence about the physical universe. The discreteness and fixed grid remain model assumptions.

## 7. Localized excitation and mass-like dispersion (QIEU-04, 06, 07, 08)

### Theorem 9. Weighted compact dark mode

The first paper used a star with equal hopping to exhibit destructive interference. Allow two real integer couplings j,k from the center to the leaves. The adjacency-like map is (c,a,b)↦(ja+kb,jc,kc). The mode (0,k,−j) has zero eigenvalue: jk−kj=0 and the leaves receive zero. It is nonzero when the couplings are not both zero. If both leaf on-site energies are equal to ε, the same mode has eigenvalue ε even when the center has a different on-site energy. This last extension follows analytically by adding the diagonal term. Arbitrary unequal leaf energies need not preserve this mode.

**Checked in Lean:** weighted_dark_mode, generalizing the equal-coupling proof.

### Theorem 10. Dirac-like squared energy operator

Define a two-component Hamiltonian H=[[m,p],[p,−m]] in units c=1. Multiplication gives H²=(m²+p²)I. Therefore an eigenstate with energy E satisfies E²=m²+p², provided the eigenstate is nonzero. This recovers the algebraic structure of a free massive relativistic dispersion when a suitable continuum momentum and units are supplied. The present model takes m and p as parameters; it does not derive an invariant mass from a fundamental qubit graph.

**Checked in Lean:** dirac_square for all integer m,p and vector components.

**Research obligation:** Construct a single local Hamiltonian whose excitation spectrum produces an effective m rather than inserting m into the operator. Derive a controlled continuum limit with a common limiting speed. The dark-mode example and the Dirac identity illustrate separate mathematical mechanisms; neither demonstrates Standard Model particle emergence.

## 8. Curvature and flux conservation (QIEU-09, 10, 12, 13)

### Theorem 11. Integrated combinatorial curvature

For a closed equilateral triangulation let V,E,F be vertex, edge and face counts; D the sum of vertex incidence degrees. A triangular face has three vertices, so D=3F. Every edge borders exactly two faces, so 3F=2E. In units π/3 the total angle deficit equals 6V−D. Substitution gives
$$ 6V−D=6(V−E+F)=6χ. $$
Multiplication by π/3 yields 2πχ. This global constraint supplements the previous local deficit identity. A change in curvature at one place must respect the total prescribed by topology in such a closed two-dimensional setting.

**Checked in Lean:** triangulated_gauss_bonnet under the two incidence hypotheses. The actual extraction of incidence counts from a formal triangulation is not yet encoded. This is not a proof of four-dimensional general relativity.

### Theorem 12. Discrete flux cancellation

For a triangle, assign oriented fluxes j01,j10,j12,j21,j20,j02 with j_ab=−j_ba. Summing the net outgoing flux over vertices gives zero by pairwise cancellation. This illustrates a conservation constraint relevant to graph dynamics. The general divergence theorem follows from grouping every oppositely oriented pair; the Lean implementation proves the exact triangle instance.

**Checked in Lean:** flux_cancel.

Extend the graph formalization by defining incidence matrices, arbitrary finite orientations, graph divergence and a time-dependent continuity equation. A gravitational model needs an independent geometry update and stress-energy source that respect these constraints. Conservation alone is insufficient to derive Einstein's field equations.

## 9. Branching probabilities and repeated discrimination (QIEU-17, 22)

### Theorem 13. Weighted binary branching

Let each node have two outgoing weights a and b, with nonnegative integer values. Define W(0)=1 and W(n+1)=aW(n)+bW(n). Then W(n)=(a+b)ⁿ by induction. For a+b>0, dividing each branch weight by (a+b)ⁿ normalizes all depth-n leaves. In the case a=b=1 this reproduces the binary branch count. For unequal weights the tree still has 2ⁿ formal histories but their probabilities differ. This is a history-weight accounting result, not a proof that the number of physical worlds grows exponentially.

**Checked in Lean:** branching_weight_total. General noncommuting quantum measurements may interfere and require a decoherence criterion before histories can be assigned classical probabilities.

### Theorem 14. Repeated observational equivalence

For a list of outcomes, define the likelihood weight as the product of individual weights. If models p,q give equal individual weights for every outcome, their likelihood products are equal for every finite list, by induction. For independent repeated trials with normalized probabilities this gives equality of joint distributions. The proof assumes independent product weights; it does not treat adaptive quantum instruments with measurement disturbance.

**Checked in Lean:** repeated_observational_equivalence. A useful next conjecture is an adaptive equivalence theorem requiring equal conditional distributions on every reachable history. This is critical for judging whether a new rendering mechanism is physically distinguishable.

## 10. Integration with the full QIEU research program

This supplement addresses several modules with stronger concrete certificates. It does not replace the original 22-module organization or imply that modules not revisited here have gained stronger results. The principal advance is a finite substrate that simultaneously supports complex amplitudes, exact norm preservation, entanglement, no-signalling, Bell violation and local propagation. These constitute useful constraints for any candidate underlying information model.

- Next, formalize a generic finite Hilbert-space vector and finite sums. Prove arbitrary finite tensor products and unitary gates, general partial traces, positivity of density operators, and completely positive trace-preserving channels.
- Extend the quantum walk to a periodic graph and prove total normalization for arbitrary finite graphs. Investigate angular anisotropy and establish limit theorems rather than assuming Lorentz invariance.
- Implement matrix spectra and validate effective mass, stable modes and interaction sectors on the same microscopic Hamiltonian. Separate chosen scales from observables predicted by the model.
- Formalize actual triangulation incidence and arbitrary finite graph divergence. Test whether a dynamical graph can produce geometric responses without externally imposing them.
- Extend the branching model to quantum instruments, calculate the decoherence functional, and prove finite probability consistency for recursively refined histories.
- Connect biology through specific quantum chemical and classical reaction models only after state and channel definitions are robust. No result here supports DNA as a multiverse identifier.
- Build a reproducible experimental benchmark with distinct QIEU predictions. A recovery of conventional theory demonstrates compatibility, not independent evidence for QIEU.

## 11. Verification and reproducibility

The original QIEU.lean and the new QIEU_Advanced.lean were both compiled with Lean 4.33.1. The new source uses the standard Lean import only. It contains 41 theorem declarations, no sorry or admit, no user-supplied axioms, and no native_decide. Ordinary decide, simp, omega and grind produce checked proof terms. The attached axiom audit reports the dependencies of every new declaration: only standard Lean foundations, namely propext, Quot.sound and Classical.choice where used, or no axioms. The source therefore does not rely on custom postulates, but it is not axiom-free in the foundational sense.

Run the source with: lean QIEU_Advanced.lean

Run the exact walk experiment with: python QIEU_Walk_Experiment.py

The numerical experiment is independent of the kernel-checked symbolic proof suite. The distinction matters: finite software checks cannot replace a universal theorem; likewise, theorem verification cannot establish a physical hypothesis without empirical evidence.

## References

[1] Stanford Encyclopedia of Philosophy. Bell's Theorem, especially the CHSH bound and measurement-independence assumptions. https://plato.stanford.edu/entries/bell-theorem/

[2] Preskill, J. Quantum Information lecture notes, Chapter 4: Quantum Entanglement. https://www.preskill.caltech.edu/ph229/notes/chap4.pdf

## Appendix A - Executable Lean source

The following standalone code reproduces the 41 additional declarations. The original 29 are retained in the first manuscript's source file.


```lean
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

```
