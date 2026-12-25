import OMAReductions.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H1_R1

/-!
Finite-measure spectral band exclusion for raw one-field Laplace
transforms. Reuses the checked scalar comparison of LemmaPilot #72.
-/
namespace LemmaPilot.YMSingleField
open OMA.S_wpc_yang_mills_existence_and_mass_gap YangMills
open MeasureTheory Filter Set
open scoped Topology InnerProductSpace

theorem scalar_comparison (A b q r : ℝ) (hb : 0 < b) (hr : 0 < r)
    (hq : 0 ≤ q) (hqr : q < r)
    (h : ∀ n : ℕ, b*r^n ≤ A*q^n) : False := by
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

theorem raw_laplace_excludes_band (μ : Measure Spacetime) [IsFiniteMeasure μ]
    (a τ q A : ℝ) (_ha : 0 < a) (hτ : 0 < τ) (hq : 0 ≤ q)
    (hqr : q < Real.exp (-τ*a))
    (h : ∀ n : ℕ, (∫ p in {p : Spacetime | 0 < time p},
      Real.exp (-(n : ℝ)*τ*time p) ∂μ) ≤ A*q^n) :
    μ {p : Spacetime | 0 < time p ∧ time p < a} = 0 := by
  let P : Set Spacetime := {p | 0 < time p}
  let B : Set Spacetime := {p | 0 < time p ∧ time p < a}
  let r := Real.exp (-τ*a)
  let ν := μ.restrict P
  have ht : Continuous time := (EuclideanSpace.proj timeAxis).continuous
  have hp : MeasurableSet P := measurableSet_lt measurable_const ht.measurable
  have hb : MeasurableSet B := hp.inter (measurableSet_lt ht.measurable measurable_const)
  have hsub : B ⊆ P := fun _ h => h.1
  have hbr : ν.real B = μ.real B := by
    rw [Measure.real, Measure.real]
    change (μ.restrict P B).toReal = _
    rw [Measure.restrict_apply hb, Set.inter_eq_left.mpr hsub]
  by_contra hne
  have hmass : 0 < μ.real B := by
    apply lt_of_le_of_ne (by positivity)
    exact Ne.symm (fun hz => hne ((measureReal_eq_zero_iff (measure_ne_top _ _)).mp hz))
  refine scalar_comparison A (μ.real B) q r hmass (Real.exp_pos _) hq hqr ?_
  intro n
  have hnτ : 0 ≤ (n : ℝ)*τ := mul_nonneg (Nat.cast_nonneg _) hτ.le
  have hint : Integrable (fun p : Spacetime => Real.exp (-(n : ℝ)*τ*time p)) ν := by
    apply (integrable_const (1 : ℝ)).mono'
    · exact (Real.continuous_exp.comp (continuous_const.mul ht)).aestronglyMeasurable
    · filter_upwards [ae_restrict_mem (μ := μ) hp] with p hpos
      rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
      apply Real.exp_le_one_iff.mpr
      change 0 < time p at hpos
      nlinarith [mul_nonneg hnτ hpos.le]
  have hind : Integrable (B.indicator (fun _ : Spacetime => r^n)) ν :=
    (integrable_const (r^n)).indicator hb
  have hpow : r^n = Real.exp (-(n : ℝ)*τ*a) := by
    unfold r
    rw [← Real.exp_nat_mul]
    congr 1
    ring
  have hmono : ∀ᵐ p ∂ν, B.indicator (fun _ : Spacetime => r^n) p ≤
      Real.exp (-(n : ℝ)*τ*time p) := ae_of_all _ fun p => by
    by_cases hB : p ∈ B
    · rw [Set.indicator_of_mem hB, hpow]
      change 0 < time p ∧ time p < a at hB
      apply Real.exp_le_exp.mpr
      nlinarith [mul_le_mul_of_nonneg_left hB.2.le hnτ]
    · rw [Set.indicator_of_notMem hB]
      exact (Real.exp_pos _).le
  have hl := integral_mono_ae hind hint hmono
  rw [integral_indicator hb, integral_const, smul_eq_mul] at hl
  have hmu : (ν.restrict B).real Set.univ = μ.real B := by
    rw [Measure.real, Measure.restrict_apply MeasurableSet.univ, Set.univ_inter]
    exact hbr
  rw [hmu] at hl
  exact hl.trans (h n)
end LemmaPilot.YMSingleField

-- Exact H2 of the staged reduction in LeftToSolve PR #333550.
-- Credit: @ilakkmanoharan; reuse the separate Lean-audited finite-measure lemma.
-- Keep this proof private until that reduction is merged and registered.
theorem OMA.solution :
    OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H1_R1.H2 := by
  intro μ hμ a τ q A ha hτ hq hqr h
  exact @LemmaPilot.YMSingleField.raw_laplace_excludes_band μ hμ a τ q A ha hτ hq hqr h
