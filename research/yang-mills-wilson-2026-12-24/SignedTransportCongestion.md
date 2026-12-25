# YM-53B.7d-H2 — signed-action midpoint free energy, spread twists, and an exact congestion obstruction

Ilakkuvaselvi Manoharan / LemmaPilot · December 25, 2026 (Chicago). AI-assisted analytical research draft; no independent referee review.

**Status.** The actual weak-coupling interacting compact simple-group uniform estimate is OPEN. This supplement derives (i) a signed-action midpoint-free-energy criterion on the true stationary Wilson history measure, (ii) a sharper averaged charged-sector energy bound that avoids an anchor threshold, (iii) a gauge-covariant spread transport for connected central paths with a sharp flat-field scaling obstruction, and (iv) a finite exact minimax certificate and a strictly positive countermodel showing that the proposed length-weighted congestion bound can be strictly stronger than the desired spectral gap. None establishes the needed uniform non-Abelian free-energy, charged overlap, or neutral-sector bounds. The scalar Lean file and regressions do not formalize the Wilson measure or prove mass gap.

## 1. Exact signed-action free-energy criterion on the actual Wilson measure

Use the notation of SectorTwistAudit and MicroscopicCollectiveGap. On the finite spatial torus let P^0 be the true unprojected temporal-gauge ground Markov kernel, pi its stationary law, h the gauge-invariant Perron vector, and mu the law of (X_0,...,X_b) under pi and P^0. We may include independent normalized Haar auxiliary root orientations in mu. Relative to product Haar (and the auxiliary law), the path density is proportional to
    h(x_0) h(x_b) exp[-beta (sum_t S_t(x_t,x_{t+1}) +
        S_sp(x_0)/2 + sum_{t=1}^{b-1} S_sp(x_t) + S_sp(x_b)/2)].
Here the normalization is Lambda^b from the transfer, and h is normalized on slice Haar. This follows by cancellation of intermediate ground factors, not a replacement by a kinetic or thermal law.

Let F be an invertible product-Haar-preserving map, fixing x_0, changing x_b to a slice gauge transform of z.x_b for a fixed center twist z, and preserving the auxiliary reference law. F can be the tree-aligned map in SectorTwistAudit, made gauge-covariant in distribution by an independent Haar root orientation. Let Delta=S(F x)-S(x) be the complete beta-weighted signed action difference. Gauge and center invariance of h at both endpoints gives
    d nu/d mu = exp(-Delta), nu=F^{-1}_* mu; E_mu exp(-Delta)=1.       (19)
No claim is made that the path transformation is itself a transition of P^0. This density identity includes every affected spatial and temporal term and holds at each finite cutoff. Compactness and bounded action differences for the explicit maps ensure the following derivatives are legitimate (more generally assume the needed exponential moments).

Define Z(s)=E_mu exp(-s Delta), mu_s=exp(-s Delta) mu/Z(s), f(s)=log Z(s), 0<=s<=1. The interpolation is between the actual path law and its transformed law, not a perturbation around independent links. Then
    f(0)=f(1)=0, f''(s)=Var_{mu_s}(Delta).
The Hellinger affinity A=integral sqrt(d mu d nu)=Z(1/2) obeys the exact Green-function identity
    -log A = (1/2) integral_0^1 min(s,1-s) Var_{mu_s}(Delta) ds.      (20)
Indeed integrate f'' twice with the two zero endpoint values, splitting at 1/2. Equivalently this is the excess log normalization of the geometric-mean (midpoint) action. Thus a **uniform weighted fluctuation budget** in (20), <= M independent of a,V, suffices even if the absolute action bounds of (18) diverge. Another sufficient condition is E_mu Delta<=K, giving A>=exp(-K/2) directly by Jensen; E_mu Delta=D_KL(mu||nu)>=0. Cancellation cannot be asserted merely from E exp(-Delta)=1: for the swapped two-atom laws (1-e,e) and (e,1-e), A=2 sqrt(e(1-e)) ->0 despite exact normalization.

For probability measures with densities p,q, O=integral min(p,q)=1-TV. Cauchy-Schwarz on |sqrt(p)-sqrt(q)| times (sqrt(p)+sqrt(q)) gives TV<=sqrt(1-A^2). Hence
    O >= 1-sqrt(1-e^{-2M}) >= e^{-2M}/2.                           (21)
Moreover mu(Delta<=L)>=O-exp(-L) for L>=0 by splitting E_mu min(1,e^{-Delta}). Thus (20) would supply a positive-stationary-mass bounded signed-action event without controlling the absolute defect norm pointwise. The exact good-history criterion from the preceding report is recovered. These are analytical identities and implications; no uniform M has been shown for the tree-aligned noncentral transport.

Endpoint observation is a common Markov postprocessing of mu and nu (discard internal variables/auxiliary frames, average the final independent spatial gauge, then apply the center-equivariant action-budget label map). Because the endpoint change is gauge-equivalent to z, the second processed law is the first with its terminal label translated by z^{-1}. TV cannot increase under postprocessing. For the exact stationary label pair (Z_0,Z_b), writing Q_b((u,g),(v,h))=q_b(u,v)r_uv(g^{-1}h), the common mass equals sum_u barpi(u) O_z(u), where O_z(u)=sum_v q_b(u,v) sum_k min(r_uv(k),r_uv(z^{-1}k)). Inversion of z does not change the overlap. Therefore (21) controls the actual projected Wilson endpoint rows, not artificial Markovized histories. It is not necessary to obtain a microscopic loop congestion bound if this physical-duration estimate holds.

## 2. Direct averaged charged-sector bound (no threshold loss)

For a nontrivial character chi, use D_chi, B_0 and Dloss_chi(u) from (5)–(8) of MicroscopicCollectiveGap, now at physical duration b. Denote d(u)=Dloss_chi(u) in [0,1], ell=E_barpi d>0, H(u)=|F(u)| and m=E_barpi H. The exact energy estimates are
    Var(H)<=D_chi(F)/B_0,   E d H^2<=D_chi(F).
The triangle inequality in weighted L2 gives
    sqrt(ell) m <= ||sqrt(d) H||_2 + ||sqrt(d)(H-m)||_2
                 <= sqrt(D_chi) (1+B_0^{-1/2}).
Using ||F||^2=Var(H)+m^2 proves
    gap_chi >= [ B_0^{-1} + (1+B_0^{-1/2})^2 / ell ]^{-1}.         (22)
The bound uses the whole average (not a threshold on row overlap with a subsequent anchor-mass penalty). It allows arbitrarily small losses on rare orbits. Equation (7) of MicroscopicCollectiveGap yields ell>=C_chi(z) E O_z(u), C_chi(z)=1-|1+chi(z)|/2>0 when chi(z)!=1. With (21), ell>=C_chi(z)e^{-2M}/2. This is an actual finite label variational estimate; not a claim of uniform ell. In particular it does not infer a microscopic O(a) gap from only two O(a) quantities, because (22) may then give O(a^2).

**Physical-duration combination.** If the neutral microscopic estimates (restriction, aggregate, relative exit) hold with common constants as in (4) of MicroscopicCollectiveGap, let c_0 be the resulting positive microscopic neutral gap coefficient. The action-budget comparison restricts to the neutral centered subspace (E, P commute with center symmetry), so its physical neutral gap at b=ceil(tau/a) is at least B_0=1-exp(-theta c_0 tau), theta=exp(-4 eta). For every nontrivial chi select a z with chi(z)!=1 and require (20) <=M_chi uniformly on the actual histories. Using the *minimum* of the neutral bound and (22) over the finitely many characters gives a common coarse physical-duration lower gap B>0. The previous endpoint comparison and positivity yield
    B_1 >= g_1 >= theta B/b >= theta B a/(tau+a).
For a<=tau this has the required order a; applying (8) of ActionBudgetCoarseTransfer gives common physical-duration contraction. For a center-trivial group the charge condition is empty, but the neutral gap and continuum reconstruction remain. This deduction is conditional; neither the neutral estimates nor M_chi have been established in the required interacting running-coupling limits.

## 3. Wider-support gauge-covariant transport and geometric scaling

Let the twisted spatial direction have L links per winding line and m parallel lines. First suppose z=exp(A) is joined to identity by a **central one-parameter subgroup** of the represented compact group (e.g. a U(1) factor). For each slice t multiply *every* positively oriented link in the selected direction by d_t=exp[t A/(b L)], leaving other links unchanged. This is gauge-covariant (the factors are central), invertible and product-Haar-preserving. The initial slice is unchanged. At t=b the uniform multiplier is d_b, with d_b^L=z; the distributed endpoint is gauge-equivalent to the original cut twist. In longitudinal coordinate j=0,...,L-1 the central gauge g_j=d_b^{-j} maps the cut-twisted links into the distributed ones, including the wrap link where g_{L-1}z=d_b. Transverse links are unchanged by that gauge. All spatial plaquettes are unchanged at every intermediate slice because the multipliers commute and cancel. Both endpoint ground weights are unchanged.

Use also the inverse sign. At any longitudinal temporal plaquette U the symmetrized signed action difference is
    Re tr[(I-(D+D*)/2)U] <= ||I-D||_2^2/2 <= ||A||_2^2/(2 b^2 L^2),
where D=exp(-A/(b L)), normalized Hilbert-Schmidt norm is used, and |tr(BU)|<=tr B for positive B=I-(D+D*)/2 and unitary U. Thus, for the actual interacting Wilson path, either sign has mean signed cost at most the common bound after choosing the sign with the smaller mean:
    min(E Delta_+, E Delta_-) <= beta m ||A||_2^2/(2 b L).         (23)
For each sign (19) holds; hence the average of the two nonnegative KL divergences is bounded by the RHS. This is an exact *interacting* signed budget in the connected-center case, not a kinetic estimate. It reduces the previous cut-only temporal scaling by a factor L. It is not applicable to a nontrivial finite center of a simple compact group, whose continuous central paths do not exist. Even in the connected-center case, when b~tau/a, L~length/a, m~area/a^2, the RHS is O(beta area/(tau length)), still not a uniform weak-coupling bound at fixed positive geometry.

**Matching lower bound for flat-template absolute energy, including non-Abelian groups.** In any compact matrix group let z be a central element joined to identity by exp(A), not necessarily centrally. Consider any open temporal slab joining the all-identity spatial configuration to a gauge-equivalent center-twisted flat configuration. For every longitudinal winding line its initial holonomy is I and terminal holonomy z; centrality makes this independent of endpoint frame. In temporal gauge let U_{t,j} be the links on that line, and H_t their ordered product. Unitary telescoping gives
    ||z-I||_2 <= sum_{t=0}^{b-1} ||H_{t+1}-H_t||_2
               <= sum_{t,j} ||U_{t+1,j}-U_{t,j}||_2.
Cauchy-Schwarz and summation over the m disjoint lines imply
    beta sum_{longitudinal temporal p} V(U_p) >=
                 beta m ||z-I||_2^2/(2 b L).                     (24)
The same statement holds before temporal gauge fixing by open-slab gauge invariance. The flat trial with every longitudinal link exp[t A/(b L)] and transverse links I has no spatial deficit and cost <=beta m||A||_2^2/(2bL). Its final configuration has holonomy z and is gauge-equivalent to the cut twist (one can apply the deterministic longitudinal gauge even when d_b is not central because the original flat links commute). Hence the beta m/(bL) classical-action scale is sharp up to group constants for these flat endpoints. In the stated fixed-geometry continuum scaling the minimum absolute flat-template energy diverges with beta. This does NOT imply that the true *relative signed* action change on random Wilson histories diverges, nor a failure of the mass gap. The all-identity template is not a typical stationary history; entropy and signed interactions can change the comparison. It rules out proving a uniform bound on this particular absolute classical budget merely by spreading the twist.

## 4. Finite weighted holonomy congestion: exact primal/dual certificate

For the true Q_1 let H act freely on finite labels, w_e=barpi(u)q(u,v)r_uv(k) for each positive oriented multiedge e=(u,v,k). The corresponding lifted edge from (u,g) to (v,gk) has gauge orientation k. For an anchor S and a fixed nontrivial chi choose for each u a distribution supported on lifted paths from (u,1) to (u,k) with chi(k)!=1. Projecting back gives the frustrated loops of (10). We can restrict to lifted-simple paths: removing a repeated lifted vertex keeps both endpoints, decreases length and edge multiplicities, and preserves charge. Distinct endpoints guarantee nonempty paths of length at most number of lifted vertices minus one. Thus the path set Gamma_u is finite, though potentially huge. If Gamma_u is empty no such certificate exists. Every allowed path has frustration >=min_{k:chi(k)!=1}|1-chi(k)|^2>0. A general distribution satisfying E frustration>=kappa has conditional probability of frustrated paths >=kappa/4; restricting and simplifying increases the congestion at most 4/kappa. So the fully frustrated formulation loses only this fixed factor.

With p_{u,gamma}>=0 and sum_gamma p_{u,gamma}=1, the optimum C is the finite LP
    minimize C
    subject to sum_{u,gamma} barpi(u) p_{u,gamma} L_gamma n_e(gamma) <= C w_e
               for every positive e.
The following is its exact dual (finite minimax):
    C_opt = max_{ell_e>=0, sum_e w_e ell_e=1}
         sum_{u in S} barpi(u) min_{gamma in Gamma_u} L_gamma sum_{e in gamma} ell_e.   (25)
Proof: maximum edge load/weight is max over such ell of the linear pairing with the loads. The product of the path probability simplexes and the weighted ell simplex are compact convex, and the pairing is bilinear. The finite LP minimax theorem exchanges min and max. Minimizing separately for each u selects the least-cost path. Edges of zero weight are excluded. This gives both rigorous upper certificates (primal routing) and lower obstructions (dual edge lengths) on the actual finite compressed Wilson kernel, with no assumed lumpability or alternative sampler. A numerical optimization without certified weights is not a proof of continuum scaling.

**A strict limitation of the congestion target.** Consider an auxiliary chain, not a Wilson model, on {0,1}^n, n>=3, stationary uniform, with probability 1/2 hold and 1/(2n) flip each bit. Let the Z2 twist be bitwise complement, and chi its sign. Mix the kernel with uniform independent resampling with weight eps_n=n^{-3}; the result is strictly positive, reversible and positive semidefinite. Walsh characters indexed by subsets of size k have eigenvalue (1-eps_n)(1-k/n) for k>=1, so its full and charged gaps are 1/n+eps_n(1-1/n), and neutral centered gap is 2/n+eps_n(1-2/n). Thus with a=1/n both have at least the required microscopic order a.

Every frustrated lifted path from x to its complement using only holding/one-bit edges has length >=n. Call all edges changing >=2 bits nonlocal; their total directed stationary capacity sum_e w_e is <=eps_n, since only the uniform refresh contributes. Let the anchor mass p=barpi(S)>0 and expected frustration at each u>=kappa>0. The stationary-weighted mass of frustrated loops is >=p kappa/4, since sign frustration is 4 or 0. Sum the congestion inequalities over all edges: stationary-weighted E L_gamma^2 <=C_path because sum_e w_e=1. Therefore frustrated loops consisting solely of local edges have weighted mass <=C_path/n^2. Sum instead over nonlocal edges: any loop using one contributes L_gamma n_nonlocal>=1, giving weighted mass <=C_path eps_n. Combining:
    C_path >= (p kappa/4)/(n^{-2}+eps_n) >= p kappa n^2/8.         (26)
Hence the particular congestion criterion C_path<=C_*/a can be impossible even for a strictly positive symmetric chain with a neutral and charged gap of order a. This does not disprove such congestion for the Wilson kernel or disprove the mass gap. It establishes that this length-weighted comparison is stronger than the spectral target in general. It motivates the physical-duration signed midpoint criterion and the direct average-energy estimate instead of presuming that a valid spectral scaling always admits this specific microscopic routing with the same scaling.

## 5. Next precise interacting obligation

1. H2-F (analytic): exact signed-action normalization, midpoint variance/free-energy and endpoint overlap criterion (19)–(21), with direct charged gap estimate (22).
2. H2-T (analytic partial): covariant spread transport for connected central paths and flat-template lower/upper action bounds (23)–(24). Finite-center non-Abelian interacting bounded signed cost is NOT established.
3. H2-P (analytic): finite primal/dual holonomy congestion (25) and positive-chain counterexample (26).
4. H2-W (OPEN): establish a uniform bound in (20) for a true gauge-aligned transport at b=ceil(tau/a), or another actual endpoint-overlap lower bound. A result must account for the exact weak-coupling interacting measure, collective holonomies, and exterior-history dependence. The uniform microscopic length-weighted congestion alternative remains open for Wilson; it is not automatically necessary.
5. YM-53B.7d-N/I (OPEN): uniform neutral restriction, aggregate and relative boundary-energy estimates. YM-54/55 continuum identification, positivity/reconstruction and nontrivial excitation still separate open obligations.

No numerical Wilson simulation, uniform gap, or official child proof acceptance is claimed by this supplement. YM-32/33 exact staged proofs remain subject to registered upstream parent availability and official replay. The written derivations use elementary Hilbert-space inequalities, Haar change of variables, and finite LP minimax. Standard background on center twists and vortex free energies: E. T. Tomboulis, [RG decimation-based approach to confinement, PoS LAT2005 311](https://pos.sissa.it/020/311/pdf), §3. This does not supply the missing interacting estimate. The [Clay Mathematics Institute problem statement](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) remains the reference for the open continuum problem.
