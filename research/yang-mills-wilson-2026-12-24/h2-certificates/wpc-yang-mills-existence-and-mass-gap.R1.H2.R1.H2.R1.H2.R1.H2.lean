import OMAReductions.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H2_R1

/-!
Analytic candidate independent of Yang-Mills dynamics. Extends the
cosine_escape proof in William7743's real-time reduction from strict
high-energy support to small absolute-energy Laplace mass.
-/
namespace LemmaPilot.YMEscape
open OMA.S_wpc_yang_mills_existence_and_mass_gap YangMills
open MeasureTheory Filter Set
open scoped Topology InnerProductSpace

theorem four_block_fourier_escape (μ : Measure Spacetime) [IsFiniteMeasure μ]
    (s : ℝ) (hs : 0 < s)
    (hL : (∫ p, Real.exp (-s * |time p|) ∂μ) ≤ μ.real Set.univ / 16) :
    ∃ t ∈ Set.Icc (0 : ℝ) (8*s),
      (∫ p, Real.cos (time p * t) ∂μ) ≤ μ.real Set.univ / 2 := by
  have hR : 0 ≤ 8*s := by positivity
  by_contra! h
  have h0 := h 0 ⟨le_rfl, hR⟩
  simp only [mul_zero, Real.cos_zero, integral_const, smul_eq_mul, mul_one] at h0
  have hm : 0 < μ.real univ := by linarith
  let ν : Measure ℝ := volume.restrict (Ioc 0 (8*s))
  have : IsFiniteMeasure ν := by unfold ν; infer_instance
  have hv : ν.real univ = 8*s := by
    simp [ν, Measure.real_def, Real.volume_Ioc, hs.le]
  have hi : Integrable (Function.uncurry (fun (t : ℝ) (p : Spacetime) =>
      Real.cos (time p * t))) (ν.prod μ) := by
    refine (integrable_const (1 : ℝ)).mono' ?_ (Eventually.of_forall fun x => ?_)
    · apply Continuous.aestronglyMeasurable
      simp only [time]
      fun_prop
    · exact Real.norm_eq_abs _ ▸ Real.abs_cos_le_one _
  have hlo : (∫ _ : ℝ, μ.real univ / 2 ∂ν) ≤
      ∫ t, ∫ p, Real.cos (time p * t) ∂μ ∂ν := by
    apply integral_mono_ae (integrable_const _) hi.integral_prod_left
    filter_upwards [ae_restrict_mem (μ := volume)
      (measurableSet_Ioc (a := (0:ℝ)) (b := 8*s))] with t ht
    exact (h t ⟨ht.1.le, ht.2⟩).le
  rw [integral_integral_swap hi] at hlo
  have he : Integrable (fun p : Spacetime => Real.exp (-s * |time p|)) μ := by
    apply (integrable_const (1 : ℝ)).mono'
    · apply Continuous.aestronglyMeasurable
      unfold time
      fun_prop
    · apply Eventually.of_forall
      intro p
      rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
      apply Real.exp_le_one_iff.mpr
      have := mul_nonneg hs.le (abs_nonneg (time p))
      nlinarith
  have hmajor : Integrable
      (fun p : Spacetime => (16*s)*Real.exp (-s*|time p|) + 2*s) μ :=
    (he.const_mul (16*s)).add (integrable_const _)
  have hpoint (p : Spacetime) :
      (∫ t, Real.cos (time p * t) ∂ν) ≤
        (16*s)*Real.exp (-s*|time p|) + 2*s := by
    by_cases hp : |time p| ≤ 1/(2*s)
    · have hsmall := (le_div_iff₀ (by positivity : 0 < 2*s)).mp hp
      have hhalf : (1/2 : ℝ) ≤ Real.exp (-s*|time p|) := by
        have he' := Real.add_one_le_exp (-s*|time p|)
        nlinarith
      have hcosInt : Integrable (fun t : ℝ => Real.cos (time p*t)) ν := by
        apply (integrable_const (1 : ℝ)).mono'
        · apply Continuous.aestronglyMeasurable
          fun_prop
        · exact ae_of_all _ fun t => by
            rw [Real.norm_eq_abs]; exact Real.abs_cos_le_one _
      have hc : (∫ t, Real.cos (time p*t) ∂ν) ≤ ∫ _ : ℝ, (1:ℝ) ∂ν :=
        integral_mono_ae hcosInt (integrable_const _) (ae_of_all _ fun t => Real.cos_le_one _)
      rw [integral_const, hv, smul_eq_mul, mul_one] at hc
      exact hc.trans (by nlinarith [mul_le_mul_of_nonneg_left hhalf (show 0 ≤ 16*s by positivity)])
    · have hpos : 0 < |time p| := lt_trans (by positivity) (lt_of_not_ge hp)
      have hne : time p ≠ 0 := abs_pos.mp hpos
      have hInv : |time p|⁻¹ ≤ 2*s := by
        have hb := one_div_le_one_div_of_le (show 0 < 1/(2*s) by positivity)
          (le_of_lt (lt_of_not_ge hp))
        simpa [one_div, inv_inv] using hb
      change (∫ t in Ioc 0 (8*s), Real.cos (time p*t)) ≤ _
      rw [← intervalIntegral.integral_of_le hR,
        intervalIntegral.integral_comp_mul_left Real.cos hne,
        integral_cos, mul_zero, Real.sin_zero, sub_zero, smul_eq_mul]
      have hc : (time p)⁻¹ * Real.sin (time p*(8*s)) ≤ |time p|⁻¹ := by
        calc
          _ ≤ |(time p)⁻¹ * Real.sin (time p*(8*s))| := le_abs_self _
          _ = |time p|⁻¹ * |Real.sin (time p*(8*s))| := by rw [abs_mul, abs_inv]
          _ ≤ |time p|⁻¹ :=
            mul_le_of_le_one_right (inv_nonneg.mpr (abs_nonneg _)) (Real.abs_sin_le_one _)
      exact hc.trans (hInv.trans (by
        have hh := mul_nonneg (show 0 ≤ 16*s by positivity)
          (Real.exp_pos (-s*|time p|)).le
        linarith))
  have hhi : (∫ p, ∫ t, Real.cos (time p*t) ∂ν ∂μ) ≤
      ∫ p, (16*s)*Real.exp (-s*|time p|) + 2*s ∂μ :=
    integral_mono_ae hi.integral_prod_right hmajor (ae_of_all _ hpoint)
  have hb := hlo.trans hhi
  rw [integral_add (he.const_mul (16*s)) (integrable_const _),
    integral_const_mul, integral_const, integral_const, hv, smul_eq_mul, smul_eq_mul] at hb
  have hscale := mul_le_mul_of_nonneg_left hL (show 0 ≤ 16*s by positivity)
  nlinarith [mul_pos hs hm]
end LemmaPilot.YMEscape

-- Exact H2 of LeftToSolve reduction PR #336178.
-- Credit: @ilakkmanoharan, adapting @William7743's cosine-escape method.
-- Do not submit before the parent reduction is on upstream main.
theorem OMA.solution :
    OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H2_R1.H2 := by
  intro μ hμ s hs hL
  exact @LemmaPilot.YMEscape.four_block_fourier_escape μ hμ s hs hL
