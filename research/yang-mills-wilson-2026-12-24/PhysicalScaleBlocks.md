# Physical-scale Wilson blocks: separator histories and recursive centered-correlation certificates
Ilakkuvaselvi Manoharan · LemmaPilot · December 24, 2026. AI-assisted analytic draft; conditional continuum criterion, finite-cutoff theorem and finite exact calibrations. No claim of novelty, independent peer review, or a Yang–Mills solution.

## 1. What changes relative to the earlier two-color certificate

The finite Wilson transfer T and its unique positive ground state phi are as in the Wilson construction. Let a be the lattice spacing, beta the coupling, b=ceil(tau/a), and P the ground-transformed transfer. The objective is a centered norm bounded strictly below one at fixed physical tau, independent of mesh and spatial period in the prescribed ordered limits. The earlier finite-cutoff local bound exp(-4 beta |B|) lost on physical tiles and on large color groups. This extension gives a fixed number of colors at arbitrary physical tile scale, a recursive variance certificate on those colors, and an exact *conditioned* physical-time channel estimate using the actual Wilson law. The remaining obstruction is explicit: uniform conditional correlations and separator-history screening for the true interacting compact-group law, plus bounds on effective tile kernels.

## 2. Exact temporal-gauge cylinder and conditioning

For a spatial slice x in G^E write w(g)=exp[-beta(1-ReTr rho(g)/d)] and W(x)=product over spatial plaquettes of sqrt(w(U_p(x))). On the open time cylinder from -m to b+m use the unprojected symmetric positive kernel
    K(x,y)=W(x) W(y) product_{e in E} w(x_e y_e^{-1}).
The spatial gauge average A commutes with K; the projected transfer is K A. By strict positivity and uniqueness, the top normalized eigenfunction phi of K is gauge invariant and belongs to the invariant sector, with the same top eigenvalue as the projected transfer. On invariant observables K and K A agree, as do all powers and the ground transforms. The unprojected kernel is an auxiliary temporal-gauge representation (open time, no periodic holonomy discarded), not a replacement of the periodic Wilson law for arbitrary gauge-variant insertions. The conditional projections below can use link coordinates of this auxiliary probability law; the conclusion is applied only to gauge-invariant f.

Use probability density proportional to the product of K over all consecutive slices relative to independent Haar, including free ends; no ground-state weights are inserted at the ends. At fixed cutoff the joint density of X= X_0 and Z=X_b is proportional to (K^m 1)(x) K^b(x,z) (K^m 1)(z). Compactness, strict positivity and the isolated simple Perron eigenvalue imply lambda_0^(-m) K^m 1 -> <phi,1> phi in L2; applying one further K proves uniform convergence since sup_x ||K(x,.)||_2 is finite. The densities converge uniformly to phi(x)K^b(x,z)phi(z)/lambda_0^b. The limiting density has positive minimum on the compact slice product. At fixed cutoff, relative density ratios therefore tend uniformly to one; conditional residual energies for projections onto X outside blocks or Z converge by comparing integrands before taking infima. No assertion that this convergence is uniform in a or volume is needed. Uniform inequalities on all sufficiently long *finite free-end cylinders* pass to the stationary law at each cutoff. They do not prove selected Wightman-phase identification.

Partition spatial sites into coordinate cubes with side in lattice units at most ceil(R/a), for a fixed physical R>0, and assign each positive oriented spatial link to the cube of its initial vertex. Use intervals on each periodic coordinate axis including a possible shorter final interval. Two distinct tiles are adjacent if any spatial plaquette uses links from both; each tile has at most 26 neighbors because all initial vertices of a plaquette differ by at most one lattice step in each coordinate. Modulo periodic wrap the degree can only decrease (including degenerate tiny tori). Greedy coloring needs at most K=27 nonempty colors, independent of a, volume and R. Let B_c be the union of tiles of color c: no spatial plaquette meets two different tiles of that color. All links, including interface links, belong to some tile; none are discarded.

For a color c condition on H_c = the entire outside-B_c link history from -m to b+m. U_c = X outside B_c is a function of H_c. Every temporal kinetic factor involves a single spatial link at successive times and every spatial plaquette factor involves at most one of the color tiles. Consequently the complete paths inside the color tiles are **exactly independent given H_c**. This is factorization of conditional paths, not of the marginal ground-state law or of the unconditional endpoints. For each tile i the conditioned density is a time-inhomogeneous Markov chain on G^{E_i}: transitions have the kinetic product times positive left/right tilts after integrating the rest of that tile's history. No interaction is deleted; exterior plaquette values become time-dependent local potentials.

## 3. Centered contraction under arbitrary positive endpoint tilts

Lemma (cross-ratio certificate). If a positive joint density is A(x) k(x,y) B(y) (normalization immaterial) with cross-ratio
    k(x,y) k(x',y') / (k(x,y') k(x',y)) <= exp(D)
for all endpoints (essential sup suffices), each directional conditional law has total-variation Dobrushin coefficient at most t=tanh(D/4). The centered conditional expectation C has norm <= t.

Proof: For two rows, the likelihood ratio L lies between l and u, with u/l<=exp(D), and mean one under the comparison row. When l<=1<=u, convexity of (L-1)_+ yields TV <= (u-1)(1-l)/(u-l). For r=u/l>1 this is (r+1-r*l-1/l)/(r-1) <= (sqrt(r)-1)/(sqrt(r)+1) by AM-GM. The r=1 case is identical rows. Normalization and both endpoint tilts cancel in the cross-ratio; the reverse direction has the same diameter. Thus each directional averaging operator contracts oscillation of bounded real functions by t. The self-adjoint positive operator C* C therefore contracts oscillation by t². For bounded centered f, |<f,(C*C)^n f>| <= ||f||_1 osc(f) t^(2n), since centered iterates have absolute value at most their oscillation. By spectral calculus the spectral support of every bounded centered f lies in [0,t²] (otherwise a positive mass above t² contradicts the moment inequality). Bounded centered functions are dense, giving ||C||_0<=t; complex functions follow by real/imaginary parts. If t=0 the operators kill centered functions. This proof requires no finite rank or global likelihood comparison.

For the actual Wilson kinetic product on a tile of M_i links, log w in [-2 beta,0] gives D<=4 beta M_i. This bound survives arbitrary positive time-dependent tilts. Adjacent conditional channels preserve constants and map centered spaces into centered spaces with the corresponding time marginal. The Markov property composes conditional expectations along the b steps with the correct marginals, so for the conditioned tile endpoint pair,
    r_i(H_c) <= tanh(beta M_i)^b.
The exact product over tiles has centered norm max_i r_i(H_c), by splitting tensor products into constant and nonconstant factors. Thus on **any number of tiles** of one color, there is a conditioned residual loss at least
    kappa_cond = 1 - tanh(beta M_max)^(2b).
This improves the previous one-step likelihood estimate by exploiting temporal composition without multiplying losses across the volume. It holds for finite free-end cylinders, actual interacting compact-group Wilson weights and arbitrary fixed exterior histories; it is a statement with H_c revealed, not the original unconditional channel.

Quantitative scaling: tanh(x) <= 1-exp(-2x) for x>=0, so kappa_cond >= 1-exp[-2 b exp(-2 beta M_max)]. For M_max bounded, if 2 beta M_max <= log(1/a)+C, then kappa_cond >= 1-exp[-2 tau exp(-C)]>0. This is a rigorous conditioned-channel bound at a restricted logarithmic slope, not the full running coupling or physical-scale blocks. For physical R, M_max is of order (R/a)^3; the crude diameter degenerates. Improving it requires **effective slab** control. If after integrating intermediate tile configurations the effective kernel at b steps has cross-ratio diameter <=D_R uniformly (or on good histories in the relative sense below), then the same lemma gives r_i<=tanh(D_R/4), independent of mesh/volume. Deriving D_R or a weaker centered L2 estimate from interacting plaquette fluctuations is open.

## 4. Screening: the exact cost of revealing exterior histories

Write V_c(f)=E Var(f(X)|U_c), R_c(f)=E Var(f(X)|H_c), and L(f)=E Var(f(X)|Z). The latter is the actual endpoint centered transfer loss in the stationary limit. On finite cylinders, the tower property and the conditioned product channel prove
    L(f) >= E Var(f(X)|Z,H_c) >= E[(1-r_c(H_c)^2) Var(f(X)|H_c)],
where r_c=max tile centered norms. This avoids claiming the color channel itself is a product. Since H_c reveals U_c, conditional variance decomposition gives
    R_c = V_c - E | E[f|H_c] - E[f|U_c] |².
It suffices to prove a **screening** estimate E|E[f|H_c]-E[f|U_c]|² <= s² V_c, s<1, for every invariant observable. This is a conditional centered correlation bound for X_Bc to the extra exterior histories. If histories reveal X_Bc nearly exactly, screening can fail even with ideal conditioned channels. Positive entry densities only give cutoff-specific constants.

With good histories r_c<=r<1, define the bad-history relative loss budget
    E[1_bad Var(f(X)|H_c)] <= epsilon V_c(f).
Then for s²+epsilon<1,
    L(f) >= (1-r²)(1-s²-epsilon) V_c(f).
This is a relative bound against the *observable's* variance; a small probability of bad histories alone is insufficient. It supplies a measurable exceptional-history version of the previous rare-pair analysis.

## 5. Recursive centered-correlation certificate for finitely many colors

Let a binary tree split the K colors into disjoint halves down to single colors (balanced depth <=5 when K<=27; if K=1 take depth zero). For each internal node B, its children J and K' partition B. Condition on outside B in the one-slice marginal, and let E_J and E_K' be conditional expectation onto outside J and outside K', acting on the subspace with zero conditional mean outside B. They preserve that subspace by the tower property. Conditional centered correlation between the two complementary child variables controls their projection product; it suffices that ||E_J E_K'||<=rho_v<1 on that subspace. No pairwise correlation of individual links suffices for this operator bound.

As in the two-color projection argument, ||E_J+E_K'||<=1+rho_v, by considering the map (u,v)->u+v on the two ranges and using |<u,v>|<=rho_v ||u|| ||v||. Consequently
    V_J+V_K' >= (1-rho_v) V_B.
At a leaf V_B=V_c. Induction gives
    Var(f) <= sum_c V_c / product over v on path to c (1-rho_v),
so if every rho_v<=rho<1, then sum_c V_c >= (1-rho)^5 Var(f). This result uses at most five correlation levels even as the number of physical tiles grows. It also includes possible global/topological modes. The proof only requires the projection estimates on the gauge-invariant centered relative subspaces, since link outside-coordinate sigma algebras are stable under spatial gauge transformations and the one-slice law is invariant.

Combining Sections 4 and 5 with L>=average of the K local lower bounds gives, for centered invariant f in the stationary limit,
    ||P^b f||² <= [1 - (1-r²)(1-s²-epsilon)(1-rho)^5/27] ||f||².
The same bound with K and actual path products is sharper. Constants r,s,rho and epsilon must be common in the ordered mesh/volume tails and uniform for sufficiently long free-end cylinders at each cutoff (threshold m may depend on cutoff). If r,s,rho<1, s²+epsilon<1, this supplies the required uniform q at rounded duration ab; at exact tau and a<=tau the previously proved spectral rounding bounds the norm by sqrt(q). The condition neither assumes nor proves general continuum reconstruction. At present no uniform Wilson estimates for rho, s, epsilon or the physical-size r have been established. In particular the history screen could be too strong; if so replace revealing the full exterior by a coarser separator with controlled relative perturbation, or work directly with the conditional channel.

## 6. Reproducibility, limitations and next proof obligations

test_physical_scale.py: seven exact-arithmetic regression tests, including 48 biased Z2 single-link Wilson strips (3 couplings x 4 times x 4 deterministic exterior configurations), free strips with equality, arbitrary tilt cross-ratio, grouped product channel, exact screening decomposition and complete-screening countermodel, and finite periodic tile coloring. The strip uses the actual conditional Wilson weights of Z2 with fixed surrounding plaquette products, not an unconstrained SU(N) simulation. Exact rational inequalities do not validate the yet-unproved uniform physical hypotheses. The analytic cross-ratio and recursive proofs are not kernel-checked. The two new Lean 4.33.1 declarations were verified in the author-side source CI; both use only propext and Quot.sound. They encode scalar implications only; all 31 regression tests passed and the previous 18-case sweep was reproduced exactly. See the README for the verification scope.

New milestone boundaries:
- YM-52B.3c.1: fixed-color physical tiling and recursive correlation reduction, analytic.
- YM-52B.3c.2: uniform conditional centered projection angles for the actual Wilson ground-state law, OPEN.
- YM-53B.3c.1: finite-cutoff tilted Wilson strip contraction, uniform tile-count bound at fixed beta and tile size, analytic; restricted slope result for bounded-link tiles.
- YM-53B.3c.2: physical-slab effective kernel and uniform centered channel loss, OPEN.
- YM-53B.3c.3: separator-history screening and relative exceptional-history estimate, analytical criterion; uniform Wilson bounds OPEN.
- YM-54/55: ordered selected-phase identification, reconstruction and excitation, OPEN.
- YM-32/33: staged scalar H2 children await upstream parent registration and current official replay. Neither upstream parent was merged when checked December 24.

Research plan: construct gauge-invariant physical tile block variables and boundary collar renormalization; bound conditional correlations for binary color splits and history-to-local conditional correlations via summable scale increments; prove an effective slab cross-ratio or centered L2 bound at fixed physical duration and verify its exceptional-history budget. A failure of the stronger cross-ratio/screening criteria would not refute physical mass gap. Small connected finite group models are calibration only.

Background (not originality claims): J. Duchi, Lecture Notes on Statistics and Information Theory, section 9.1, Dobrushin contraction, https://web.stanford.edu/class/stats311/lecture-notes.pdf; M. Lüscher, Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories, Commun. Math. Phys. 54 (1977) 283–292; A. Jaffe and E. Witten, Quantum Yang-Mills Theory, Clay Mathematics Institute. The arguments above are self-contained; no cited work is said to prove the new uniform Wilson hypotheses.
