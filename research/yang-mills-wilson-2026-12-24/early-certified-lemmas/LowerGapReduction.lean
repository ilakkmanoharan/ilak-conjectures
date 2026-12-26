import OMAReductions.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1

/-!
Research draft, NOT a checked OMA submission.
Target: the lower-gap hypothesis R1.H2.R1.H2 (Markov).
Source statement blob: e09f8f87ac691242657e428415b95ca93cdd358d
Parent reduction blob: c93da20f4815a73158c312f6c91f99c24a091aa1
Approach: a positive spectral measure supported in a low-energy band
has a slow Euclidean-time decay. A uniform faster decay would exclude it.
The physical input is the upper bound on projected vectors; a separate
reconstruction/density argument is required to derive it from Wilson data.
-/

namespace LemmaPilot.YangMillsLaplaceBand
open OMA.S_wpc_yang_mills_existence_and_mass_gap YangMills
open MeasureTheory Filter Set
open scoped Topology

noncomputable section

def bandSet (k : ℕ) : Set Spacetime :=
  {p | 0 < time p ∧ time p < 1 / ((k : ℝ) + 1)}

def band {g : GaugeGroup} {C : WilsonFamily g} (T : Hierarchy C) (k : ℕ) :
    T.H.Operator :=
  T.theory.energyMomentum.projection (bandSet k)

def laplace {g : GaugeGroup} {C : WilsonFamily g} (T : Hierarchy C)
    (v : T.H.carrier) (τ : ℝ) (n : ℕ) : ℝ :=
  ∫ p, Real.exp (-(n : ℝ) * τ * time p) ∂(T.theory.energyMomentum.diagonal v)

def rate (k : ℕ) (τ : ℝ) : ℝ :=
  Real.exp (-τ / ((k : ℝ) + 1))

/-- OPEN PHYSICS: a common physical-time decay rate, in the selected
hierarchy, faster than any mass in a small positive-energy band.
The prefactor may depend on v, but the rate and block time may not. -/
def H1 : Prop :=
  ∀ (g : GaugeGroup) (C : WilsonFamily g) (order : ℕ → ℕ) (T : Hierarchy C),
    1 ≤ g.n → g.IsSimple → WilsonRegularity C → StrictMono order →
    T.Properties order → HasCurvatureFieldContent T → HasTranslationStressTensor T →
    ∃ (k : ℕ) (τ q : ℝ), 0 < τ ∧ 0 ≤ q ∧ q < rate k τ ∧
      ∀ v : T.H.carrier, band T k v = v →
        ∃ A : ℝ, ∀ n : ℕ, laplace T v τ n ≤ A * q^n

/-- Analysis lemma target, not assumed true as a physical axiom.
Derive from PVM idempotence, diagonalIdentity, finite positive measure,
support in bandSet k, and integral monotonicity. -/
def H2 : Prop :=
  ∀ (g : GaugeGroup) (C : WilsonFamily g) (T : Hierarchy C)
    (k : ℕ) (τ : ℝ), 0 < τ →
    ∀ v : T.H.carrier, band T k v = v →
      ∀ n : ℕ, ‖v‖^2 * (rate k τ)^n ≤ laplace T v τ n

/-- Scalar comparison theorem target; elementary analytic argument below.
Kept as a third explicit hypothesis until the Mathlib proof is checked. -/
def H3 : Prop :=
  ∀ (A b q r : ℝ), 0 < b → 0 < r → 0 ≤ q → q < r →
    (∀ n : ℕ, b * r^n ≤ A * q^n) → False

/-- Mathematical proof: divide by positive r^n; q/r < 1, so the
right side tends to zero. Compile candidate against pinned Mathlib. -/
theorem scalar_comparison_candidate : H3 := by
  intro A b q r hb hr hq hqr h
  have hratio0 : 0 ≤ q / r := div_nonneg hq hr.le
  have hratio1 : q / r < 1 := (div_lt_one hr).2 hqr
  have ht : Tendsto (fun n : ℕ => (q / r)^n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hratio0 hratio1
  have htA : Tendsto (fun n : ℕ => A * (q / r)^n) atTop (𝓝 0) := by
    simpa using tendsto_const_nhds.mul ht
  have hbnd (n : ℕ) : b ≤ A * (q/r)^n := by
    calc b ≤ (A*q^n)/r^n := (le_div_iff₀ (pow_pos hr n)).2 (h n)
         _ = A*(q/r)^n := by rw [div_pow, mul_div_assoc]
  have hle : b ≤ 0 := le_of_tendsto_of_tendsto tendsto_const_nhds htA
    (Eventually.of_forall hbnd)
  exact (not_lt_of_ge hle) hb

/-- The low-energy band is Borel. -/
theorem bandSet_measurable (k : ℕ) : MeasurableSet (bandSet k) := by
  have ht : Continuous time := (EuclideanSpace.proj timeAxis).continuous
  exact (measurableSet_lt measurable_const ht.measurable).inter
    (measurableSet_lt ht.measurable measurable_const)

/-- The diagonal measure of a vector in the range of a spectral projection
is supported in its band. Adapted from the support argument in the existing
bounded real-time reduction R1.H2.R1.H2.R1; no physical decay input. -/
theorem band_support {g : GaugeGroup} {C : WilsonFamily g} (T : Hierarchy C)
    (k : ℕ) (v : T.H.carrier) (hv : band T k v = v) :
    ∀ᵐ p ∂(T.theory.energyMomentum.diagonal v), p ∈ bandSet k := by
  let E := T.theory.energyMomentum
  have hm := bandSet_measurable k
  have hfix : E.projection (bandSet k) v = v := hv
  have hc : E.projection (bandSet k)ᶜ v = 0 := by
    rw [← hfix, ← ContinuousLinearMap.comp_apply,
      E.intersection hm.compl hm, compl_inter_self, E.empty]
    rfl
  apply ae_iff.mpr
  change E.diagonal v (bandSet k)ᶜ = 0
  apply (measureReal_eq_zero_iff (measure_ne_top _ _)).mp
  apply Complex.ofReal_eq_zero.mp
  rw [E.diagonalIdentity hm.compl, hc, inner_zero_right]

/-- Total positive diagonal mass. Same PVM identity used in the
existing real-time reduction. -/
theorem diagonal_total {g : GaugeGroup} {C : WilsonFamily g} (T : Hierarchy C)
    (v : T.H.carrier) :
    (T.theory.energyMomentum.diagonal v).real Set.univ = ‖v‖^2 := by
  have h := T.theory.energyMomentum.diagonalIdentity MeasurableSet.univ v
  rw [T.theory.energyMomentum.univ, ContinuousLinearMap.id_apply] at h
  apply Complex.ofReal_injective
  rw [h, inner_self_eq_norm_sq_to_K, Complex.ofReal_pow]
  rfl

/-- Candidate proof of H2, from positivity of the finite diagonal
measure and the elementary monotonicity of the real exponential. -/
theorem spectral_lower_candidate : H2 := by
  intro g C T k τ hτ v hv n
  let μ := T.theory.energyMomentum.diagonal v
  haveI : IsFiniteMeasure μ := T.theory.energyMomentum.finite v
  have hs : ∀ᵐ p ∂μ, p ∈ bandSet k := band_support T k v hv
  have hnt : 0 ≤ (n : ℝ)*τ := mul_nonneg (Nat.cast_nonneg _) hτ.le
  have hcont : Continuous (fun p : Spacetime =>
      Real.exp (-(n : ℝ)*τ*time p)) := by
    have ht : Continuous time := (EuclideanSpace.proj timeAxis).continuous
    exact Real.continuous_exp.comp (continuous_const.mul ht)
  have hint : Integrable (fun p : Spacetime =>
      Real.exp (-(n : ℝ)*τ*time p)) μ := by
    apply (integrable_const (1 : ℝ)).mono' hcont.aestronglyMeasurable
    filter_upwards [hs] with p hp
    change 0 < time p ∧ time p < 1 / ((k : ℝ)+1) at hp
    rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
    apply Real.exp_le_one_iff.mpr
    nlinarith [mul_nonneg hnt hp.1.le]
  have hpow : (rate k τ)^n =
      Real.exp (-(n : ℝ)*τ*(1/((k : ℝ)+1))) := by
    unfold rate
    rw [← Real.exp_nat_mul]
    congr 1
    ring
  have hlo : ∀ᵐ p ∂μ, (rate k τ)^n ≤
      Real.exp (-(n : ℝ)*τ*time p) := by
    filter_upwards [hs] with p hp
    change 0 < time p ∧ time p < 1/((k : ℝ)+1) at hp
    have hmul := mul_le_mul_of_nonneg_left hp.2.le hnt
    rw [hpow]
    apply Real.exp_le_exp.mpr
    nlinarith
  have hL := integral_mono_ae (integrable_const ((rate k τ)^n)) hint hlo
  rw [integral_const, smul_eq_mul] at hL
  have hmass : μ.real Set.univ = ‖v‖^2 := diagonal_total T v
  rw [hmass] at hL
  exact hL

/-- Candidate reassembly of exact parent lower-gap target; no change
to quantification or to the definition of the spectral gap. -/
theorem main : H1 → H2 → H3 →
    OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1.H2 := by
  intro h1 h2 h3 g C order T hn hg hreg hord hp hcurv hstress
  obtain ⟨k, τ, q, hτ, hq, hqr, hup⟩ :=
    h1 g C order T hn hg hreg hord hp hcurv hstress
  refine ⟨k, ?_⟩
  change band T k = 0
  apply ContinuousLinearMap.ext
  intro w
  change band T k w = 0
  by_contra hnz
  let v := band T k w
  have ht : Continuous time := (EuclideanSpace.proj timeAxis).continuous
  have hm : MeasurableSet (bandSet k) :=
    (measurableSet_lt measurable_const ht.measurable).inter
      (measurableSet_lt ht.measurable measurable_const)
  have hfix : band T k v = v := by
    change T.theory.energyMomentum.projection (bandSet k)
      (T.theory.energyMomentum.projection (bandSet k) w) =
        T.theory.energyMomentum.projection (bandSet k) w
    rw [← ContinuousLinearMap.comp_apply,
      T.theory.energyMomentum.intersection hm hm, inter_self]
  obtain ⟨A, hA⟩ := hup v hfix
  have hv : v ≠ 0 := hnz
  have hb : 0 < ‖v‖^2 := pow_pos (norm_pos_iff.mpr hv) 2
  exact h3 A (‖v‖^2) q (rate k τ) hb (Real.exp_pos _) hq hqr
    (fun n => (h2 g C T k τ hτ v hfix n).trans (hA n))

/-- Real contraction induction. No positivity of F is required for
this inequality; q must be nonnegative. -/
theorem real_block_bound (F : ℕ → ℝ) (q : ℝ) (hq : 0 ≤ q)
    (step : ∀ n, F (n+1) ≤ q*F n) :
    ∀ n, F n ≤ F 0*q^n := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      F (n+1) ≤ q*F n := step n
      _ ≤ q*(F 0*q^n) := mul_le_mul_of_nonneg_left ih hq
      _ = F 0*q^(n+1) := by rw [pow_succ]; ring

/-- Two successive limits with vanishing additive errors.
i indexes mesh refinement and j indexes the chosen volume subsequence.
Estimates need hold only eventually for each fixed time step n:
finite periodic lattices must not be assumed to contract beyond their
physical time extent. No interchange of limits is used. -/
theorem two_limit_error_step
    (F err : ℕ → ℕ → ℕ → ℝ) (G E : ℕ → ℕ → ℝ)
    (L : ℕ → ℝ) (q : ℝ)
    (mesh : ∀ j n, Tendsto (fun i => F i j n) atTop (𝓝 (G j n)))
    (meshErr : ∀ j n, Tendsto (fun i => err i j n) atTop (𝓝 (E j n)))
    (vol : ∀ n, Tendsto (fun j => G j n) atTop (𝓝 (L n)))
    (volErr : ∀ n, Tendsto (fun j => E j n) atTop (𝓝 (0 : ℝ)))
    (step : ∀ n, ∀ᶠ j : ℕ in atTop, ∀ᶠ i : ℕ in atTop,
      F i j (n+1) ≤ q*F i j n + err i j n) :
    ∀ n, L (n+1) ≤ q*L n := by
  intro n
  have hj : ∀ᶠ j : ℕ in atTop, G j (n+1) ≤ q*G j n + E j n := by
    filter_upwards [step n] with j hj
    have hmul : Tendsto (fun i => q*F i j n) atTop (𝓝 (q*G j n)) :=
      tendsto_const_nhds.mul (mesh j n)
    exact le_of_tendsto_of_tendsto (mesh j (n+1))
      (hmul.add (meshErr j n)) hj
  have hv : Tendsto (fun j => q*G j n + E j n) atTop (𝓝 (q*L n)) := by
    have hmul : Tendsto (fun j => q*G j n) atTop (𝓝 (q*L n)) :=
      tendsto_const_nhds.mul (vol n)
    simpa using hmul.add (volErr n)
  exact le_of_tendsto_of_tendsto (vol (n+1)) hv hj

/-- Abstract finite-array interface for physical input. F must eventually
be instantiated with genuine, gauge-invariant Wilson transfer correlations
and approximants to v; the existence of these arrays is NOT established.
Indices j already represent the selected volume chain. Errors vanish only
after the ordered mesh then volume limits. -/
def HArray : Prop :=
  ∀ (g : GaugeGroup) (C : WilsonFamily g) (order : ℕ → ℕ) (T : Hierarchy C),
    1 ≤ g.n → g.IsSimple → WilsonRegularity C → StrictMono order →
    T.Properties order → HasCurvatureFieldContent T → HasTranslationStressTensor T →
    ∃ (k : ℕ) (τ q : ℝ), 0 < τ ∧ 0 ≤ q ∧ q < rate k τ ∧
      ∀ v : T.H.carrier, band T k v = v →
        ∃ (F err : ℕ → ℕ → ℕ → ℝ) (G E : ℕ → ℕ → ℝ),
          (∀ j n, Tendsto (fun i => F i j n) atTop (𝓝 (G j n))) ∧
          (∀ j n, Tendsto (fun i => err i j n) atTop (𝓝 (E j n))) ∧
          (∀ n, Tendsto (fun j => G j n) atTop (𝓝 (laplace T v τ n))) ∧
          (∀ n, Tendsto (fun j => E j n) atTop (𝓝 (0 : ℝ))) ∧
          (∀ n, ∀ᶠ j : ℕ in atTop, ∀ᶠ i : ℕ in atTop,
            F i j (n+1) ≤ q*F i j n + err i j n)

/-- Conditional mathematical bridge from finite-approximation
contraction to the previously verified physical decay premise. -/
theorem arrays_imply_decay : HArray → H1 := by
  intro h g C order T hn hg hreg hord hp hcurv hstress
  obtain ⟨k, τ, q, hτ, hq, hqr, hv⟩ :=
    h g C order T hn hg hreg hord hp hcurv hstress
  refine ⟨k, τ, q, hτ, hq, hqr, ?_⟩
  intro v hfix
  obtain ⟨F, err, G, E, hm, hme, hvol, hve, hstep⟩ := hv v hfix
  have hrec := two_limit_error_step F err G E (laplace T v τ) q
    hm hme hvol hve hstep
  exact ⟨laplace T v τ 0, real_block_bound (laplace T v τ) q hq hrec⟩

/-- Subject to the pinned audit: discharge both mathematical lemmas.
Only H1, the physical decay estimate, remains as a premise. -/
theorem reduced_to_physical_decay : H1 →
    OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1.H2 :=
  fun h1 => main h1 spectral_lower_candidate scalar_comparison_candidate

/-- Fully conditional finite-array reduction of the exact lower-gap target.
The remaining HArray input is a physical construction/estimate, not proved. -/
theorem reduced_to_arrays : HArray →
    OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1.H2 :=
  fun h => reduced_to_physical_decay (arrays_imply_decay h)

#print axioms real_block_bound
#print axioms two_limit_error_step
#print axioms arrays_imply_decay
#print axioms reduced_to_arrays
#print axioms bandSet_measurable
#print axioms band_support
#print axioms diagonal_total
#print axioms spectral_lower_candidate
#print axioms reduced_to_physical_decay
#print axioms scalar_comparison_candidate
#print axioms main
end
end LemmaPilot.YangMillsLaplaceBand
