# YM-52B.3 / YM-53B.3 — interacting Wilson localization, finite connected certificates
Ilakkuvaselvi Manoharan / LemmaPilot — 2026-12-24. AI-assisted analytical research draft; finite-cutoff results, conditional continuum criteria and certified finite-group calibrations. No claim of novelty, continuum mass gap, or full Lean formalization.

## 1. Actual interacting Wilson kernel: volume-independent local likelihood

Use the notation and Wilson normalization of README §1: compact matrix group, spatial links E, plaquettes P, w(g)=exp[-beta(1-ReTr rho(g)/d)] in [exp(-2 beta),1], W the product of half spatial weights, gauge-projected strictly positive kernel k, ground state phi, and normalized ground-transformed Markov P. The density of P^b with respect to Haar is k^(b)(x,z) phi(z)/(lambda_0^b phi(x)), where k^(b) is the iterated integral kernel of T^b.

Fix a spatial link block B and x,x' agreeing outside B; put M=|B| and C=number of spatial plaquettes touching B. For each y and temporal gauge configuration h, comparison of the M changed factors of K0 gives

    exp(-2 beta M) W(x)/W(x') <= k(x,y)/k(x',y)
                             <= exp(2 beta M) W(x)/W(x').

Integrating over h preserves the inequalities. For any b>=1, integrate the first kernel against the remaining positive product to get the same two bounds for k^(b). Integrating against the positive ground state in the eigenvalue equation gives precisely the same bounds for phi(x)/phi(x'). Dividing the two intervals CANCELS W(x)/W(x'), even though the ground-state measure need not be a spatial Gibbs law. Consequently, for every z,

    exp(-4 beta M) <= P^b(x,dz)/P^b(x',dz) <= exp(4 beta M)

as density ratios, with Haar or pi as the common dominating measure. This applies directly to the connected interacting compact-group Wilson kernel, not a product approximation, and is independent of b and total volume. Gauge projection does not invalidate the factorwise comparison; it is a nonnegative integral. For gauge-invariant functions and admissible coordinate blocks no gauge fixing is required.

For each outside value u let nu_u be the mixture of the transition rows over pi_u. The row comparison shows l_x(z)=dP^b((u,x),.)/dnu_u(z) >= c_B=exp(-4 beta M) for pi_u-almost every x and nu_u-almost every z. Thus the actual posterior pair kernel of LocalizedTransfer §2 obeys J_u(x,y)>=c_B, because int l_y dnu_u=1 (one lower factor suffices). It follows that

    D_B^post(f) >= exp(-4 beta |B|) D_B(f).

This is a genuine volume-independent finite-cutoff localized channel-loss estimate for blocks of bounded link count. It holds at the rounded fixed physical duration b=ceil(tau/a). It is not a uniform continuum bound: beta grows logarithmically, physical tiles contain increasing numbers of links, and singleton averaging loses a factor proportional to inverse volume. The bound may vanish even for one link. No conclusion about the actual continuum gap (or its absence) follows.

One also obtains local control of ground-state conditional densities from W(x)/W(x') in [exp(-beta C),exp(beta C)]: the density of pi_u relative to product Haar on B has maximum/minimum ratio bounded by exp(4 beta M+2 beta C). This is again uniform in lattice volume for fixed B and finite beta, but does not bound conditional dependence on arbitrary remote boundary data. It is not Dobrushin uniqueness.

## 2. Relative conditional-energy comparison (rare fields / stable reference channel)

Let J and J0 be probability laws for (X,Z) on the same measurable spaces and a fixed outside-coordinate map U(X), with l<=dJ/dJ0<=h, 0<l<=h. With square-integrable f define the residual energy by

    D_U^J = inf_g int |f(X)-g(U)|² dJ
    D_UZ^J = inf_g int |f(X)-g(U,Z)|² dJ.

The infima over measurable functions are attained at conditional expectations; this identity holds for complex f as well. Comparing each integrand before taking the infimum yields l D^J0 <= D^J <= h D^J0 for either projection. If D_UZ^J0 >= k0 D_U^J0, then D_UZ^J >= (l/h) k0 D_U^J. The same argument transfers any whole-space weighted block variance factorization using the marginal densities. One may perform the posterior comparison separately at each U=u, using conditional joint laws and ratios l(u)/h(u) bounded away from zero, then integrate over actual outside values. No global normalization constant is needed when using conditional reference laws. Bounded oscillation of log density ratio, rather than its absolute scale, suffices.

For a symmetric rare pair set with conditional row mass <=epsilon, the existing relative-form bound D_bad<=2 epsilon D_B remains valid. Use it within each conditional block, not a global probability of a rare event. On a good region where J>=c, D_post>=c(1-2epsilon)D_B; density comparison above is an alternative when a reference joint law has a robust conditional-energy bound. Uniformity of the required local bounds after coarse-graining is still open.

## 3. Spatial plaquette cuts: exact normalized transfer eigenvalue comparison

Partition the spatial links into disjoint tiles and delete the m spatial plaquettes meeting multiple tiles (do not delete temporal kinetic factors). Set W0 to the product of retained half-weights and F=W/W0. Then exp(-beta m)<=F<=1. The transfer with retained plaquettes T0 on the invariant sector satisfies T=M_F T0 M_F exactly. All multiplication and transfer operators commute with gauge transformations. The unprojected reference operator M_W0 K0 M_W0 is a tensor product on link tiles, because both K0 and retained plaquette weights factorize; its strictly positive simple top eigenvector is gauge invariant by uniqueness and unitarity. Thus the reference nonvacuum ratio on the physical sector is bounded by the largest normalized nonvacuum ratio of an unprojected tile (take zero for a one-dimensional tile).

Let lambda_j denote nonnegative eigenvalues in decreasing order with multiplicity (pad by zeros if finite rank). The nonzero eigenvalues of M_F T0 M_F agree with those of T0^(1/2) M_F² T0^(1/2) (the two products B*B, BB*). The latter lies in operator order between exp(-2 beta m) T0 and T0. Min-max on the invariant subspace gives

    exp(-2 beta m) lambda_j(T0) <= lambda_j(T) <= lambda_j(T0).
    exp(-2 beta m) q0 <= q <= min(1, exp(2 beta m) q0),
    q=lambda_2(T)/lambda_1(T), q0=lambda_2(T0)/lambda_1(T0).

If the physical reference complement is nonzero, a finite-cutoff sufficient condition is q0<exp(-2 beta m). This comparison concerns the actual connected Wilson transfer and does not presume a ground-state density bound. BUT its interface penalty is extensive, and taking powers b amplifies it. It cannot deliver a continuum estimate without a new interface-local/multiscale argument. Multiplying independent local gap bounds does not overcome it.

## 4. Finite interacting calibration with rigorous ground-state certificate

Take the connected ladder of n adjacent spatial square plaquettes, gauge group Z2, open spatial boundary; 3n+1 spatial edges, n independent gauge-invariant flux bits. Each gauge orbit has the same size: a spanning-tree gauge normalization leaves the n independent cycle products. Under product Haar the flux vector is uniform. Temporal convolution on edges, normalized by its scalar row mass, flips each link independently with probability p=s²/(1+s²), s=exp(-beta). The induced flux convolution K has Walsh eigenvalues r^|boundary S|, r=(1-s²)/(1+s²), where S is a set of active plaquettes and its XOR boundary has size 4|S|-2(number of adjacent active pairs). Direct edge-flip enumeration verifies this for small ladders. Spatial half-weight D has entries s^(number of negative fluxes). T=D K D is the actual gauge-invariant Wilson slab transfer (up to irrelevant common kinetic normalization). The shared edges couple fluxes, so n>=2 is an interacting connected example.

For a positive symmetric finite T, choose any positive rational v (rounded power iteration merely proposes a vector). Let t_i=(Tv)_i/v_i, t_min,t_max their extremes, R_ij=T_ij v_j/(Tv)_i, delta=sum_j min_i R_ij>0. If phi is the exact Perron vector and h_i=phi_i/v_i, then t_min<=lambda<=t_max by taking extrema in lambda h_i=t_i (Rh)_i. Put eps=t_max/t_min-1. Since |h_i-(Rh)_i|<=eps max h, and the oscillation of R h is <=(1-delta)osc(h), we get osc(h)<=2 eps max(h)/delta. If c=1-2eps/delta>0, then min h>=c max h. This is an a posteriori finite certificate with exact rational arithmetic; no floating eigensolver is trusted.

Let pi0 proportional to v_i² and J0(i,j) proportional to v_i (T^b)_ij v_j. Actual stationary marginal pi is proportional to phi_i²; actual endpoint joint J is proportional to phi_i (T^b)_ij phi_j, because the ground-transformed P^b is reversible. Relative to pi0 and J0, respectively, both density ratios lie in [c²,c^(-2)]. By §2 a reference block factorization gamma0 obtains gamma>=c^4 gamma0, and a reference conditional-channel coefficient kappa0 gives kappa>=c^4 kappa0.

The implementation uses two nonempty alternating flux groups (even/odd). For pi0 compare to the product of its two group marginals. If the minimum and maximum likelihood ratios are L,H then by product variance tensorization, gamma0>=L/(2H). This is a fully finite certificate (for two independent groups, sum of conditional variances >= total variance by iterated variance and Jensen).

A stronger alternative is the two-color centered correlation certificate. For the two groups A,B, let p_AB be their joint mass and p_A,p_B their marginals. The centered conditional operator in normalized indicator bases has entries (p_AB-p_A p_B)/sqrt(p_A p_B), so its squared operator norm is at most its squared Hilbert-Schmidt norm

    chi² = sum_{x,y} (p_AB(x,y)-p_A(x)p_B(y))²/(p_A(x)p_B(y)).

The two-projection inequality of LocalizedTransfer §4 gives gamma0 >= (1-sqrt(chi²))/2 when chi²<1. This uses additive correlation error rather than the worst density ratio, which can be very pessimistic in rare flux sectors. The code computes chi² exactly and encloses its square root from above with an integer square root; take the better of the two certified gamma0 bounds. Chi² may itself grow with volume: a uniform bound is NOT established for arbitrarily large blocks or the continuum. For reference J0, for each outside class I define a_i=sum_z J0(i,z), b_z=sum_{i in I}J0(i,z), M=sum_{i in I} a_i. The posterior pair weights relative to the conditional first marginal are

    J_I(i,j)= M sum_z J0(i,z) J0(j,z)/(a_i a_j b_z).

Every off-diagonal entry lower bound kappa0 supplies the conditional energy bound (single-entry diagonal irrelevant). Take minima across both colors/classes, and cap by 1. Then the LocalizedTransfer certificate gives ||P^b||²_centered <= 1-gamma*kappa, with rational gamma,kappa. This controls the entire physical flux space of that finite graph. The code checks reference inequalities on nonconstant test observables, but its proof is the inequalities above, not sampled vectors. All numerical displayed approximations are only for readability.

## 5. Milestones and unresolved scale obligations

- YM-53B.3a **Analytic finite-cutoff advancement:** actual connected Wilson local loss, explicit exp(-4 beta |B|), uniform in b and total volume for bounded-size link blocks at fixed beta. Physical-time/continuum uniformity OPEN.
- YM-52B.3a **Analytic finite-cutoff advancement:** plaquette-cut spectral comparison and density-ratio variance transfer; no volume-uniform factorization on interacting compact-group ground-state law derived.
- YM-52B.3b/YM-53B.3b **Certified finite connected calibration:** ladder Z2 models using rational Perron ratio enclosures. They are finite-group, open-boundary spatial examples, not four-dimensional compact simple Lie-group continuum evidence.
- YM-52B.3c **Open:** construct physical-scale overlapping tiles and prove grouped variance factorization gamma_* uniformly, including global topological sectors and boundary dependence. A comparison of the ground-state specification to a reference must give positive uniform conditional-density ratios or a stronger energy inequality; finite-cutoff local ratios and extensive cut penalties are insufficient.
- YM-53B.3c **Open:** obtain uniform kappa_* at b=ceil(tau/a) for the interacting system with logarithmic running beta, for the same grouped blocks. Need uniform coarse channel contraction and summable relative exceptional-field/interaction bounds; the one-link bound above degenerates.
- YM-54/55 **Open:** selected-phase moment identification, reconstruction and finite positive-energy excitation witness.
- Lean: LocalizedScalarCertificates.lean is a candidate for the cross-multiplied arithmetic certificate layer only. It does not formalize the operator, conditional expectation, Perron, or gauge-theory proofs. See separate CI audit status.

Literature context: the density-ratio argument is the elementary bounded-perturbation principle for variational energies (cf. Holley–Stroock perturbation, not a novelty claim). Osterwalder–Seiler, *Gauge field theories on a lattice*, Ann. Phys. 110 (1978), 440–471, doi:10.1016/0003-4916(78)90039-8 treats strong-coupling lattice theory; that regime does not establish the logarithmically running continuum bound. The actual Yang–Mills existence and mass gap problem remains open.

## 6. Executed sweep (Dec 24)

Seven new exact-arithmetic regressions passed, alongside all 17 previous Wilson/localization tests (24 total). The 18 connected cases use 2–4 plaquettes, s=1/2,1/3,1/5 and b=1,4. Outward-rounded extrema of the certified constants are gamma >= 0.47683638, kappa >= 0.97986732 and squared centered norm <= 0.53276361 across THESE CASES ONLY. These are bounds, not exact eigenvalues. The centered-correlation calculation is much less pessimistic than density ratio comparison in the tested rare sectors; e.g., the four-plaquette s=1/5,b=4 certificate has gamma >= 0.49124746 and q² <= 0.50975590. The finite-group result does not extrapolate to SU(N), unbounded volume, or physical mesh scaling. Reproduce via the exact Fraction implementation and connected-sweep.json, where each reported decimal pair encloses the rational bound.

## 7. Lean and reproducibility audit (verified)

Lean 4.33.1 CI completed successfully: [job 159729946807](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51673063955/job/159729946807). The exact blob d697f069fb2ee1c6488cafcd324f459b8a133da6 compiled all six scalar theorems. ratio_product uses propext; compose_block_channel, density_transfer, relative_good_part, oscillation_lower use propext and Quot.sound; eigenvalue_ratio is axiom-free. CI passed all 24 rational tests and byte-identical deterministic regeneration of connected-sweep.json. This verifies only the scalar certificate implications and finite regression code; it is not Lean verification of Wilson transfer, conditional measures, the Perron argument, or the required continuum estimates.
