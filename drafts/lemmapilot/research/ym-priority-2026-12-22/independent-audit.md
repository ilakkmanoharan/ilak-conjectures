# Independent analytic audit — 2026-12-22

Separate AI-assisted statement/proof review (Pip role in project instructions).
Not a human peer review, Lean replay, or official upstream verdict.

- YM-32 exactly matches H2 in PR #333550. Measurability, finite positive mass, q range, and restricted positive-energy integral match. The equality/open-endpoint strengthening is valid.
- YM-33 exactly matches H2 in PR #336178. The 4s strengthening is valid by the envelope, bounded Fubini, and separate zero-mass case.
- YM-52 weighted Schur inequality, YM-53 operator/dual-norm perturbation margin, YM-54 passage at fixed n and mapping of beta to both scalar contraction hypotheses, and YM-55 Markov plus Portmanteau are valid CONDITIONAL arguments. Genuine Wilson transfer, uniformity, selected-phase identification and construction remain open.
- The closed bounded energy band is compact for the energy marginal, not necessarily for its preimage on spacetime; closed-set Portmanteau still applies. Weak convergence at each ordered stage must be for finite positive measures and include total masses. README amended to state this.
- Lean candidates still unverified. API/elaboration risks include setIntegral_mono_set, Real.exp_nat_mul, Real.exp_one_lt_d9, intervalIntegral.integral_comp_mul_left, integral_const_mul, and product order in hrec (revised via mul_comm).
- No counterexample to either scalar implication was found. No assertion of novelty, upstream merge, or mass-gap resolution.

Local toolchain check: neither Lean nor Lake is installed. Local GitHub CLI is not signed in. Both upstream parent reductions are absent on main and remain open. No lease or child PR was created. Public LemmaLib release awaits a verified/reviewed version rather than publishing unverified Lean as evidence.
