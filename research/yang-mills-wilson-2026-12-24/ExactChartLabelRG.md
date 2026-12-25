# YM-53B.5 — exact chart-label interaction tails, collar screening, and collective holonomy sectors
Ilakkuvaselvi Manoharan / LemmaPilot · December 24, 2026 · AI-assisted analytical research draft.

**Scope.** A nonperturbative bound on the *exact integrated* chart-label specification at all beta>0, and a uniform physical-scale exterior-screening theorem **conditional on the intervening chart-label collar**. A separate exact center-charge decomposition and finite-cutoff sector bound are proved. Neither the unconditioned label dynamics nor the four-dimensional continuum mass gap is established. The proofs are author-side and await mathematical review.

## 1. Setup: retain the Wilson interaction, integrate the fine chart variables exactly
Use the finite open temporal-gauge cylinder, with variables x_i in a compact matrix group G, spatial periodic sides >=3, and normalized Haar measure. Spatial plaquette log factors and temporal factors are
    F_p = beta t_p (Re Tr rho(U_p)/h - 1).
Here t_p=1 except half spatial weights on the two free ends, h=dim rho, and each factor has distinct coordinates. Define symmetric M_ij=sum_{p containing i,j} t_p for i!=j, M_ii=0. The row and column sums are <=14 by the four spatial plaquettes and two temporal factors per spatial link. Fixed coordinates can only reduce active interactions. Write d_R(g,h)=||rho(g)-rho(h)||_op. The exact mixed-difference inequality of WeakCouplingChartRG.md is
    |Delta_i Delta_j F| <= beta M_ij d_R(x_i,x'_i) d_R(x_j,x'_j),
where F=sum_p F_p. It is valid at arbitrary center fields.

Choose kappa>0 with alpha=14 kappa^2<1/2 and partition each unfixed link's group into finitely many Borel cells of positive Haar measure (discard null cells), each of diameter <=2 kappa/sqrt(beta). The cells need not have equal mass. Fix any subset of link coordinates and/or chart labels as prescribed below. Put A=kappa^2 M and
    S=sum_{n>=1} A^n.
This is a nonnegative symmetric envelope on the entire finite cylinder, with row/column sums <=alpha/(1-alpha), and S_ij <= sum_{n>=d(i,j)} (A^n)_ij where d is factor-graph distance. No approximation to the exact Wilson action is made.

## 2. Covariance comparison inside product charts
Let H be the hidden link coordinates, each restricted to its prescribed positive-Haar chart. Condition the remaining coordinates at fixed values. The same comparison applies to convex mixtures of Wilson log-actions at several choices of these fixed values: each hidden-coordinate mixed-difference bound is preserved. For hidden i,j, the single-site conditional TV differences are dominated by
    D_ij=beta d_i d_j M_ij/4 <= A_ij
where d_i is the actual cell diameter and D_ii=0. Indeed take the log-likelihood-ratio oscillation and the cross-ratio/TV lemma of PhysicalScaleBlocks.md. Row/column sums are <=alpha. The product reference is restricted normalized Haar; arbitrary one-coordinate tilts with positive bounded density do not change the mixed differences.

We need a *bilinear* oscillation covariance bound, not merely a norm bound on separated supports. For a bounded real f on H let delta_i(f) denote its coordinate oscillation (use ordinary sup for the continuous functions used below; bounded representatives may be chosen). Let E_i be conditional expectation over coordinate i, given the other coordinates in H. If N=|H|>0, the random-scan operator P=(1/N)sum_i E_i is self-adjoint Markov on the chart law. Changing only j gives delta_j(E_i f)<=delta_j(f)+D_ij delta_i(f) for i!=j; delta_i(E_i f)=0. Thus, componentwise,
    delta(P f) <= B delta(f),  B=(1-1/N)I+D^T/N.
Since D symmetric, max row sum of B <=1-(1-alpha)/N<1. The total oscillation of P^n f tends to zero by summing coordinate oscillations, and the mean remains fixed, so P^n f tends uniformly to E f. For bounded f,g the telescoping identity is
    Cov(f,g)=sum_{n>=0} <f,(I-P)P^n g>.
For each coordinate,
    <f,(I-E_i)h> = E[Cov(f,h | other coordinates)],
whose absolute value is <= delta_i(f) delta_i(h)/4 by the range-variance bound (a random variable in [l,u] has variance <=(u-l)^2/4) and Cauchy-Schwarz. Summing the geometric series yields
    |Cov(f,g)| <= (1/4) delta(f)^T (I-D)^(-1) delta(g).              (2.1)
Indeed (1/N)sum B^n=(I-D)^(-1). No mixing rate uniform in N was required for this derivation; the oscillation prefactor cancels after summing. For H empty the covariance vanishes. This is the finite-product form of a standard Dobrushin/Follmer covariance estimate; the argument is included to specify constants and applicability to the interpolated chart measures.

## 3. Exact integrated boundary action: the key new estimate

Let H be the hidden coordinates restricted to prescribed charts, with other coordinates fixed as parameters x. Define
    L(x)=log integral exp(F(x,y_H)) product_{k in H} Haar|cell_k(dy_k)
with normalized restricted Haars. Unnormalized restriction adds a fixed constant independent of x. The following bound is uniform in hidden label assignments and any additional fixed exterior values.

Take boundary coordinates i,j not in H and two possible values of each, all other boundary coordinates fixed. Write Delta_i=d_R(x_i,x'_i), Delta_j=d_R(x_j,x'_j). Then
    |Delta_i^disc Delta_j^disc L|
        <= (beta/kappa^2) Delta_i Delta_j S_ij.                     (3.1)

Proof. Let F_uv(y) be the four Wilson log-actions at the two parameter choices. Interpolate by their convex bilinear combination
    F(s,t)=(1-s)(1-t)F_00+s(1-t)F_10+(1-s)t F_01+st F_11.
For 0<=s,t<=1 its hidden conditional influences are still dominated by D of §2. Differentiating the log integral (bounded finite-cutoff integrands and derivatives justify differentiation under the integral) gives
    partial_s partial_t L(s,t)
      = E_st[partial_s partial_t F] + Cov_st(partial_s F,partial_t F).
The direct term has absolute value <=beta Delta_i Delta_j M_ij. The derivative partial_s F is a convex combination of two differences at i, hence for k in H
    delta_k(partial_s F) <= beta Delta_i d_k M_ik
                         <= 2 kappa sqrt(beta) Delta_i M_ik,
and analogously for partial_t F. This uses the actual ordered-product mixed difference even for noncommuting links or inverse slots. By (2.1) its covariance is bounded by
    kappa^2 beta Delta_i Delta_j M_iH (I-D)^(-1) M_Hj.
All matrices are nonnegative and D<=A_HH, so the coefficient of beta Delta_i Delta_j is bounded by
    M_ij + kappa^2 sum_{n>=0} M_iH A_HH^n M_Hj
      <= (1/kappa^2) sum_{n>=1}(A^n)_ij.
The inequality follows by allowing all intermediate vertices in the original graph rather than only H; the n=1 term is the direct M_ij. Integrate the mixed derivative over the unit square to prove (3.1). This is an exact bound for log partition functions, *not* a Taylor truncation, cluster expansion, or a fitted effective Wilson action. The divergence of the prefactor beta for full-size jumps will matter at short distances.

### 3.1 Exact label specification, not the conditioned fine-link channel
For the full vector of chart labels z, the exact label weight is
    W_eff(z)=integral_{product cells z} exp(F(x)) product Haar(dx)>0.
Fix all labels except i,j. Apply (3.1) after integrating those other cells; for fixed x_i,x_j denote the resulting positive kernel by K. Its cross-ratio between arbitrary endpoint values is at most exp(4 beta S_ij/kappa^2), since d_R<=2. Integrating the inequality
    K(x,y)K(x',y') <= exp(D_ij^label) K(x,y')K(x',y)
over four independently restricted Haar measures on the four chosen cells proves the same cross-ratio for W_eff. No factors involving the cell Haar masses remain in the cross-ratio. Therefore
    D_ij^label <= (4 beta/kappa^2) S_ij,
    c_ij^label <= tanh(beta S_ij/kappa^2) <= beta S_ij/kappa^2.       (3.2)
Here c_ij^label is the full conditional single-label TV influence for arbitrary changes in j, with all other labels fixed, not a bound only for neighboring cell centers.

For every R>=1 the *tail* of this exact symmetric domination is
    sup_i sum_{j:d(i,j)>=R} c_ij^label
       <= (beta/kappa^2) alpha^R/(1-alpha),                         (3.3)
and the same bound holds for column sums of the dominating envelope. Proof: the corresponding entries of A^n vanish for n<R and each row/column sum of A^n is <=alpha^n. There is no number-of-links factor. This establishes absolute spatial-temporal influence-tail control for the actual integrated chart-label law, even at weak coupling. It does NOT imply Dobrushin uniqueness for that law: at R=1 the upper bound grows like beta, and the short-range core may be strongly coupled. Decimation over unfixed labels is not the same as integration within a prescribed chart; (3.3) cannot be applied to those further marginals without another argument.

## 4. Uniform conditional physical-block and exterior-history screening
Let I and J be disjoint sets of coordinates, at original graph separation >=R>=1. Condition on prescribed chart labels for every remaining unfixed coordinate H (also allow arbitrary additional fixed pointwise exterior coordinates). x_I,x_J may range over the whole compact group for each coordinate, without chart restrictions. By telescoping a mixed difference of L between arbitrary pairs x_I,x'_I and x_J,x'_J, (3.1) yields
    |L(x_I,x_J)-L(x'_I,x_J)-L(x_I,x'_J)+L(x'_I,x'_J)|
      <= (4 beta/kappa^2) sum_{i in I,j in J} S_ij
      <= (4 beta/kappa^2) min(|I|,|J|) alpha^R/(1-alpha).           (4.1)
For the telescoping, change I coordinates one at a time, then J coordinates one at a time in each difference; intermediate boundary values remain arbitrary and hidden cells remain fixed. The cross-ratio lemma of PhysicalScaleBlocks upgrades this bound to a centered L2 norm for the joint conditional law:
    ||C_{I,J | labels_H}||_centered
      <= tanh[(beta/kappa^2) min(|I|,|J|) alpha^R/(1-alpha)]
      <= min(1,(beta/kappa^2) |I| alpha^R/(1-alpha)).              (4.2)
It applies to every centered observable supported on I, including collective products/Wilson loops and holonomy functions; projections to label variables or gauge-invariant observables on I,J cannot increase maximal correlation. It is a bound for the entire J history, not a sum of pairwise correlations of its observables. It is uniform over the conditioned label assignments and arbitrary fixed coordinates. In particular one need not restrict *any* links in I or J to small charts.

Choose kappa=1/8, alpha=7/32. Then the argument of tanh in (4.2) is at most
    (2048/25) beta |I| (7/32)^R.
For any prescribed 0<s<1 choose integer R>=1 with
    (beta/kappa^2) |I| alpha^R/(1-alpha) <= s.
This suffices for ||C||<=s (indeed <=tanh(s)). Equivalently R at least the ceiling of log(beta |I|/(kappa^2(1-alpha)s))/log(1/alpha), with minimum 1. For a physical support containing at most C a^{-m} links at mesh a, and beta=O(log(1/a)), this is O(log(1/a)) lattice steps at fixed C,m. Its physical width aR tends to zero. The conclusion holds for all sufficiently small a, uniformly in the size and time length of the remote exterior J. For arbitrary growing support use its actual |I| in R. A global loop wrapping a spatial period can use the bound in the ordered limit (first mesh at fixed period); the sufficient R may depend on that period, so this is not a simultaneous volume-independent collar thickness for unlimited wrapping loops.

**Collar interpretation:** take J to be every unfixed coordinate at graph distance >=R from I, and H the intervening unfixed collar. Reveal its chart labels, not all its fine coordinates; then even the entire remote exterior history satisfies (4.2). Equivalently, for the effective label law, retain the labels on I and J and condition all intervening labels. Arbitrarily large blocks on each temporal end of a slab obey this estimate with the intervening history labels given, e.g. R=b for slices b time steps apart. These are uniform conditional screening/contraction theorems for the exact interacting measure and exact label law. They do NOT provide the original physical endpoint norm or original exterior-history screening conditional only on outside time-zero data. Taking other labels away can transmit a slow collective mode.

### 4.1 A uniform spectral gap for a separated-block label refresh (auxiliary RG dynamics)

This yields a stronger statement directly about the *exact label measure*. Choose any family of nonempty disjoint retained coordinate blocks I_1,...,I_m, each containing at most M_block links, with every pair separated by graph distance >=R. Condition on all chart labels outside their union, and allow the full configuration of labels in each retained block to vary freely. Treat a block label configuration as one finite-valued coordinate. For conditional block i, change the configuration of block j only. Apply the telescoped mixed cross-ratio estimate (4.1) and integrate the four endpoint cell products as in §3.1, with all remaining labels given. Its total variation influence is dominated by the symmetric block matrix
    D^block_ij = (beta/kappa^2) sum_{u in I_i, v in I_j} S_uv,   i!=j,
    D^block_ii=0.
Because of separation and disjointness, every row and column sum is bounded by
    t_R = (beta/kappa^2) M_block alpha^R/(1-alpha).
Unlike the unconditioned nearest-neighbor label specification, this *conditional separated-block* law satisfies a uniform Dobrushin bound when the collar width is chosen with t_R<1. It retains collective labels of a whole physical block; no need to require each retained label to be near the others' centers. The estimate is independent of the number of retained blocks or their label alphabets.

For the random-scan block heat-bath P_B=(1/m) sum_i E_i of this exact conditional label law, the oscillation argument of §2 gives max_i delta_i(P_B f)<=(1-(1-t_R)/m) max_i delta_i(f). The state space is finite with positive mass on every block-label combination, and P_B is positive self-adjoint as an average of conditional projections. Every centered nonzero eigenfunction has nonzero max coordinate oscillation, so every eigenvalue on the centered subspace is <=1-(1-t_R)/m. Hence for the rate-one-per-block continuous-time refresh generator L_B=sum_i(E_i-I), its spectral gap is at least 1-t_R and
    ||exp(t L_B)||_centered <= exp[-(1-t_R)t].
Thus t_R<=1/4, for instance, gives a rate >=3/4 uniformly for polynomially sized physical blocks with the logarithmic lattice collar. The time t is auxiliary Gibbs-update time, NOT Euclidean Yang-Mills time; the result does not compare this auxiliary generator to the physical transfer. Conditioning on all guard labels remains essential, and combining different block colors would require a uniform variance factorization for the *unconditioned* exact label measure. It would be invalid to identify this conditional label refresh spectral gap with the requested physical mass gap.

## 5. Gauge-invariant use of chart conditioning and collective holonomies
The auxiliary temporal-gauge measure is invariant under simultaneous (time-independent) spatial gauge transformations. Ordinary product charts are not individually gauge invariant. To make the auxiliary conditioning prescription gauge-orbit invariant in distribution, sample an independent Haar spatial gauge frame H_g and apply the fixed product charts to Y=H_g.x. The law of Y is the same Wilson law and is independent of H_g; for any gauge-invariant observable f(x) supported on I, f(Y)=f(x). For each fixed x the distribution of the resulting label observation depends only on the spatial gauge orbit of x, because right multiplication of H_g by a fixed gauge transformation preserves Haar. Thus (4.2) can be used for gauge-invariant endpoint and exterior observables conditioned on a randomized gauge-orbit-invariant collar observation. This is not a deterministic gauge-invariant block-variable construction or a claim that the labels reveal no physical information. Arbitrary extra gauge-invariant boundary constraints that couple hidden coordinates are not automatically product-chart conditions. When conditioning on exact fixed coordinates, use the chart comparison in that chosen frame; no invariance of such a fiber is assumed.

### 5.1 Center-charge sectors of the actual Wilson transfer
For any nontrivial finite center Z(G), choose a spatial direction and one transverse cut on a periodic spatial torus. For z in Z(G), multiply every positively oriented link crossing that cut by z, simultaneously at every time; reverse oriented links transform inversely. Each spatial plaquette sees zero net cut crossing, so its central factors cancel; each temporal factor compares identically twisted links on two adjacent time slices, hence unchanged. Haar is preserved. A winding holonomy is multiplied by z (or z^{-1} for reverse winding), while contractible loops are invariant. This is an exact symmetry, not ordinary periodic site gauge equivalence. For center-trivial groups this sector construction is vacuous but (4.1)-(4.2) still apply to arbitrary holonomy observables.

If desired use a finite center-equivariant chart partition: finite center left multiplication is free, isometric in d_R, and permutes Haar. Choose a Borel fundamental domain (e.g. least point by lexicographic order of faithful matrix entries in each finite orbit), partition it into cells of the required diameter, discard null cells, and take all center translates. Each cut twist permutes these partition labels, so the exact label weight W_eff is invariant under the induced simultaneous twist on all time slices. Conditional on a finite non-null orbit of the entire label configuration, the orientation is uniform. This is an exact effective-label symmetry, not a statement that time-separated twist orientations are independent.

On the gauge-invariant finite-cutoff Hilbert space the transfer commutes with the unitary center twist. Its positive simple ground state is invariant by uniqueness and Haar invariance. The normalized ground-transformed P therefore commutes with the twist and the stationary law pi is invariant. Character projections give orthogonal invariant sectors for this finite abelian symmetry; each nontrivial character sector is orthogonal to constants. This distinguishes a genuine collective holonomy degree of freedom from an arbitrary local chart label.

An explicit **finite-cutoff charge-sector bound** follows from the actual kernel, without dropping a plaquette. For a slice let m_cut be the number of spatial links crossing the chosen cut. For each z, W(ty)=W(y) under the twist t, and replacing y by ty changes only m_cut temporal kinetic factors in the last one-step slab kernel. Each factor is in [exp(-2 beta),1]. Centrality commutes with the gauge projection, and the ground state is invariant. The comparison
    P^b(x,dy)/P^b(x,d(ty)) >= exp(-2 beta m_cut)=delta
as a density relative to pi holds for b>=1 by pointwise last-step comparison and integration of previous steps. More precisely p_b(x,y)>=delta p_b(x,ty) for every z and y. Average over z to obtain P^b >= delta P^b A_Z as nonnegative kernels, with A_Z the uniform output-twist averaging projection. Both P^b and P^b A_Z are stationary Markov operators. For delta<1,
    P^b = delta P^b A_Z+(1-delta)R
with stationary Markov R, hence ||R||_2<=1 by Jensen. On the nontrivial center-charge sectors A_Z f=0 and
    ||P^b f||_2 <= (1-exp(-2 beta m_cut)) ||f||_2.                 (5.1)
When delta=1 the same conclusion follows directly (the difference nonnegative with zero row integral). This bounds nontrivial center-charge states only. At a fixed physical cross-sectional area, m_cut grows as a^{-2}; at logarithmic beta the particular delta decays. Uniform center-sector tunneling remains open; symmetry or uniform orientation alone cannot prove it. Center-neutral collective modes are not controlled by (5.1). Do not infer confinement or the absence/presence of a continuum mass gap from this finite calculation.

## 6. What remains when removing the collar — a precise one-sided gate
Let U be any fixed conditioning data for which the chart-fiber construction applies, V the collar observation above, X the local or winding-holonomy support, Y the remote exterior history. Suppose the centered conditional norm for X to Y given (U,V) is <=s<1 uniformly. For every allowed f(X), by monotonicity of conditional variance,
    E Var(f|U,Y) >= E Var(f|U,Y,V)
                  >= (1-s^2) E Var(f|U,V).
Define the collar prediction coefficient gamma by the relative bound
    E |E[f|U,V]-E[f|U]|^2 <= gamma^2 E Var(f|U) for all allowed f.
Then the preceding loss inequality and total variance imply
    ||C_{X,Y|U}||_centered^2 <= 1-(1-s^2)(1-gamma^2)
                              = s^2+(1-s^2) gamma^2.             (6.1)
The notation denotes the operator between conditional-centered subspaces in the joint L2 law including U; a uniform fiberwise statement follows if gamma holds fiberwise. If gamma<1 uniformly this removes the collar and controls the full exterior history or endpoint channel. This is a one-sided alternative to the posterior-mean angle criterion in WeakCouplingChartRG: it suffices to prove that the intervening randomized label collar does not almost determine any centered physical observable. If the original Y includes the near collar coordinates, (4.2) concerns only the remote part; (6.1) for remote Y does not by itself bound the full near-and-far history. All near physical history remains an explicit obligation. The free-end-to-ground-state limit can be taken at each fixed cutoff for actual endpoint inequalities with uniform constants as in PhysicalScaleBlocks; we do not pass a chart observation to the continuum without justification.

**Why the remaining gate is substantive:** for b>=2, take the positive stationary two-state Markov chain with flip probability 1/b^2 on a length-b history. Its exact Gibbs specification has only nearest-neighbor interactions; direct label-influence tails vanish beyond distance one. It is symmetric under sign flip and the stationary orientation is uniform. Conditional on intermediate states the endpoints are independent. Nevertheless the unconditioned centered endpoint norm is (1-2/b^2)^b >= 1-2/b ->1, by the elementary Bernoulli inequality. This counterexample is not a Yang-Mills configuration; it shows even perfect conditional screening, exact finite-range label interactions and center-like symmetry cannot establish unconditioned physical-time contraction without a uniform bound on short-range collective modes. In the Wilson setting the factor beta in (3.2) is precisely where this issue is not controlled. No probability-of-rare-sector shortcut can replace a relative variance estimate.

## 7. Milestone ledger
- YM-53B.5a: exact integrated log action mixed bound (3.1), full conditional label influence (3.2) and uniform long-distance tail (3.3). **Analytic; for the actual Wilson cylinder, arbitrary beta>0.** Short-range label contraction not established.
- YM-53B.5b: exact collar-conditioned block/exterior-history operator estimate (4.2), physical collar width tends to zero for polynomially sized supports, all supported holonomy observables included; uniform spectral gap for separated-block conditional label refresh in auxiliary Gibbs time (§4.1). **Analytic, conditional on intervening labels.**
- YM-53B.5c: randomized gauge-orbit-invariant observation, center-equivariant label symmetry, exact finite-cutoff center-charge transfer estimate (5.1). **Analytic; no uniform center-sector bound.**
- YM-53B.5d: one-sided relative collar-prediction removal criterion (6.1), and explicit countermodel to treating tail/conditional screening as full gap. **Analytic sufficient criterion.**
- YM-53B.5e: prove uniform short-range renormalized label contraction, collar-prediction slack for actual physical observables and the near exterior history, including center-neutral and other relevant topological modes. **OPEN**. The full scale-leakage budget and actual full-volume physical contraction remain open. This is not a claim that the chosen collar criterion is necessary or that it holds.
- YM-54/55: ordered selected-phase identification, continuum reconstruction, and required nontrivial excitation remain open in this research program. YM-32/33 staged exact proof sources unchanged; upstream registration and checker eligibility independent.

Test source test_label_rg.py certifies finite exact-arithmetic path resolvents, finite SU(2) two-point integrated Wilson temporal/spatial chain weights with rational exponential enclosures, collar budgets, finite twist symmetry/character witnesses, and countermodels. These are not Haar-integral four-dimensional experiments. LabelRGScalar.lean contains division-free scalar implications only. Exact CI scope and evidence are recorded separately; no independent reviewer or upstream certification of the analytic estimates is asserted.

Background: H. Follmer, *A covariance estimate for Gibbs measures*, J. Funct. Anal. 46(3), 387–395 (1982), doi:10.1016/0022-1236(82)90053-2; P. Rebeschini and R. van Handel, *Comparison Theorems for Gibbs Measures*, https://web.math.princeton.edu/~rvan/dobrushin130819.pdf. The finite-product comparison proof is reproduced above. See [Clay's problem statement](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) for the open existence and mass gap objective. No novelty claim for standard comparison or center-symmetry facts, and no claim that these references resolve the unproved coarse bounds.
