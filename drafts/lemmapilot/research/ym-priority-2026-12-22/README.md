# Yang–Mills priority proof packet: YM-32, YM-33, YM-52–55

Ilakkuvaselvi Manoharan, Independent Researcher, Naperville, Illinois, USA
ORCID 0009-0008-8073-5416 · AI-assisted research · 2026-12-22

**Status:** analytic proofs of the two exact scalar implications, stronger scalar variants, and conditional physical bridges. No Lean kernel pass for this new packet, no accepted upstream proof, and no claimed proof of the Yang–Mills existence and mass gap problem. ScalarCandidates.lean is an unverified tactic candidate; its API names and proof terms require replay with the pinned upstream Mathlib. The Python tests are exact-rational or explicitly toy computations, not verification of gauge theory.

## Source pin and submission gate

- [PR 333550](https://github.com/lefttosolve2/open-math-agents/pull/333550): head 8d79df3f1e5e12ae899a43d0470a932b709de32c; reduction blob a4eaf9bf7adf6d297e5b9292939a5f439f6bcfc8; open, unmerged.
- [PR 336178](https://github.com/lefttosolve2/open-math-agents/pull/336178): head 29ae92b71e83b84b5bcd678aed8d739f5584fef2; reduction blob 5639d3bd8da7831e5ddb1cfca385f4a8435a1298; open, unmerged.
- Both exact reduction paths returned 404 on upstream main when checked. Their H2 proof targets are not yet registered there. The project rules require an exact registered unclaimed target and visible desk claim; no child PR or claim has been made. Existing PR bodies report the checker acceptance of the conditional reductions only.
- [Root statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/wpc-yang-mills-existence-and-mass-gap.lean), observed blob e09f8f87ac691242657e428415b95ca93cdd358d.
- [Hierarchy decomposition](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.lean), blob c93da20f4815a73158c312f6c91f99c24a091aa1; credit Efim S. Markov (@fomamarkov-creator).
- [Real-time sector criterion](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.lean), blob df064bec1ebfca947f4df95ca6fb5a9e36d3dabd; credit @William7743, particularly YMTime.cosine_escape and spectral invariance.
- [Finite upper cutoff reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H3.R1.lean), blob 35cf2a64a60cb7f45cf387355811cf8742eeeaa4; credit Markov.
- Prior design: [YM-31–56 register](../ym-spectral-block-2026-12-22/README.md). The current packet extends it; not a competing reduction.

## YM-32: prove the exact scalar H2 of #333550

Let μ be a finite positive measure on spacetime, E(p)=time(p), a,τ>0, 0≤q<exp(−τa), and assume for each natural n
    ∫_{E>0} exp(−nτE) dμ ≤ A q^n.
Write B=(0,a) in the E coordinate. All restricted integrands are measurable, nonnegative, and bounded by 1. On B the integrand is ≥ exp(−nτa), so monotonicity of integration gives
    μ(B) exp(−nτa) ≤ A q^n,
    0≤μ(B)≤A [q exp(τa)]^n.
Here μ(B) is its finite real mass. At n=0, A≥0; as q exp(τa)∈[0,1), the right side tends to zero. Thus μ(B)=0 (also covers q=0, taking n=1). This is precisely the scalar H2, independently of H1. It does not exclude mass at E=0.

**Strengthening (open endpoint):** even q≤exp(−τa) suffices for exclusion of (0,a), since for every b∈(0,a), q exp(τb)<1, and B is a countable increasing union of (0,b). A measure with atom at E=a and q=exp(−τa) shows that exclusion of (0,a] would be false. For a fixed n the bound is also a quantitative error certificate (not exact exclusion from finitely many observations).

**Lean plan:** use μ.restrict P and μ.restrict B on measurable sets; integrability by 1; monotonicity and constant integrals; real mass; geometric convergence; convert back from toReal with measure_ne_top. Instantiate standalone candidate with E=time only after the child target exists. Do not edit the pending reduction to make a purported child target register.

## YM-33: prove the exact scalar H2 of #336178

Let finite positive μ have total mass M, s>0, and F=∫exp(−s|E|)dμ≤M/16. Let C(t)=∫cos(Et)dμ. For any T>0 the product integrand is bounded by 1 and measurable on [0,T]×spacetime; both factors are finite. Hence Fubini gives
    T⁻¹ ∫_0^T C(t)dt = ∫ K_T(E)dμ,
where K_T(0)=1 and K_T(E)=sin(TE)/(TE) otherwise.
For |E|≤1/s, K_T≤1≤e exp(−s|E|). On the complement K_T≤|K_T|≤s/T. A single pointwise envelope is
    K_T(E) ≤ 3 exp(−s|E|)+s/T
using e<3. Integration yields
    average ≤ 3F+(s/T)M.
For T=8s this is ≤5M/16, strictly below M/2 if M>0. C is continuous by dominated convergence (bounded integrand and finite μ); it attains its minimum on [0,T]. Thus there exists t in the exact Icc 0 (8s) with C(t)≤M/2. If M=0 every t works. Alternatively failure of the bound would imply average ≥M/2, a contradiction to the strict bound, without needing compact minimum machinery.

**Strengthening:** take T=4s, giving ≤7M/16, still strictly below M/2 for M>0. General low-energy threshold b>0 gives
    average ≤ exp(sb) F + M/(Tb).
This is a tunable rigorous bound for arbitrary finite positive energy marginals, including negative E and mass at zero. The original PR's required 8s horizon is unchanged. Extending the stronger result to a tighter physical horizon is only optional after the exact target has been verified.

**Lean plan:** follow the already-registered proof of YMTime.cosine_escape for restricted volume on Ioc, integrable bounded product, Fubini, and intervalIntegral.integral_comp_mul_left. Split on s*|E p|≤1, not on sign of E; in the outside case use abs of inverse and sine. Compare inner integral directly to T*3 exp(−s|E|)+s; integrate without measurable-band bookkeeping. Candidate is not verified; specifically audit setIntegral_mono_set, integral composition, exp constant bound, product-integral API, and simplifier normal forms. Exact downstream target (once registered): ...H1.R1.H2 for #333550 and ...H2.R1.H2 for #336178.

## YM-52: two-sided weighted block domination (conditional theorem)

This strengthens the earlier path/branching certificate into a dimension-independent Hilbert operator bound. Fix a finite orthogonal decomposition of the actual vacuum-centered Hilbert sector, with projections P_i, and let S be a normalized positive time-block transfer on it. Suppose nonnegative A_ij majorize the block operator norms ||P_i S P_j||≤A_ij and positive h_i satisfy both
    Σ_j A_ij h_j ≤ r h_i,       Σ_i A_ij h_i ≤ r h_j,       0≤r<1.
For any v set x_j=||P_j v||. Then ||P_i S v||≤Σ_j A_ij x_j. Weighted Cauchy–Schwarz gives
    (Σ_j A_ij x_j)^2 ≤ (Σ_j A_ij h_j)(Σ_j A_ij x_j²/h_j)
                       ≤ r h_i Σ_j A_ij x_j²/h_j.
Sum over i and apply the column estimate:
    ||S v||² ≤ r Σ_j (x_j²/h_j) Σ_i h_i A_ij
              ≤ r² Σ_j x_j² = r² ||v||².
So ||S||≤r with no dimension factor and no max/min h ratio. If S is constructed self-adjoint, ||P_i S P_j||=||P_j S P_i||, so a symmetric majorant suffices and the two certificates coincide. This does not convert row sums alone into an L² bound: A with all rows (r,0,...,0) has row sum r but Euclidean operator norm r√d; a large d invalidates contraction.

**Physical subgoals (all open):**
1. Construct actual reflection-positive Wilson transfer operators, remove vacuum correctly, and define a finite orthogonal decomposition into gauge-invariant fluctuation sectors. Confirm the one-field and complementary sectors or use all vacuum-orthogonal states at once.
2. Derive bounds on block operator norms from Wilson dynamics, not a fitted trajectory, finite collection of vectors, or entry-wise correlations. Establish the norm identification on the actual Hilbert space; the hypotheses are not consequences of WilsonRegularity alone.
3. Find positive h and certified majorants uniformly in sufficiently fine meshes and selected volumes, with a common r<1 for fixed physical duration. For symmetric A, solve Ah≤rh with h>0; for nonsymmetric A verify both inequalities. Positivity of weights is an assumption, not positivity of individual Wilson amplitudes.

## YM-53: rare-field and perturbation margin (conditional theorem)

Suppose exact physical block S=B+R, with B satisfying the above bound ||B||≤r and ||R||≤η. Then ||S||≤r+η by the triangle inequality. Let β=r+η<1, uniform in mesh/volume. For scale corrections η_j to a fixed block, it suffices to prove their total operator norm budget Σ_j η_j≤η (and convergence to the intended S in operator norm). No assertion that a norm series reduction is available physically.
A legitimate probabilistic route: for every unit u,v, represent the remainder as a matrix element E[X_{u,v} 1_bad] and uniformly bound ||X_{u,v}||_2≤L and P(bad)≤ε, using the actual normalized transfer measure. Then Cauchy–Schwarz gives |<u,Rv>|≤L√ε uniformly, so η≤L√ε. Sum over scales with deterministic errors, or use errors per fixed n that tend to zero at each ordered limit. Without uniformity in u,v a small averaged matrix element does not control ||R||.

**Quantitative budget:** if r=3/4, total deterministic plus rare-field budget η≤1/8, then β≤7/8 and margin ≥1/8. These are illustrative design targets, not measured Wilson estimates. This is multiplicative in operator norm, avoiding the additive correlation error floor. A scalar recurrence with fixed additive error cannot yield an exact mass gap. A per-scale summable error does not automatically control all physical time steps.

## YM-54: scale-stable coercivity and exact H1 bridge

Assume normalized nonnegative self-adjoint transfers S_{N,p}=exp(−τH_{N,p}) for a common physical τ>0, with H≥0 and vacuum-complement reducing, and ||S_{N,p}|vac^⊥||≤β<1 for all sufficiently large p in the selected volume sequence and (for each p) all sufficiently large N. β is allowed to depend on admissible (g,C,order,T), never on l,f,v,n,N,p in those tails. The transfer itself must be identified, not defined from desired continuum spectrum.

For a normalized vacuum-centered vector w, write moments F_{N,p,w}(n)=<w,S_{N,p}^n w>. By positive spectral calculus (or apply S^{n/2} to w),
    F(n+1)≤β F(n),     F(n)≤β^n||w||².
The same inequality holds for unnormalized w. If the contracted operator instead has duration τ/2, the factor for F(n+1) is its norm squared; the block duration must be tracked.

**Limit bridge:** for each fixed n and target v, require actual vectors v_{N,p} approximating it, with ordered limits of F(n) equal to ∫exp(−nτ|E|) dμ_v of the actual reconstructed diagonal measure; include n=0 for norm convergence. Pass the inequality first in N, then along p=order(k). Since n was arbitrary, all n hold in the limit; no interchange of n with either limit. If this transfer correlation identity follows from weak convergence of genuine spectral measures, exp(−nτ|E|) is bounded continuous. But the PVM measure is not supplied simply by the upstream Wilson convergence field.

**Important specific gap:** C.Converges supplies the ordered mesh/volume limit for separated test smears of the UNSELECTED correlation T.correlation none, whereas T.reconstruction links the SELECTED phase to the ordered tube and Wightman expectations. A selected-phase construction/conditioning and transfer-to-Wightman identification are required; convergence of mixed phase smears is not evidence of the claimed diagonal spectral convergence. In particular, a mixed state may exhibit a fixed-point space different from the selected vacuum line.

For #333550 take each raw one-field vector w and center it by its vacuum component. Under W0 positive energy and unique vacuum, the removed component is exactly supported at E=0; diagonal positive-energy mass and positive-energy Laplace integral of w agree with those of its centered vector. Under the uniform contraction and limit assumptions, choose q=β (if β=0 handle separately), a=−log(β)/(2τ)>0, A=||centered w||². Then β<exp(−τa)=√β for β∈(0,1), obtaining the exact H1. For β=0 choose any q∈(0,1) and a with q<exp(−τa).
For #336178 choose integer k≥1 so β^k≤1/2 and use physical block length kτ; iteration yields the requested recursion for ALL vectors orthogonal to both one-field span and vacuum. If approximants are only proved for a dense subspace, use boundedness of exp of the generator and continuity of quadratic forms to extend; density alone does not prove a form-domain inequality.

This is a genuine conditional implication to both exact physical H1s. It leaves open the construction, two-sided norm domination, perturbation margin, and identified ordered moment limit. The equivalence of continuum semigroup coercivity with a spectral gap is not an independent solution. A lattice eigenvalue ratio β_a uniformly below 1 at one mesh-unit duration does not determine the physical gap unless time rescaling is tracked.

## YM-55: construction and nontrivial excitation

The existence target R1.H2.R1.H1 is stronger than construction of a positive transfer. Required proof obligations include:
- WilsonRegularity: logarithmic running at all p in the tail, continuous gauge-invariant finite-stencil insertions.
- C.Converges: for each separated test, suitable volumes eventually, each suitable p has its fixed-volume mesh limit, then the chosen strictly increasing volume sequence converges.
- Reconstructed: W0–W3, dense field domain, faithfulness, injective degree labels, covering and representation maps, normalized full-support phase measure, phase mixture, permutation/smoothness, analytic ordered tube, selected-phase Euclidean root and distributional Wightman boundary.
- OperatorProductExpansion, centered trace positive short-distance normalization and non-Wick exclusion.
- HasCurvatureFieldContent: exact graded admissible curvature polynomial equivalences.
- HasTranslationStressTensor: symmetric tensor, unit field, trace identity and local translation Ward identity.

**Conditional excitation route:** suppose actual vacuum-centered vectors v_{N,p} have spectral measures supported in [m,∞) with common m>0, mass ≥c>0 and energy first moment ≤K<∞. Choose M>max(m,2K/c). The tail satisfies μ(E>M)≤K/M<c/2 by Markov. Hence μ([m,M])≥c/2. If the ordered finite positive spectral measures converge weakly (against bounded continuous functions, including constants) to the identified reconstructed diagonal measure, closed-set Portmanteau through each limit gives μ_v([m,M])≥c/2. The band is compact in the one-dimensional energy marginal; its spacetime preimage need only be closed, which suffices. Thus a projection on (0,M+1) is nonzero and an integer cutoff can be taken. This is sufficient, not necessary; nonzero centered limit norm and positive energy already imply some finite positive-energy spectral mass by countable union.

Avoid duplicating the existing H3 reduction: Markov's H1 connects vacuum collapse to vanishing two-point Wightman expectations, H2 asks boundary uniqueness in orderedTube 2 to contradict TraceTest. This packet does not establish that H2. The alternative sufficient route above still requires the actual nonvanishing variance and bounded-energy witness, not generic finite examples. If seeking boundary uniqueness, derive the appropriate joint spatial/complex-time regularity, distributional convergence and growth conditions from exact Reconstructed fields, not an assumed pointwise boundary or unproven edge-of-the-wedge applicability.

## Verification and next gate

- Priority complete on paper: YM-32 and YM-33 exact scalar statements; stronger endpoint/time results.
- Priority conditional research advanced: YM-52 weighted Hilbert Schur certificate, YM-53 uniform operator error budget, YM-54 ordered moment bridge to both existing H1s, YM-55 identified finite-energy witness and reconstruction checklist.
- Formal replay is blocked locally: neither lean nor lake installed; no authenticated local gh session, and upstream parents not registered. Never describe this packet as Lean-certified.
- Test script: python3 -m unittest discover -s . -p 'test_priority.py' passed 9/9 tests; see validation.txt. Exact rational cases validate algebraic certificate logic only. Independent mathematical statement/proof audit: see independent-audit.md.
- First eligible upstream action: recheck the two parent PRs, exact child registration and desk availability; take only a free exact child target, check with the official tools/check.sh and axiom audit, then use the official batch client. Do not submit generic lemma PRs or redundant child proofs.
