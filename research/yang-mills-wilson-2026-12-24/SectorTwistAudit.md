# YM-53B.7d — uniform Wilson plaquette energy, fixed-frame obstruction and tree-aligned twist

Ilakkuvaselvi Manoharan / LemmaPilot — Dec 24, 2026 (Central time). AI-assisted research draft; not independently reviewed.

**Status:** a volume-uniform weak-coupling estimate for the actual ground-state Wilson measure is established analytically below; the four requested sector/collective gap estimates are NOT established in the continuum scaling. We also prove an obstruction to the previous particular twist transport and a constructive replacement, and isolate precise remaining energy and mixing obligations. This is not a counterexample to the mass gap or a proof of Yang–Mills existence. No claim of novelty of standard Haar, entropy or concentration arguments.

## 1. Actual Wilson weak-coupling energy estimate (uniform in spatial volume)

Take a finite nondegenerate periodic three-dimensional cubic spatial lattice with N sites, J=3N positively oriented links and M=3N spatial plaquettes (rectangular periods are allowed, all >=3). Fix a compact connected matrix Lie group G, a faithful finite-dimensional unitary representation rho, normalized Haar lambda, dimension d_G and normalized matrix trace tr. Write ||A||_2=(tr(A*A))^(1/2), V(g)=1-Re tr rho(g)=||I-rho(g)||_2^2/2. For beta sufficiently large define
    S_sp(x)=sum_p V(U_p(x)), S_t(x,y)=sum_i V(x_i y_i^-1),
    C(x,y)=S_t(x,y)+(S_sp(x)+S_sp(y))/2,
    T^0_beta(x,y)=exp(-beta C(x,y)).
This is the actual interacting temporal-gauge transfer, not the kinetic reference. Its strictly positive compact symmetric kernel has positive normalized Perron vector h and positive leading eigenvalue Lambda. Gauge averaging commutes with it, h is gauge invariant by uniqueness, and gives the same ground normalization for the gauge-projected physical transfer. Spatial translations also preserve h. The actual unprojected ground Markov kernel is
    P^0_beta(x,dy)=T^0_beta(x,y)h(y)/(Lambda h(x)) lambda^J(dy),
with stationary pi=h^2 lambda^J. Use the unprojected paths for actual twist changes and gauge-average the final row as in the previous reports.

**Proposition.** There exists C_G<infty depending on the fixed group, representation and lattice coordination only (not J, spatial volume or beta), with
    E_{pi P^0} C(X,Y) <= C_G J / beta.
In particular each spatial or temporal plaquette expectation in a given coordinate orientation obeys
    E V(U_p) <= 3 C_G / beta.                                      (15)
For temporal plaquettes the expectation is under the stationary temporal-gauge edge law; spatial ones use pi. These are unconditioned expectation estimates, not posterior or essential-supremum bounds.

**Proof.** Let Z(s)=integral exp(-s V(g)) d lambda(g). Smooth exponential coordinates of a compact matrix Lie group give lambda({||rho(g)-I||_2<=r})>=c r^d_G for 0<r<=r0. Faithfulness implies V vanishes only at identity, and in that same chart it is bounded above and below by fixed positive multiples of the squared coordinate norm; the complement has positive minimum. Integrating the Gaussian upper bound in the chart and using exponential decay elsewhere gives Z(s)<=C s^(-d_G/2) for s>=1. Constants can be chosen uniformly for the fixed G,rho.

Let B_beta be the Haar-product set in which every link is within beta^(-1/2) of I in normalized Hilbert-Schmidt norm. For x,y in this set, a product of four unitary matrices within r of identity is within 4r (telescoping), and a product of two within 2r. Thus C(x,y)<= (8 M+2 J)/beta=10J/beta. The normalized indicator of B_beta is a Rayleigh trial, so
    Lambda >= exp(-10 J) lambda^J(B_beta)
           >= exp(-10 J) c^J beta^(-d_G J/2).                     (16)
No independent-link hypothesis about the interacting measure is used.

Compare the actual conditional edge P^0_beta with the normalized reference row
    R_{beta/2}(x,dy)=Z(beta/2)^(-J) exp[-beta S_t(x,y)/2] lambda^J(dy).
Its normalization is exactly the product normalizer by Haar invariance; it is used only as an entropy reference. The conditional KL divergence averaged over pi is nonnegative. The ratio of densities gives exactly
    0 <= E_pi D_KL(P^0_beta(x,.) || R_{beta/2}(x,.))
       = -beta E S_sp(X) - (beta/2) E S_t(X,Y)
         - log Lambda + J log Z(beta/2).
The log h(Y)-log h(X) terms cancel under stationarity (h is continuous and strictly positive on a fixed compact lattice). Since all deficits are nonnegative,
    (beta/2) E C <= J log Z(beta/2) - log Lambda
       <= J [10 - log c + log(C 2^(d_G/2))].
Taking C_G=2 max(1,10-log c+log(C 2^(d_G/2))) proves the bound. Translation invariance makes each orientation expectation constant over its N plaquettes, and that orientation's total is bounded by E C. This gives (15). The kinetic reference is not substituted for the actual law. In contrast to an entropy comparison with raw Haar, the reference normalizer cancels the logarithmic beta factor.

## 2. Why the previous fixed-frame cut interpolation fails as a good-history certificate

Now specialize to an irreducible faithful representation with a nontrivial center element z and a fixed one-parameter path c(s)=exp(sA), c(0)=I, c(1)=rho(z), which is non-scalar at some interior point (e.g. defining SU(2) representation). For a periodic cut of m transverse sites/links, the ordinary crossing spatial plaquettes number M_cut=2m. For a path of b steps let c_t=c(t/b). The transport from MicroscopicCollectiveGap multiplies the cut links on the left by c_t or c_t^-1 at slice t. The unchanged sheet is the two-dimensional transverse layer on the left-multiplier side. A crossing plaquette can be written U=X D^-1, where X and D are parallel paths from sheet vertex v to adjacent sheet vertex w (D is one sheet link). Its transformed trace is tr(c_t X c_t^-1 D^-1), or the inverse-sign version. All matrices below are in the representation.

**Exact gauge average.** At each internal slice the stationary marginal pi is invariant under independent gauge transformations at all spatial vertices. For v!=w, X -> g_v X g_w^-1 and D -> g_v D g_w^-1. Average this transformed trace over independent Haar g_v,g_w. By Schur's lemma integral g^-1 c g = tr(c) I (it commutes with rho(G) and has trace tr(c)). Cyclicity gives
    E_g Re tr(c g_v X g_w^-1 c^-1 g_w D^-1 g_v^-1)
       = |tr(c)|^2 Re tr(X D^-1).
The sign-reversed identity is identical. Thus the conditional gauge-average spatial deficit increase on each genuine crossing plaquette is exactly
    k_t Re tr(U),  k_t=1-|tr(c_t)|^2 in [0,1].
In particular its unconditional expectation is k_t (1-E V(U)). By (15) it approaches k_t uniformly in volume as beta grows. The integrated positive number I_A=integral_0^1 (1-|tr(c(s))|^2)ds is strictly positive: equality |tr(c)|=1 for a unitary implies it is scalar. For b large, sum_{t=1}^{b-1} k_t >= kappa b for kappa=I_A/2>0. Consequently the expected spatial cost grows at least as beta M_cut kappa b (1-3C_G/beta). Plaquette closeness alone does not control a fixed noncentral frame.

**High-probability obstruction, not just a mean.** Let mu be the stationary *unprojected* path law. It is invariant under the same gauge transformation at each time (not separate independent gauges at each time). For any sampled path apply independent Haar g_v at sheet vertices, constant across t, leaving all other vertex gauges identity. This preserves mu exactly. Let D_path=sum_{t=1}^{b-1}sum_{p crossing} V(U_{t,p}), which is invariant under these gauges. From (15) and Markov,
    mu(D_path > kappa M_cut b/2) <= 6 C_G/(kappa beta).
For every other path the conditional gauge expectation of the signed spatial cost is at least beta kappa M_cut b/2: sum k_t Re tr U >= M_cut sum k_t - D_path. For either sign the spatial cost is a function of m independent gauge variables; changing one variable affects at most four transverse sheet edges, each once per internal slice, and a real normalized trace changes by at most 2. Its bounded difference is <=8 beta b. The standard bounded-differences lower-tail inequality therefore implies
    Pr_g(spatial cost < beta kappa M_cut b/4)
       <= exp[-2 (beta kappa M_cut b/4)^2 /(m (8 beta b)^2)]
       = exp[-kappa^2 m/128].
Here the probability is conditional on the original good path. No time-independence or spatial mixing of the Wilson fields was assumed. The concentration is only over the exact independent Haar gauge symmetry.

For each sign the deterministic absolute temporal cost is <= beta m ||A||_op: each of mb temporal factors changes by at most ||A||_op/b. Endpoint spatial and ground weights are unchanged under the final center twist. Hence for sufficient b (e.g. b>=4||A||_op/kappa) the total action increase Delta_+ or Delta_- is >= beta kappa m b/4 on the above spatial-good event. Simultaneous gauge invariance, Markov and the union bound give
    mu(min(Delta_+,Delta_-) < beta kappa m b/4)
       <= 6 C_G/(kappa beta) + 2 exp[-kappa^2 m/128].             (17)
(The weak inequality at the threshold can be handled by choosing a strictly smaller threshold.) For fixed physical duration b~tau/a, fixed positive cross-sectional area m~a^-2, beta->infty, this tends to zero. Thus the particular fixed-frame transport cannot produce a stationary positive-mass event of bounded action increase as required by the good-history gate of YM-53B.7c. For an invertible Haar-preserving transport F, its *path* overlap with mu equals E_mu min(1,exp(-Delta_{F^-1})); (17) also bounds either such path overlap by the RHS plus exp(-beta kappa m b/4). Projection to endpoints can increase overlap. This is NOT an upper bound on the actual endpoint charge overlap, nor a lower/upper bound on the actual spectral gap. It identifies an unsuccessful transport strategy, not an obstruction to Yang–Mills mass gap. The conclusion does not apply to Abelian representations or interpolations with no nonscalar segment.

## 3. A replacement: tree-aligned exact Wilson twist transport

Keep the same sheet and choose a deterministic spanning tree of its transverse link graph, root r, and parallel transports M_{t,v} along the tree, with M_{t,r}=I and D_{t,vw} M_{t,w}=M_{t,v} on oriented tree edges (D_{vw} maps w to v; inverse for reversed edge). Define
    C_{t,v}=M_{t,v} c_t M_{t,v}^-1.
Multiply each cut link at its left endpoint v on slice t by C_{t,v}. The sheet links are unchanged. Conditional on every sheet link, the changes are left Haar translations on the distinct cut link variables, so the full path map preserves product Haar and its inverse uses C_{t,v}^-1. The initial path endpoint is untouched; at t=b all C_{b,v}=z, irrespective of M, so the final endpoint is exactly the same center twist as before. The endpoint spatial factor and h remain invariant. One may add an independent Haar root orientation conjugating c_t for simultaneous gauge covariance; the identities hold for every fixed orientation and do not require this addition.

For a crossing plaquette U=X D^-1, its transformed matrix is C_v X C_w^-1 D^-1. **On tree edges this is exactly C_v U C_v^-1**, since C_v D = D C_w. Thus its Wilson action is unchanged pathwise, even when fields are far from a chart. For a nontree edge let H_{t,vw}=M_{t,v}^-1 D_{t,vw} M_{t,w}, the corresponding based fundamental loop holonomy. Define
    delta_sp=||C_v-D C_w D^-1||_2=||[c_t,H_{t,vw}]||_2.
Cyclicity expresses the new trace as tr(E_sp U), E_sp=(D C_w D^-1)^-1 C_v, a unitary with ||I-E_sp||_2=delta_sp. For the temporal cut plaquette U=x_{t,v} x_{t+1,v}^-1 the trace becomes tr(E_t U) with E_t=C_{t+1,v}^-1 C_{t,v}, delta_t=||C_{t,v}-C_{t+1,v}||_2. All other plaquettes unchanged. In particular, since telescoping products are isometries for unitary multipliers,
    delta_t <= ||c_{t+1}-c_t||_2 + 2 ||M_{t+1,v}-M_{t,v}||_2
             <= ||A||_op/b + 2 sum_{e in tree path r->v} ||D_{t+1,e}-D_{t,e}||_2.
The last sum can grow with tree path length; it cannot be bounded uniformly by (15) without further correlations.

For any unitary E,U, writing delta=||I-E||_2,
    V(EU)-V(U)=V(E)+Re tr[(I-E)(U-I)]
                <= delta^2/2 + delta sqrt(2V(U)).
The equality uses cyclic trace; the upper bound is Hilbert-Schmidt Cauchy-Schwarz. It follows pathwise for either sign (compute corresponding E) that, with D=sum delta_p^2 and V_aff=sum V(U_p) over affected temporal plaquettes and nontree spatial plaquettes,
    Delta <= beta [ D/2 + sqrt(2 D V_aff) ].                    (18)
Tree plaquettes have zero cost exactly. The actual nonlinear ground-state path weights are retained, and the measure-preserving cost-to-overlap argument of YM-53B.7c now applies to this new transport. This removes the artificial fixed-frame spatial cost, but a spanning tree has many nontree edges; its fundamental loops may be macroscopic or winding. In addition delta_t contains the varying tree frame. Uniform control of (18) on a positive-mass set still requires actual Wilson holonomy and temporal frame estimates. Even on a time-static frame with trivial loop defects the simple linear interpolation's explicit temporal budget beta m ||A||^2/(2b) is not uniform in the stated scaling. No claim that this transport attains bounded cost. The failure in (17) is specific to the old transport; the new one eliminates its tree-edge mechanism rather than proving the gap.

**Design obstruction for the *absolute-cost* gate itself.** For any sequence of unitary multipliers on a cut link with C_{0,v}=I and C_{b,v}=z (not just the linear interpolation or the chosen tree frame), the triangle inequality and Cauchy-Schwarz give sum_{t=0}^{b-1} ||C_{t+1,v}-C_{t,v}||_2^2 >= ||z-I||_2^2/b. Hence D >= m ||z-I||_2^2/b in (18). Its nonnegative RHS is at least beta m ||z-I||_2^2/(2b), which diverges as beta/a at fixed positive cross-sectional area and duration. Therefore a bounded RHS in (18) is **impossible for every such cut-only multiplier sequence** in that scaling. This is a lower bound on the sufficient upper-bound expression, NOT a lower bound on Delta or a bound on physical overlap. The tree-aligned map still gives exact tree-edge cancellation and a useful signed-action identity, but the next strategy must exploit cancellations in the true interacting signed action, a wider-support twist coupled to the gauge field, or weighted endpoint holonomy loops rather than trying to prove an impossible absolute-cost gate. The result follows directly from the displayed temporal defect identity, with no probabilistic assumption.

## 4. Neutral restriction and relative boundary energy: actual row-comparison gate

For the center-neutral quotient of the exact finite label kernel, a sector that is the union of microcells can have bounded **orbit-action diameter**: for every pair of slice representatives in the union (up to null sets) there are spatial gauge and central cut symmetries aligning the two slices with beta sum_i ||rho(x_i)-rho(x'_i)||_op <= eta. The neutral output label is invariant under central twists; the gauge-projected transfer row is gauge invariant in the starting slice. Thus, applying the temporal row-ratio argument in ActionBudgetCoarseTransfer before averaging cells/orbits, all exact neutral rows within such a sector satisfy mutual comparison factor d=exp(-2 eta). This assumption on diameter is a deterministic geometric gate, true for locally action-budget-refined sectors, not known for sectors defined by physical-scale holonomy alone.

Write nu for exact neutral label probability, Q for one-step neutral kernel, S for a sector, p_S=nu(S)^(-1) sum_{x,y in S} nu(x)Q(x,y). Comparing rows in S then reversing by detailed balance and comparing rows again gives for x,y in S:
    Q(x,y) >= d^2 p_S nu(y)/nu(S).
The restriction gap is at least d^2 p_S (adding exits to holdings, compare internal Dirichlet energy to conditional independent resampling). For any sector-centered residual f_perp, the weighted exit energy on S is <= d^-1 (1-p_S) sum_{x in S} nu(x)|f_perp(x)|^2. Hence relative boundary constant on S <= (1-p_S)/(d^3 p_S). If common eta and p_S>=p_*>0 on all sectors, both restriction equilibration and boundary control are uniform. Such a return probability is not implied by small diameter, particularly at microscopic steps in finely refined cells. More generally, the two-sided row comparison works across different sectors with a common diameter bound, giving unconditional full energy >=d^2 [within variance + aggregate sector energy] without an internal-retention hypothesis. This bypasses the relative-exit gate for this class of partitions, but only reduces the problem to the exact aggregate gap on those sectors; it is not uniform mixing of physical sectors. No estimate of the necessary actual intersector transitions follows from (15) or from gauge alignment.

## 5. Status and next exact obligation

- YM-53B.7d-E: PROVED ANALYTICALLY on the actual stationary finite Wilson ground transfer: each spatial and temporal plaquette orientation has uniform mean deficit O(1/beta), (15).
- YM-53B.7d-N: PARTIAL: exact neutral row-comparison sector equilibration/relative boundary gates; the required diameter and return or aggregate conditions on a physical-scale sector partition remain unproved.
- YM-53B.7d-I: OPEN: uniform actual intersector gap >=v0 a (or fixed-duration aggregate gap). Stationary masses, unconditional plaquette energy and finite positivity do not suffice.
- YM-53B.7d-H: PROVED obstruction for the previous fixed-frame transport (17); PROVED Haar-preserving tree-aligned construction, tree-edge cancellation and cost certificate (18). OPEN: positive-mass bounded true signed action, actual endpoint overlap or weighted holonomy-loop congestion at physical duration. The absolute norm budget (18) cannot be bounded uniformly for cut-only multipliers; a different estimate or transport is necessary.
- B_1(a,V)>=c a and uniform physical-duration contraction remain OPEN. If the neutral and charged gates are supplied, previous YM-53B.7 establishes the desired implication. YM-54/55 continuum identification and reconstruction remain separately OPEN. YM-32/33 staged exact H2 files unchanged, awaiting registered upstream parents and eligible replay.

The accompanying regression and Lean files check supporting finite algebra/scalar inequalities only; they do not formalize Haar, entropy, concentration, limiting Wilson fields or the actual mass gap. No public upstream proof submission is justified by these results.

Background: [Clay Yang–Mills problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/); entropy nonnegativity and Schur's lemma (proofs/arguments above); [bounded differences inequality, Stanford STAT 300B notes](https://web.stanford.edu/class/stats300b/Slides/06-concentration.pdf#page=25). The action and entropy estimates are derived here; no source is asserted to resolve the outstanding Wilson gap.

## Verification receipt

Lean 4.33.1 compiled the exact supporting scalar file (blob `038743dd2317a3d28b2de2e2f39cdb407205a730`), seven declarations; two axiom-free, five using only propext and Quot.sound. All 99 finite regressions and the 18-case sweep passed in the private source-side audit. The analytical measure arguments and unresolved Wilson spectral estimates are not kernel-certified.
