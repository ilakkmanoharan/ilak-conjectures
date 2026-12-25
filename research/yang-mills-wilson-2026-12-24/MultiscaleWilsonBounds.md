# YM-52B/53B: an exact decimation bound and the weak-coupling renormalization gate
Ilakkuvaselvi Manoharan · LemmaPilot · December 24, 2026. AI-assisted analytic research draft. Theorems below distinguish the actual Wilson strong-coupling regime, the decoupled kinetic reference, and a conditional multiscale criterion. No proof of a uniform interacting four-dimensional continuum gap is claimed.

## 1. Conditional influence instead of entire-tile likelihood

Consider the finite open temporal-gauge cylinder of PhysicalScaleBlocks.md. Its law has positive Haar density proportional to products of temporal link weights and spatial plaquette weights (half weights on the two end slices). A variable is one spatial link at one time. The graph joins variables appearing together in a factor. Assume ordinary periodic spatial sides of at least three lattice sites; arbitrary fixed exterior variables and time-end tilts induced by the same cylinder are handled by conditioning, not by adding arbitrary spatially nonlocal potentials. Let m_ij be the sum of the exponents of factors containing both coordinates i and j (half plaquettes count by 1/2).

The conditional density of coordinate i given all others changes, when only j changes, by a likelihood ratio whose log oscillation is <= 4 beta m_ij: the four log-factor terms each lie in an interval of length 2 beta, and the difference of two differences lies in [-4 beta,4 beta] per shared factor. Normalization cancels from the cross-ratio. The sharp elementary TV estimate proved in PhysicalScaleBlocks §3 implies
    c_ij <= tanh(beta m_ij) <= beta m_ij.
Use the symmetric nonnegative domination matrix D_ij=beta m_ij for i != j and D_ii=0. Each spatial link belongs to four spatial plaquettes, each with at most three other links, and two temporal factors, each with one other link. Thus
    max_i sum_j D_ij = max_j sum_i D_ij <= alpha := 14 beta.
This overcounts rather than undercounts interactions at physical boundaries. Conditioning on any subset freezes coordinates and only decreases available rows/columns. Individual conditional TV control does not by itself imply an operator-norm bound on a macroscopic joint channel; the next lemma supplies that missing step.

## 2. Exact comparison after integrating hidden variables

Lemma (finite positive Gibbs comparison). On a finite product of compact groups (or finite state spaces), let a positive continuous Gibbs density have single-coordinate conditional TV differences dominated by a symmetric D with row sums <=alpha<1. Fix any additional coordinates. Take disjoint coordinate sets A,B, and condition on B. Write F for all unfixed coordinates other than B, including A. If only coordinate j in B changes, then for every bounded real f on A,
    | E[f | B=x] - E[f | B=x'] |
       <= sum_{i in A} delta_i(f) [(I-D_FF)^(-1) D_Fj]_i,
where delta_i(f) is the supremum of |f(u)-f(v)| over configurations differing only in i. The estimate holds for arbitrary assignments of the fixed coordinates; the conditional versions are obtained by integrating positive densities.

Proof. Start two configurations of F with their respective conditional Gibbs marginals. Couple random-scan heat-bath updates using maximal coupling of the coordinate conditional probabilities. With positive continuous densities relative to product Haar, the common-minimum-density construction gives a measurable coupling. If p_i(t) is the mismatch probability, triangle inequality under coordinate-by-coordinate changes gives
    p(t+1) <= [(1-1/|F|) I + D_FF/|F|] p(t) + D_Fj/|F|.
Each marginal remains its Gibbs law. The matrix in brackets has maximum row sum <=1-(1-alpha)/|F|<1. Iteration and convergence of the nonnegative geometric series give limsup p_i(t) <= [(I-D_FF)^(-1)D_Fj]_i. Telescoping f over mismatched coordinates gives the displayed estimate because the expected difference of the two marginal f values is time independent. No finite Gibbs-chain mixing theorem or assumed spectral gap is used. The empty-F case is trivial.

The entry on the right counts D-weighted paths starting at i, moving through F until reaching j. It is bounded entrywise by sum_{n>=1} (D^n)_ij. If the original factor-graph distance between A and B is >=d, all contributing paths have length >=d. The sum of each row AND each column of the restricted path matrix is at most
    eta_d := alpha^d/(1-alpha).
Indeed D^n has row and column sums <=alpha^n. For the conditional expectation C:f(A)->E[f(A)|B], this proves
    max_{j in B} delta_j(Cf) <= eta_d max_{i in A} delta_i(f).
The reverse channel C* is conditional expectation from B to A under the same joint law and satisfies the same estimate. Integrating out arbitrary hidden sites costs no factor proportional to |A| or |B|.

### Upgrade to maximal correlation

The operator C*C on L2(A) with the actual conditional marginal is positive, self-adjoint and constant-preserving. For bounded centered real f, iterate the coordinate oscillation estimate:
    max_i delta_i((C*C)^n f) <= eta_d^(2n) max_i delta_i(f).
A function on the finite product A has total oscillation <= |A| max_i delta_i, by a coordinate telescoping path. Centering gives an essential supremum bounded by that total oscillation. Consequently
    0 <= <f,(C*C)^n f> <= ||f||_1 |A| max_i delta_i(f) eta_d^(2n).
The factor |A| occurs only in this fixed-cutoff moment prefactor, not in the exponential rate. If eta_d<1 then positive spectral mass above eta_d² is impossible (take nth roots); bounded centered functions are dense, hence
    ||C||_centered <= min(1, eta_d).
For eta_d=0 the same oscillation argument gives zero. Real and imaginary parts give the complex result. This is a Hilbert-space bound for ALL centered functions, not just single-link observables. It uses both row AND column control; nonsymmetric row-only domination is not sufficient for this proof.

## 3. Consequences for the actual interacting Wilson measure (restricted beta)

Choose beta<=beta0<1/28, so alpha0=14 beta0<1/2. Then s0=alpha0/(1-alpha0)<1. On every finite free-end cylinder, spatial volume, cutoff and allowed fixed exterior configuration:

* Slab endpoints X_0, X_b are at graph distance at least b. The centered norm of the actual endpoint channel is <= min(1,alpha0^b/(1-alpha0)). Likewise for any conditioned physical tile; no tile-link-count penalty. This holds even before grouping colors.
* For U_c the time-zero exterior of a color, condition on U_c. The retained tile variables A at time zero and additional exterior histories H_c \ U_c are disjoint, and have distance >=1; the comparison remains valid when all U_c coordinates are fixed. Hence the actual screening coefficient obeys s<=s0 uniformly. Integrating the conditional norm estimate over U_c gives E|E[f|H_c]-E[f|U_c]|² <= s0² E Var(f|U_c).
* For each split of two disjoint sets of colors with exterior time-zero data fixed, compare these two child variable sets with the rest of the time histories integrated. Their distance is >=1 and their centered correlation <=s0. Therefore the recursive projection angle rho<=s0 and there is no exceptional-history allowance needed (epsilon=0).

The direct endpoint estimate is stronger here than composing screening and color certificates. It gives an interacting Wilson *high-temperature/strong-coupling lattice* contraction uniform in both the cutoff volume and number of links. For b=ceil(tau/a) with a<=tau, b>=1 and q<=s0<1 (indeed q falls exponentially in b). At fixed cutoff the finite-cylinder laws converge to the stationary ground-transformed transfer law as in PhysicalScaleBlocks §2. Comparing conditional residual energies by the uniformly convergent positive densities passes the inequalities to that law, and the spectral rounding argument gives a uniform bound at exact tau on the gauge-invariant sector. This does not produce a continuum Yang–Mills theory: in the physically relevant asymptotically-free non-Abelian scaling beta grows, not stays below beta0. The strong-coupling inequality cannot be used along that trajectory.

## 4. Genuine decimation: influence becomes small at separated retained coordinates

Let S be a retained set of coordinates (for example a sublattice of pairwise original graph separation >=ell). Integrate everything not retained. For a conditional marginal at retained coordinate i with every other retained coordinate fixed, changing only j has TV influence bounded by the path entry in §2: use f=indicator of an arbitrary measurable set of i, so delta_i(f)<=1. Consequently the effective influence matrix of the exact marginal law is dominated by the symmetric matrix with zero diagonal and entries
    D_eff,ij = sum_{n>=ell}(D^n)_ij, i,j in S, i!=j.
Its row/column sums are <=alpha^ell/(1-alpha). This is an exact nonperturbative decimation estimate; repeated application can use each effective graph and its new bound, provided the chosen separation is measured in that graph. The effective graph may become dense (all retained sites may interact after integration), so one must retain a weighted distance or long-range influence envelope rather than assume nearest-neighbor structure at the next decimation. No replacement of the marginal by a nearest-neighbor Wilson action is made.

For gauge-invariant observables, link-coordinate sigma algebras or gauge-covariant block variables with stable sigma algebras yield compatible projections. Retaining unprojected link variables here is a mathematically valid auxiliary estimate; retaining only a sparse collection is not a proof for all gauge-invariant fine observables.

## 5. Weak-coupling kinetic reference: remove the tile penalty even as beta grows

A second theorem isolates *exactly which interacting term is lost in the easy kinetic comparison*. Let G be a connected compact Lie group of dimension d_G with faithful smooth unitary representation R of dimension h. Use a bi-invariant Riemannian distance d_Geod. Let V(g)=1-ReTr R(g)/h and w_beta(g)=exp(-beta V(g)). On a nontrivial G, there exist strictly positive constants c,C,delta0 depending only on G,R and the metric with
    c dist(e,g)^2 <= V(g) <= C dist(e,g)^2.
Near e this follows by Taylor expansion of the faithful differential (a positive definite quadratic form); away from e, faithfulness and compactness give positive minimum and finite ratios. For delta=delta0/sqrt(1+beta), Haar normalizer Z_beta=int w_beta is <=C0 delta^d_G. To see this use local Haar ball volumes comparable to r^d_G and annuli of width delta, summing polynomial volume bounds times exp(-c beta k² delta²); for beta>=1 the Gaussian sum is uniform, and beta<=1 is absorbed in C0. Equivalently integrate a radial Gaussian density in finitely many metric charts. On the ball of radius delta, w_beta>=exp(-C delta0²), hence the normalized convolution law p_beta>=c0 delta^(-d_G) there.

For f in L2(Haar) let F(g)=||R_g f-f||_2², where R_g now denotes right translation, not the representation. Norms are Haar-invariant. For g of distance <=delta/2 from e, for each h in B(delta/2) the decomposition g=h(h^-1g), triangle inequality and (u+v)^2<=2u²+2v² give
    F(g) <= 2 F(h)+2 F(h^-1g).
Integrate over h and use h^-1g in B(delta) and Haar-invariance of that substitution:
    sup_{g in B(delta/2)} F(g) <= 4/|B(delta/2)| int_{B(delta)} F.
Every g in connected G is a product of at most L<=C1/delta such short elements by a minimizing geodesic; telescoping translations gives F(g)<=L² sup_short F. Integrating over Haar yields int F = 2 Var_Haar(f). Thus
    E_beta(f,f) = (1/2) int F(g) p_beta(g) dg
       >= c2 delta² Var_Haar(f)
       >= c3/(1+beta) Var_Haar(f),
with c3>0 depending only on G,R (decrease it to <=1 if needed). Zero-dimensional connected group is trivial.

The convolution is self-adjoint since w_beta(g^-1)=w_beta(g); it is positive because the exponential series of the positive-definite coefficient ReTr(R)/h is a sum of tensor-character positive-definite coefficients with nonnegative weights (the constant exp(-beta) does not change positivity). Thus its centered L2 norm is <=1-c3/(1+beta). For the product over M spatial links, the constant/detail tensor decomposition gives exactly the maximum of the single-link centered norms, so the same upper bound is independent of M. The spatial gauge average commutes with this conjugation-invariant kinetic operator and restriction to the invariant complement cannot increase the norm. Over b physical steps this yields
    ||P_kin^b||_centered <= exp[-c3 b/(1+beta)].
For beta=O(log(1/a)), b>=tau/a, this tends to zero even as M and volume grow. This reference is an exact compact-group result for the kinetic transfer with spatial plaquette multipliers deleted, not the interacting Wilson operator W P_kin W, nor the transfer conditioned on arbitrary exterior histories. It shows the ultraviolet single-link kinetic correlation is not itself the hard obstruction. The induced spatial interactions, ground-state transform, renormalized endpoint tilts and infrared modes are essential; a pointwise comparison W in [exp(-const beta M),1] would lose the gain.

## 6. Full weak-coupling RG certificate: orthogonal detail blocks

An exact structural refinement avoids assuming that all high-dimensional histories or all tiles satisfy a global density ratio. For the actual joint endpoint law, or the screening joint law conditioned on U, let C be its centered conditional expectation. Choose nested retained-coordinate sigma algebras at scales 0,...,J covering the input and output sigma algebras at the finest scale. Conditional on U subtract E[.|U]; conditional expectations onto nested input (respectively output) sigma algebras commute and give an orthogonal detail decomposition: Q_0 coarse centered projection, Q_j=P_j-P_{j-1} for j>=1. For a pair of scales j,k, suppose ||Q_k^out C Q_j^in|| <= a_kj. If a nonnegative matrix A has maximum row sum R and column sum S, then
    ||C|| <= sqrt(R S).
Proof: each output detail is bounded by sum_j a_kj ||Q_j f||; Cauchy-Schwarz weighted by a_kj and summing over k proves the bound. It applies fiberwise when conditioning on U, with common constants; measurability and gauge stability of all chosen sigma algebras are required. At each finite cutoff J is finite, so no infinite sum or limit interchange is needed.

In particular, if same-scale blocks are <=r0 and off-diagonal blocks are <=c theta^{|j-k|}, 0<=theta<1, then
    ||C|| <= r0 + 2 c theta/(1-theta).
The same criterion for history screening, with parameters s0,c_s,theta_s, gives s<=s0+2 c_s theta_s/(1-theta_s). Apply additionally to the complementary-color conditional channels to bound rho. This uses summable **operator-norm** scale leakage, not marginal pairwise correlation, finite sample fit, or a global density ratio. The diagonal blocks must include the coarsest/infrared and topological sectors; convergence of ultraviolet errors alone is insufficient.

A useful nested implementation is ||C_j||<=max(||C_{j-1}||,d_j)+e_j when the coarse/fine diagonal blocks are bounded by the preceding exact marginalized norm and fine norm d_j, and each off-diagonal leakage block is <=e_j. The off-diagonal 2-by-2 operator has norm max of those leakage bounds. Therefore if all d_j and the initial coarse norm are <=q0, and sum_j e_j<=E, then ||C_J||<=q0+E. If E<1-q0 this is independent of the number of RG steps. Both versions provide a way to certify *full* rather than coarse-only contraction. The constants must be proved for the actual effective Gibbs law, including outside histories, not defined by the desired final gap.

Why an unrestricted history estimate is dangerous: take a fair spin X and n conditionally independent observations Y_i with P(Y_i=X)=3/4. Each pair has centered correlation 1/2. The majority decoder's error tends to zero by the elementary binomial law, so the centered maximal correlation of X and the entire history tends to one (its conditional variance is at most the decoder's mean-square error). Thus no bound on pairwise leakage alone can control the norm of the full history channel. This is a counterexample to that inference, not to Wilson screening.

## 7. Decisive unresolved obligations and tests

- YM-52B.3c: Actual Wilson uniform variance/projection angles and history screening proved under beta<=beta0<1/28. At asymptotically-free running beta they remain OPEN.
- YM-53B.3c: Actual Wilson uniform fixed-duration slab contraction likewise proved only in that restricted strong-coupling regime. The free compact connected kinetic component has a polynomial-in-beta gap independent of link count; the full interacting weak-coupling extension remains OPEN.
- YM-53B.4: Exact scale-integrated influence estimate and orthogonal detail certificate derived. Next objective: construct gauge-covariant block variables, show uniform bounds for the coarsest diagonal blocks, prove summability of interscale operator leakage and relative exceptional-field energies, and control exceptional fields for all conditioned histories. The physical input is not established by the abstract theorem.
- YM-54/55: selected-phase identification, reconstruction, nontriviality and continuum excitation remain OPEN.
- No changes to the exact staged H2 source or official PRs; child registration and current-main official checker replay remain separate gates.

Calibration code uses exact rational positive joint weights for interacting Z2 two-link strips with fixed exterior plaquette signs; joint marginalization, centered Gram inequality tests, history screening, and separated-coordinate decimation. It also checks arithmetic and illustrates the full-history countermodel. These are finite conditioned examples, not non-Abelian 4D simulations. The new Lean declarations have now compiled; they check only scalar implications of the estimates. Mathematically independent review is still necessary.

Background: Dyer, Goldberg and Jerrum, "Dobrushin conditions and systematic scan" (Gibbs-sampler comparison context; no novelty claim); T. Balaban, "Ultraviolet Stability of Three-Dimensional Lattice Pure Gauge Field Theories," Commun. Math. Phys. 102 (1985), 255–275, https://doi.org/10.1007/BF01229380 (3D, not a 4D gap result); Y. Makeenko, Methods of Contemporary Gauge Theory, "Gauge fields on a lattice," https://doi.org/10.1017/9781009402095.007 (asymptotic weak-coupling continuum context). All displayed mathematical derivations here are given explicitly and do not borrow a claimed continuum estimate.


**Scalar/finite audit (Dec 24 Chicago):** Pinned Lean 4.33.1 compiled the four new declarations `finite_geometric_budget`, `scaled_tail_budget`, `screen_strict`, and `recursive_leakage_budget` in exact blob `f8e7ba1a9524fba3a6774a7d5fbe0b855962a6b2`. Each reports only `propext, Quot.sound`; no forbidden axiom or incomplete proof reported. All 39 rational regression tests passed and the previous 18-case sweep regenerated byte-identically. The author-side CI checks scalar arithmetic and finite code only, not the analytic operator, coupling, compact-group or interacting continuum arguments. The source-side evidence remains in the private source repository; this is not independent review.