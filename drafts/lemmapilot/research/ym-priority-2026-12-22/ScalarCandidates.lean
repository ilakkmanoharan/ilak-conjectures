import Mathlib

/-!
Research candidates for YM-32 and YM-33. Not kernel-checked.
The generic time-coordinate formulation is intended to instantiate E := YangMills.time
for the exact H2 statements of open PRs #333550 and #336178.
No claim about Yang–Mills dynamics. Credit @William7743 for the finite-product
Fubini argument in YMTime.cosine_escape; adapted to both signs and low-energy mass.
-/
namespace LemmaPilot.YMPriority
open MeasureTheory Filter Set
open scoped Topology

noncomputable section

theorem geometric_zero (x A r : ℝ) (hx : 0 ≤ x)
    (hr : 0 ≤ r) (hr1 : r < 1)
    (h : ∀ n : ℕ, x ≤ A * r^n) : x = 0 := by
  have ht : Tendsto (fun n : ℕ => A * r^n) atTop (𝓝 0) := by
    simpa using tendsto_const_nhds.mul
      (tendsto_pow_atTop_nhds_zero_of_lt_one hr hr1)
  exact le_antisymm (le_of_tendsto ht (Eventually.of_forall h)) hx

/-- Exact scalar band implication, subject to Lean API replay. -/
theorem low_band {X : Type*} [MeasurableSpace X] (E : X → ℝ)
    (hE : Measurable E) (μ : Measure X) [IsFiniteMeasure μ]
    (a τ q A : ℝ) (ha : 0 < a) (hτ : 0 < τ)
    (hq : 0 ≤ q) (hqa : q < Real.exp (-τ*a))
    (h : ∀ n : ℕ, (∫ p in {p | 0 < E p},
      Real.exp (-(n : ℝ)*τ*E p) ∂μ) ≤ A*q^n) :
    μ {p | 0 < E p ∧ E p < a} = 0 := by
  let P : Set X := {p | 0 < E p}
  let B : Set X := {p | 0 < E p ∧ E p < a}
  have hP : MeasurableSet P := measurableSet_lt measurable_const hE
  have hB : MeasurableSet B := hP.inter (measurableSet_lt hE measurable_const)
  have hsub : B ⊆ P := fun _ hp => hp.1
  let M := μ.real B
  have hM : 0 ≤ M := ENNReal.toReal_nonneg
  have hdec (n : ℕ) : M ≤ A * (q * Real.exp (τ*a))^n := by
    let f : X → ℝ := fun p => Real.exp (-(n : ℝ)*τ*E p)
    let c := Real.exp (-(n : ℝ)*τ*a)
    have hc : 0 < c := Real.exp_pos _
    have hfi : Integrable f (μ.restrict P) := by
      refine (integrable_const (1 : ℝ)).mono' ?_ ?_
      · exact ((measurable_const.mul hE).exp).aestronglyMeasurable
      · filter_upwards [ae_restrict_mem hP] with p hp
        rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
        apply Real.exp_le_one_iff.mpr
        change 0 < E p at hp
        exact mul_nonpos_of_nonpos_of_nonneg
          (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (Nat.cast_nonneg n)) hτ.le) hp.le
    have hfb : Integrable f (μ.restrict B) := hfi.mono_measure (Measure.restrict_mono hsub le_rfl)
    have hl : (∫ _ : X, c ∂(μ.restrict B)) ≤ ∫ p in B, f p ∂μ := by
      apply integral_mono_ae (integrable_const _) hfb
      filter_upwards [ae_restrict_mem hB] with p hp
      apply Real.exp_le_exp.mpr
      exact mul_le_mul_of_nonpos_left hp.2.le
        (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (Nat.cast_nonneg n)) hτ.le)
    have hu : (∫ p in B, f p ∂μ) ≤ ∫ p in P, f p ∂μ := by
      apply setIntegral_mono_set hfi
      · exact Eventually.of_forall (fun p => (Real.exp_pos _).le)
      · exact Eventually.of_forall hsub
    have hbnd : M*c ≤ A*q^n := by
      simpa [M, Measure.real, Measure.restrict_apply MeasurableSet.univ, hB,
        integral_const, smul_eq_mul, c] using hl.trans (hu.trans (h n))
    have hh := (le_div_iff₀ hc).mpr hbnd
    have he : c = (Real.exp (-τ*a))^n := by
      rw [← Real.exp_nat_mul]
      congr 1
      ring
    calc
      M ≤ A*q^n/c := hh
      _ = A*(q*Real.exp (τ*a))^n := by
        rw [he, mul_pow, show -τ*a = -(τ*a) by ring, Real.exp_neg]
        rw [inv_pow, div_inv_eq_mul]
        ring
  have hr : 0 ≤ q * Real.exp (τ*a) := mul_nonneg hq (Real.exp_pos _).le
  have hr1 : q * Real.exp (τ*a) < 1 := by
    calc
      _ < Real.exp (-τ*a) * Real.exp (τ*a) :=
        mul_lt_mul_of_pos_right hqa (Real.exp_pos _)
      _ = 1 := by rw [← Real.exp_add]; ring_nf; simp
  have hz : M = 0 := geometric_zero M A _ hM hr hr1 hdec
  exact (measureReal_eq_zero_iff (measure_ne_top μ B)).mp hz

/-- Scalar comparison for the Fourier bound at horizon 8s. The argument
    uses the same Fubini/interval-integral approach as YMTime.cosine_escape,
    but separates |E| ≤ 1/s from its complement within a pointwise envelope. -/
theorem fourier_escape {X : Type*} [MeasurableSpace X]
    (E : X → ℝ) (hE : Measurable E) (μ : Measure X) [IsFiniteMeasure μ]
    (s : ℝ) (hs : 0 < s)
    (h : (∫ p, Real.exp (-s*|E p|) ∂μ) ≤ μ.real univ / 16) :
    ∃ t ∈ Icc (0 : ℝ) (8*s),
      (∫ p, Real.cos (E p*t) ∂μ) ≤ μ.real univ / 2 := by
  let T := 8*s
  let M := μ.real univ
  have hT : 0 < T := by dsimp [T]; positivity
  have hM : 0 ≤ M := ENNReal.toReal_nonneg
  by_contra! hn
  have h0 := hn 0 ⟨le_rfl, hT.le⟩
  simp only [mul_zero, Real.cos_zero, integral_const, smul_eq_mul, mul_one] at h0
  have hMp : 0 < M := by dsimp [M]; linarith
  let ν : Measure ℝ := volume.restrict (Ioc 0 T)
  haveI : IsFiniteMeasure ν := by unfold ν; infer_instance
  let k : ℝ × X → ℝ := fun z => Real.cos (E z.2*z.1)
  have hk : Integrable k (ν.prod μ) := by
    refine (integrable_const (1 : ℝ)).mono' ?_ (Eventually.of_forall fun z => ?_)
    · exact (((hE.comp measurable_snd).mul measurable_fst).cos).aestronglyMeasurable
    · exact Real.norm_eq_abs _ ▸ Real.abs_cos_le_one _
  have hv : ν.real univ = T := by
    simp [ν, Measure.real_def, Real.volume_Ioc, ENNReal.toReal_ofReal hT.le]
  have hlo : (∫ _ : ℝ, M/2 ∂ν) ≤ ∫ t, ∫ p, Real.cos (E p*t) ∂μ ∂ν := by
    apply integral_mono_ae (integrable_const _) hk.integral_prod_left
    filter_upwards [ae_restrict_mem (μ := volume) (measurableSet_Ioc (a := (0 : ℝ)) (b := T))] with t ht
    exact (hn t ⟨ht.1.le, ht.2⟩).le
  rw [integral_integral_swap hk] at hlo
  let f : X → ℝ := fun p => Real.exp (-s*|E p|)
  have hfi : Integrable f μ := by
    refine (integrable_const (1 : ℝ)).mono' ?_ ?_
    · exact ((measurable_const.mul hE.abs).exp).aestronglyMeasurable
    · exact Eventually.of_forall fun p => by
        rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
        exact Real.exp_le_one_iff.mpr
          (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hs.le) (abs_nonneg _))
  have henv : Integrable (fun p => T*3*f p+s) μ :=
    (hfi.const_mul (T*3)).add (integrable_const s)
  have hhi : (∫ p, ∫ t, Real.cos (E p*t) ∂ν ∂μ) ≤
      ∫ p, T*3*f p+s ∂μ := by
    apply integral_mono_ae hk.integral_prod_right henv
    refine Eventually.of_forall fun p => ?_
    by_cases hlow : s*|E p| ≤ 1
    · have he : Real.exp (-1 : ℝ) ≤ f p := by
        apply Real.exp_le_exp.mpr
        dsimp [f]
        linarith
      have he3 : Real.exp (1 : ℝ) < 3 := by
        nlinarith [Real.exp_one_lt_d9]
      have h3 : 1 ≤ 3*f p := by
        calc
          1 = Real.exp 1 * Real.exp (-1) := by rw [← Real.exp_add]; norm_num
          _ ≤ Real.exp 1 * f p := mul_le_mul_of_nonneg_left he (Real.exp_pos _).le
          _ ≤ 3 * f p := mul_le_mul_of_nonneg_right he3.le (Real.exp_pos _).le
      have hi : Integrable (fun t : ℝ => Real.cos (E p*t)) ν := by
        refine (integrable_const (1 : ℝ)).mono' ?_ (Eventually.of_forall fun t => ?_)
        · fun_prop
        · exact Real.norm_eq_abs _ ▸ Real.abs_cos_le_one _
      calc
        (∫ t, Real.cos (E p*t) ∂ν) ≤ ∫ _ : ℝ, 1 ∂ν :=
          integral_mono_ae hi (integrable_const _) (Eventually.of_forall fun t => Real.cos_le_one _)
        _ = T := by simp [integral_const, hv, smul_eq_mul]
        _ ≤ T*3*f p+s := by nlinarith [mul_le_mul_of_nonneg_left h3 hT.le]
    · have habs : 0 < |E p| := by
        by_contra! hz
        have he0 : |E p| = 0 := le_antisymm hz (abs_nonneg _)
        simp [he0] at hlow
      have hne : E p ≠ 0 := abs_pos.mp habs
      have hrec : |E p|⁻¹ ≤ s := by
        rw [← one_div]
        exact (div_le_iff₀ habs).mpr (by simpa [mul_comm] using (not_le.mp hlow).le)
      have hc : (∫ t, Real.cos (E p*t) ∂ν) ≤ s := by
        change (∫ t in Ioc 0 T, Real.cos (E p*t)) ≤ s
        rw [← intervalIntegral.integral_of_le hT.le,
          intervalIntegral.integral_comp_mul_left Real.cos hne, integral_cos,
          mul_zero, Real.sin_zero, sub_zero, smul_eq_mul]
        calc
          _ ≤ |(E p)⁻¹ * Real.sin (E p*T)| := le_abs_self _
          _ ≤ |E p|⁻¹ := by
            rw [abs_mul, abs_inv]
            exact mul_le_of_le_one_right (inv_nonneg.mpr habs.le) (Real.abs_sin_le_one _)
          _ ≤ s := hrec
      exact hc.trans (le_add_of_nonneg_left
        (show 0 ≤ T*3*f p from mul_nonneg (by positivity) (Real.exp_pos _).le))
  have hbound := hlo.trans hhi
  rw [integral_const, hv, smul_eq_mul, integral_add (hfi.const_mul (T*3)) (integrable_const s),
    integral_const_mul, integral_const, smul_eq_mul] at hbound
  have hsmall := mul_le_mul_of_nonneg_left h (show 0 ≤ T*3 by positivity)
  change T*3*(∫ p, f p ∂μ) ≤ T*3*(M/16) at hsmall
  dsimp [M, T] at hbound hsmall
  nlinarith [mul_pos hs hMp]

end
end LemmaPilot.YMPriority
