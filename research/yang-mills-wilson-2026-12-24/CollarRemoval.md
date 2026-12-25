# YM-53B.6 — collar-prediction obstruction and a coarse/fine defect bridge
Ilakkuvaselvi Manoharan / LemmaPilot · December 24, 2026 (Chicago) · AI-assisted analytical research draft.

**Status:** A precise diagnostic shows why a uniform all-observable collar-prediction deficit may be too strong. A replacement coarse/fine spectral certificate, exact label-refresh comparison, and a relative posterior good-field estimate for within-chart details are established. The latter is verified analytically in the compact SU(2) kinetic reference, not for the full weak-coupling interacting Wilson cylinder. The required uniform actual coarse physical contraction and fine factorization are still open. No solution of the Yang–Mills mass gap is claimed.

## 1. A necessary test of the proposed uniform gamma

Use the previous finite-cutoff gauge-invariant ground-transformed Wilson transfer P_a, a stationary positive self-adjoint Markov contraction, pi_a its stationary law, H_a=-log(P_a)/a on the physical sector, and endpoint process X_t with t measured in lattice steps. Consider real centered normalized f_a(X_0), ||f_a||_2=1. Write r_a=<f_a,P_a f_a>. Suppose a collar observation V contains the labels Z(X_1) at the next time slice, or contains a statistic that gives an approximant g_a(V) of f_a(X_1) with L2 error <=eta_a. This is exactly a concern for revealing a temporal slab's entire intervening label history. The following is for U trivial; a conditional version holds within a joint fiber with the appropriate conditional means/norms, not automatically with the same stationary r_a.

By least squares and stationarity,
    1-||E[f_a(X_0)|V]||_2^2
      = inf_g E|f_a(X_0)-g(V)|^2
      <= (sqrt(2(1-r_a))+eta_a)^2.                                  (1.1)
Indeed use g_a and the L2 triangle inequality and E|f(X_0)-f(X_1)|^2=2(1-r_a). Thus any uniform all-observable prediction coefficient gamma_a for this collar obeys
    1-gamma_a^2 <= (sqrt(2(1-r_a))+eta_a)^2.                          (1.2)
If a normalized sequence has r_a->1 and eta_a->0, the desired uniform gamma<1 for this choice of collar is impossible. In particular, if the energy spectral measures of f_a are tight uniformly at small a, r_a=integral exp(-aE)dmu_a(E)->1 (split at M: 1-r_a<=a M+mu_a((M,infty))). A uniformly bounded first moment gives 1-r_a<=a E_mu[E]. No mass gap is needed for either assertion.

For the labels of ExactChartLabelRG of diameter <=2 kappa/sqrt(beta), an observable with coordinate Lipschitz constants L_i on its support has pointwise approximation error <=(2 kappa/sqrt(beta)) sum_i L_i by choosing representatives of the cells. For an unnormalized observable divide this error by its actual standard deviation when forming eta_a. The same approximation works for a gauge-invariant observable after a randomized spatial gauge frame, since its value is unchanged by the frame. For a normalized trace winding loop on l links, telescoping unitary products gives Lipschitz constant <=1 for each link before variance normalization. A growing physical loop can have l~1/a; local observables can also have shrinking variance. Therefore this approximation condition is substantive in the interacting continuum, and (1.2) does NOT prove that every Wilson continuum trajectory violates the gamma criterion. It establishes exactly what would obstruct the proposed collar strategy for any observable sequence meeting the two conditions. A collar with no immediately adjacent label observation is not covered by this diagnostic.

### 1.1 Exact compact SU(2) kinetic counterexample to necessity of gamma

Take the genuine single-loop kinetic transfer (spatial plaquette multipliers deleted), with group SU(2), normalized Haar, and P_beta convolution by p_beta(g)=Z_beta^{-1} exp[-beta V(g)], V(g)=1-ReTr(g)/2. This is the compact-group reference, not the four-dimensional interacting Wilson action. The class function f(g)=ReTr(g)/2 is a gauge-invariant winding-holonomy observable on a loop. Haar identifies SU(2) with the unit quaternions; its scalar coordinate f has mean zero and variance 1/4 by the sign symmetry and coordinate permutation symmetry of the Haar unit sphere. For normalized F=2 f, |F(x)-F(y)|<=2||x-y||_op. The convolution law p_beta concentrates at identity as beta->infty: V>=0, unique zero at identity and compactness imply an exponentially vanishing probability outside any fixed identity neighborhood, by comparing to a smaller positive-Haar neighborhood. It follows from bounded convergence (or splitting integration) that E|F(X_1)-F(X_0)|^2->0. The small-cell label approximation eta<=4 kappa/sqrt(beta) also tends to zero, so any collar containing the next-loop label has gamma_beta->1.

On the other hand the compact connected kinetic reference bound in MultiscaleWilsonBounds §5 proves, for beta=O(log(1/a)) and b=ceil(tau/a),
    ||P_beta^b||_centered <= exp[-c_G b/(1+beta)] ->0.
Thus even a model with full fixed-physical-duration contraction can fail the proposed uniform adjacent-label gamma estimate. This is an actual one-loop compact SU(2) calculation, not a counterexample to Yang–Mills mass gap or to the conditional estimate of ExactChartLabelRG. It shows that the previous sufficient gate is not necessary, and that pursuing a proof of it for all modes may obstruct rather than advance a solution. A collar at nonvanishing physical distance or one that discards recoverable near-time coarse information might behave differently; neither is yet certified for the interacting system.

## 2. Replace all-observable gamma by a coarse/fine physical-defect certificate

At fixed lattice cutoff let P=P_a^b on the stationary centered L2 Hilbert space, b=ceil(tau/a). It is positive self-adjoint with spectrum in [0,1]. Take endpoint label map Z on a time slice (deterministic in the auxiliary temporal gauge, or work with a fixed compatible gauge-stable projection). Define E=conditional expectation onto that label sigma algebra, Q=I-E. Use the whole auxiliary space when E does not preserve gauge invariants; if using a gauge-invariant physical restriction one must choose compatible projections or prove the estimates on the full auxiliary space and then restrict. E preserves centering. The actual endpoint-label transition is
    P_c(z,z')=Pr(Z(X_b)=z' | Z(X_0)=z).
It is the compression EPE on label functions and is positive, reversible with exact label marginal pi_Z. It is NOT assumed to be a lumpable or Markov-in-time label process; its powers need not equal compressions of longer physical transfers.

For any f define
    D(f)=||f||^2-||P f||^2=E Var(f(X_0)|X_b)
    L(f)=<f,(I-P) f>.
Since 0<=P<=I, (1-P^2)=(1-P)(1+P)<=2(1-P) in spectral order, so L(f)>=D(f)/2; also L(f)<=||f||^2. The square root of L is a seminorm (norm of (I-P)^(1/2) f).

**Coarse/fine defect bridge.** Suppose for all centered f
    L(f)>=A ||Q f||^2,   A>0,                                      (2.1)
and for all centered label functions h=Eh
    <h,(I-P_c)h> >= B ||h||^2,   B>0.                               (2.2)
Then
    L(f) >= m ||f||^2,
    m = [1/A+(1+A^(-1/2))^2/B]^(-1)>0.                             (2.3)
Proof: (2.1) gives ||Q f||<=sqrt(L(f)/A). The true physical energy of Eh equals its compressed-label energy: <Eh,(I-P)Eh>=<Eh,(I-P_c)Eh>. By (2.2), the seminorm triangle, and L(Q f)<=||Q f||^2,
    sqrt(B)||E f|| <= sqrt(L(E f))
       <= sqrt(L(f))+sqrt(L(Q f))
       <= (1+A^(-1/2)) sqrt(L(f)).
Add the squared bounds using orthogonality. No assumption that P commutes with E, no small interscale leakage hypothesis, and no diagonal-block-only inference with uncontrolled off-diagonal cancellation. The positivity of P makes the conclusion ||P||_centered<=1-m. If A,B uniform at rounded tau in the required ordered tails, spectral rounding gives a strict common bound at exact tau (e.g. sqrt(1-m) for a<=tau as before). This is a sufficient criterion, not an assertion that A,B are known. It is often weaker to prove (2.1) than to bound gamma on *all* physical observables: label functions have Qh=0, so slow holonomy modes captured by labels do not obstruct (2.1).

**Fine loss from a relative chart residual.** Let V reveal the endpoint labels of X_0 and X_b and the necessary intervening chart labels, so Z(X_0) is a function of V. If the actual conditional endpoint centered channel norm given V is <=s<1 uniformly (chart result of WeakCouplingChartRG, not the unconditioned channel), then
    D(f)>=E Var(f(X_0)|X_b,V)>=(1-s^2) E Var(f(X_0)|V).
If instead of the old gamma requirement one proves only
    E Var(f(X_0)|V) >= delta E Var(f(X_0)|Z(X_0))
                         = delta ||Q f||^2, delta>0,                 (2.4)
then A=delta(1-s^2)/2 in (2.1). This allows arbitrary prediction of the coarse label components; it no longer demands uniform uncertainty of a holonomy observable which is already nearly determined by its own endpoint labels. It is an actual within-label residual requirement, not itself established on all physical blocks. B in (2.2) is a fixed-physical-duration coarse spectral gap on the exact endpoint-label joint law, not the spectral gap of a discrete auxiliary refresh of all cylinder labels. Both parts remain separate gates.

There is an analogous conditional exterior-history version for a rectangular channel if a fine loss (1-C* C)>=A Q and a coarse *full-output* loss ||C h||^2<=(1-B)||h||^2 are known: apply the seminorm of (I-C*C)^(1/2) instead of L and obtain (2.3) for the squared-norm loss. Coarse-output compression alone cannot justify that latter hypothesis, since the rectangular output may have additional fine detail. This distinction matters for near-and-far history.

## 3. Actual Wilson local within-chart variance retention under a relative good-field test

The new residual test (2.4) can be attacked locally without controlling the global collar-prediction coefficient. Fix a block B of m distinct spatial-link/time coordinates in the finite open temporal-gauge cylinder, its own chart labels z_B and optional outside data U that are functions of the exterior pointwise configuration H and z_B (no extra restrictions on X_B). Use chart centers c_i in the cells, each diameter <=2 kappa/sqrt(beta). When conditioning on H and z_B the reference lambda_z is product restricted normalized Haar. Take any plaquette/time factor p incident to B, let l_p<=4 be its number of B coordinates, and set V(g)=1-ReTr rho(g)/h. For a unitary representation the normalized Hilbert-Schmidt norm satisfies V(g)=(1/2)||I-rho(g)||_{HS,h}^2. Replacing all B coordinates by their centers yields
    |sqrt(2 V(U_p(x,H)))-sqrt(2 V(U_p(c,H)))|
         <= ||rho(U_p(x,H))-rho(U_p(c,H))||_{HS,h}
         <= 2 kappa l_p/sqrt(beta).
The second inequality telescopes ordered unitary products, inverse included. Define good exterior histories (for this chosen center and fixed own labels) by
    beta V(U_p(c,H))<=K for ALL incident factors p.
On a good H the difference of log weights of the block conditional law relative to its constant center value is bounded by
    L_m = 12 kappa m sqrt(2K)+48 kappa^2 m.                          (3.1)
Indeed if a=sqrt(2V(center)), |a'-a|<=d, then |V(x)-V(center)|<=a d+d^2/2 (also when the difference is negative). For each factor beta times this is <=2 kappa l_p sqrt(2K)+2 kappa^2 l_p^2. Sum with t_p, using sum_p t_p l_p<=6m and sum_p t_p l_p^2<=4 sum_p t_p l_p<=24m. This uses the full Wilson spatial plaquette interactions and arbitrary exterior values on the allowed good set. Hence for the conditional block law nu_H,
    exp(-2 L_m) <= dnu_H/dlambda_z <= exp(2 L_m) on good H.         (3.2)
Normalizing a density whose log oscillation is <=2L_m gives these pointwise bounds. This constant is independent of beta, total volume, cylinder length and all selected cell centers, for the fixed m,K. It grows with m; it is not a physical-tile estimate when m diverges.

**Relative posterior bad-field gate.** Let nu be the law of X_B given z_B,U, and assume for nu-a.e. x that
    Pr(H bad | X_B=x,z_B,U) <= epsilon<1.                          (3.3)
This is a posterior bound, stronger than an average bad-field probability; it guards against concentration of the observable on a rare subset. Denote p_g=Pr(H good|z_B,U)>0. By Bayes/test functions the nonnegative measure nu_bad (H bad contribution) is <=epsilon nu. The good contribution nu_good is <=p_g exp(2 L_m) lambda_z, so
    (1-epsilon) nu <= nu_good <= p_g exp(2 L_m) lambda_z,
and hence Var_nu f <= [p_g exp(2 L_m)/(1-epsilon)] Var_lambda_z f, using the variational characterization of variance. On good H, Var_nu_H f>=exp(-2 L_m) Var_lambda_z f. Combining,
    E[Var(f(X_B)|H,z_B,U)|z_B,U]
          >= (1-epsilon) exp(-4 L_m) Var(f(X_B)|z_B,U).             (3.4)
If the right variance is finite, all comparisons hold by truncation/infimum, with the zero-variance case immediate. Integrating fibers proves a uniform within-own-label local collar loss whenever (3.3) holds uniformly. Coarsening the revealed exterior from H to a collar statistic can only increase conditional variance, so the same lower bound suffices for that observation. An individual observable depending on fixed exterior data U is treated as a function of the block inside each fiber.

This is an exact local analytical reduction of fine prediction to a **relative posterior** plaquette-tail estimate; no claim (3.3) is known for arbitrary actual weak-coupling Wilson histories/exteriores. Some fixed external constraints can force a large action. A proof for many fixed-size blocks would also need variance factorization for the actual endpoint fine law conditional on endpoint labels, with volume-independent constants and compatible gauge structure. Conditioning on the entire cylinder labels is not interchangeable with conditioning only on endpoint labels. Here m fixed removes the previous beta penalty on good fields but not the many-link physical-block problem. Estimate (3.4) alone does not establish (2.4) globally.

### 3.1 Verify the posterior gate in the compact kinetic reference (not interacting 4D)

For the stationary single-loop SU(2) convolution chain of §1.1, with two immediate temporal neighbors and U trivial, condition on X=x and its own chart z. Each neighbor relative increment has law p_beta by reversibility and stationarity (the interior chain is Markov; past and future are conditionally independent, though a union bound suffices). The compact-group Gaussian normalizer bounds in MultiscaleWilsonBounds §5 give Z_beta comparable to (1+beta)^(-3/2) for beta>=1, with constants depending only on SU(2) and its faithful representation. The lower bound follows from a ball of radius c/sqrt(beta), on which the weight is bounded below and Haar volume comparable to beta^(-3/2); upper bound follows by annuli and V comparable to squared bi-invariant distance. Thus Z_(beta/2)/Z_beta<=C uniformly for beta>=1, enlarging C for 1<=beta<=2. For K'>=0,
    p_beta(beta V>K') <= exp(-K'/2) Z_(beta/2)/Z_beta
                         <= C exp(-K'/2).
With c_z in its chart and ||rho(c_z)-rho(x)||_op<=2 kappa/sqrt(beta), the normalized Hilbert-Schmidt triangle bound gives
    sqrt(beta V(c_z y^-1)) <= sqrt(beta V(x y^-1))+sqrt(2) kappa.
For K>=8 kappa^2, a bad center temporal factor implies beta V(x y^-1)>K/4 (non-strict endpoints may use >=). Hence the probability that at least one of the two center factors is bad, conditional on any x,z, is <=2 C exp(-K/8). Choose finite K with this <1. This proves (3.3) **uniformly for the kinetic reference** and two neighbors (also with one neighbor at a free end), giving the strictly positive within-chart retention (3.4) for m=1 without the impossible all-observable gamma bound. Farther exterior history cannot change the conditional law given the immediate neighbors. Do not extend this argument to the interacting ground-state transfer: its increments are tilted by spatial plaquettes and the unknown Perron eigenfunction, and its conditional exterior fields are neither independent nor distributed as unconditioned p_beta. Nor does the argument allow extra arbitrary fixed U.

## 4. Short-range exact label dynamics — a gap comparison without hidden product approximation

Let mu be the actual finite-cylinder law (possibly a conditioned fiber with positive support on its allowed charts), z_i a label map of the physical block i, and positive weights w_i for block heat-bath updates. The blocks form a disjoint partition of the unfixed coordinates. Let g be a function of the labels and F(x)=g(Z(x)). Conditional variance monotonicity implies
    E Var(g(Z)|Z_{-i}) >= E Var(F(X)|X_{-i}),
because Z_{-i} is a function of X_{-i}. Thus if the actual fine-field block heat-bath satisfies an unconditioned approximate tensorization
    sum_i w_i E Var(F|X_{-i}) >= lambda Var_mu(F),
then the **exact label heat-bath**, whose weights are the same and whose conditional law is the actual integrated label specification, satisfies
    sum_i w_i E Var(g|Z_{-i}) >= lambda Var_muZ(g).                 (4.1)
Proof applies to pullbacks F and uses equality of their variances. This is an exact comparison without requiring label transition lumpability. In continuous Gibbs-update time the label generator has spectral gap >=lambda. It also works conditionally on outside chart labels under the corresponding fine-field variance factorization. It inherits the previous strong-coupling or separated-block conditional gap when those hypotheses hold in the specific fiber, but the actual weak-coupling short-range fine-field block variance factorization remains OPEN. In particular (4.1) is not a direct bound on the physical coarse endpoint kernel P_c of §2; a quantitative comparison with actual physical-time edges or a physical coarse conductance/correlation estimate is still needed.

One may use the standard exact finite-flow/Dirichlet comparison for P_c: if an auxiliary reversible label kernel Q_c with stationary pi_Z and centered gap lambda has Dirichlet form dominated by K times the P_c Dirichlet form for all g, then B>=lambda/K in (2.2). This follows by the variance inequality and is only useful with a proved uniform K, not a nominal correspondence of label moves. Even the existence of a uniformly mixing auxiliary label sampler would not prove the physical bound without such a comparison.

## 5. Milestone ledger — revised target, not a retreat from the physical gap

- YM-53B.6a: adjacent-label prediction obstruction (1.1)-(1.2), rigorous compact SU(2) kinetic holonomy countermodel even with strong fixed-duration contraction. **Analytic.** Uniform gamma for the full interacting Wilson law is neither established nor disproved; a proof would have to avoid the diagnosed predicting-observable sequences.
- YM-53B.6b: coarse/fine physical-defect comparison (2.3), and within-label residual criterion (2.4) replacing uniform all-observable gamma. **Analytic sufficient theorem**, no off-diagonal smallness assumed once both proper quadratic-form bounds hold.
- YM-53B.6c: actual Wilson local center-action perturbation and conditional variance loss (3.1)-(3.4) under uniform posterior rare-field slack; posterior gate proved in compact single-loop kinetic reference only. **Analytic conditional result and exact reference theorem.** Actual interacting posterior estimates and global within-label variance factorization still OPEN.
- YM-53B.6d: exact label heat-bath spectral-gap inheritance (4.1) and physical coarse Dirichlet comparison. **Analytic.** Actual short-range weak-coupling label gap and comparison to physical P_c remain OPEN. Center-neutral/charged and other collective modes must be controlled in P_c itself, not discarded via chart conditioning.
- YM-53B.6e: prove the global weak-coupling within-label residual delta and fixed-duration exact coarse endpoint gap B, with uniform constants; then use (2.3). Alternative replace near-time collars by observations preserving sufficient physical variance. **OPEN.**
- YM-54/55 continuum reconstruction and spectral correspondence, and YM-32/33 registered H2 targets, remain independent obligations.

The finite exact-arithmetic regressions check two-level defect comparison including a noncommuting finite form, rank-one mixing counterexample to diagonal-only estimates, nearest-label prediction and fast elapsed-time kinetic-chain surrogate, local action/relative posterior variance inequalities, a rare-posterior countermodel, and the exact label heat-bath comparison. These are algebraic/finite certificates, not SU(N) four-dimensional numerical data. The compact kinetic-reference proof above is analytic. CollarRemovalScalar.lean verifies division-free arithmetic consequences only, not the physical estimates. No statement of novelty or independent review.

Background: [Clay Mathematics Institute Yang–Mills & Mass Gap problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/). Standard conditional-variance monotonicity, compact convolution and quadratic-form comparisons are proved or specified here. No external source is claimed to prove the remaining interacting continuum bounds.
