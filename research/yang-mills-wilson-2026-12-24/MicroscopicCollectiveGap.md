# YM-53B.7 — microscopic sector decomposition, holonomy obstruction certificates and Wilson twist histories

Ilakkuvaselvi Manoharan / LemmaPilot · December 24, 2026 (Chicago) · AI-assisted research draft.

**Status: partial analytic results, not a proof of the uniform interacting continuum gap.** The target B_1(a,V)>=c a for the exact interacting Wilson label kernel of ActionBudgetCoarseTransfer remains OPEN. The preceding two-sided comparison makes that request equivalent, up to common constants, to the unresolved physical transfer gap. This report proves a scale-preserving neutral-sector energy comparison, exact charged-sector tests based on orientation overlap and loop holonomy (including deterministic orientation edges), a path-law comparison for the actual labels, and an explicit Wilson twist-history cost bound. They give concrete sufficient estimates and a counterexample to merely combining microscopic restriction and aggregate gaps. No solution of Yang–Mills existence or mass gap, no claim of independent review, no unconditional weak-coupling estimates assumed or inferred.

## 1. Why the requested estimate cannot be inferred from the current theorem

Use the exact finite-cutoff ground-transformed, gauge-projected Wilson transfer P, stationary law pi, action-budget label projection E and Q_b=E P^b E restricted to functions of labels. Let g_b=1-||P^b||_0 and B_b=1-||Q_b||_0, both norms on the full centered spaces. The preceding actual comparison gives theta B_b<=g_b<=B_b, theta=exp(-4 eta), independent of a,V if the label action budget eta is common. On the physical sector P is positive; the gauge-orthogonal extension has eigenvalue zero and cannot lower the gap. Spectral calculus gives g_b=1-(1-g_1)^b <= b g_1.

Thus if B_b>=B>0 uniformly at b=ceil(tau/a), then
    B_1 >= g_1 >= theta B/b >= theta B a/(tau+a).                (1)
Conversely if B_1>=c a, then g_1>=theta c a and ||P^b||_0<=exp(-theta c tau). In particular, taking a<=tau, (1) gives c=theta B/(2 tau). This equivalence is not a proof of either uniform inequality. At any single finite cutoff strict positivity/compactness gives a positive gap, but no limiting rate follows. The target is the physical mass-gap component; actual selected-phase identification and full continuum reconstruction would still be needed even if it were proved.

## 2. Scale-preserving neutral sector decomposition

The ordinary coarse/fine defect bound can lose a factor of a when both microscopic gaps scale like a. This is not merely an artifact. A refinement in terms of relative boundary energy avoids the loss.

Let K be a finite reversible probability kernel with stationary strictly positive nu. Partition its state space into nonempty sectors S_j. Let Pi f=E_nu[f|sector], f_perp=(I-Pi)f. Let D_in and D_out denote the Dirichlet energies using edges with endpoints in the same and in different sectors, respectively:
    D(f) = D_in(f)+D_out(f) = (1/2) sum_x,y nu(x)K(x,y)|f(x)-f(y)|².
A restriction chain retains within-sector edges, adding exit probabilities to its diagonal. The aggregate chain has stationary sector weights and exactly averaged intersector transition probabilities. Suppose:
    D_in(f)>=u ||f_perp||²,
    D_out(Pi f)>=v Var_nu(Pi f),
    sum_x nu(x) r(x)|f_perp(x)|² <= C D_in(f),                   (2)
where u,v>0, C>=0 and r(x)=sum_{y notin same sector}K(x,y). The first two follow from uniform restriction gap u and aggregate gap v. The third is **relative boundary-energy control**, not merely an estimate of mean exit probability.

Reversibility and |p-q|²<=2|p|²+2|q|² give
    D_out(f_perp)<=2 sum_x nu(x) r(x)|f_perp(x)|²<=2C D_in(f).
The square root of D_out is a seminorm, so by its triangle inequality and Cauchy-Schwarz
    sqrt(D_out(Pi f)) <= sqrt(D_out(f))+sqrt(2C D_in(f)),
    D_out(Pi f) <= (1+2C) D(f).
Orthogonal variance decomposition now proves
    gap(K) >= [1/u+(1+2C)/v]^(-1).                              (3)
All statements include complex observables. For a singleton restriction the within-sector variance is zero; for a single sector use its restriction gap directly. This is a direct finite-chain energy proof in the standard projection/restriction framework, not a claim of a new general-purpose mixing theorem.

**Microscopic scaling.** Suppose u>=u0 a, v>=v0 a, C<=C0 with common positive u0,v0 and finite C0. Then (3) yields
    gap(K) >= a/[1/u0+(1+2C0)/v0].                              (4)
For example r(x)<=r0 a suffices for C<=r0/u0, but (2) also permits large exits at rare boundary states provided their local relative energy is controlled. Estimate (2) is a weighted Poincare/trace inequality on restriction chains; it cannot be replaced by the mere small stationary probability of a rare state. Apply (3) to the actual *neutral quotient* of Q_1 or to any exactly integrated collective sector partition. Actual uniform u0,v0,C0 for the weak-coupling Wilson law are NOT established. This avoids the unwanted a² combination error without assuming that locally equilibrated and global topological modes decouple.

**Explicit countermodel to dropping the third inequality.** For a=1/n, n>=4, take two sectors A and B, each consisting of a bulk and bridge state. Each bulk has stationary mass (1-a)/2; each bridge a/2. From bridge to bulk in the same sector use probability a, and reverse probability a²/(1-a). Connect the two bridges with symmetric probability 1/4; fill rows with holding. Kernel is lazy and reversible. Restricted gap is a/(1-a), aggregate gap a/2. But f=+1 on A bulk, -1 on B bulk and 0 on both bridges has variance 1-a and energy a², hence full gap <=a²/(1-a). This proves both restriction and aggregate gaps can scale linearly while the actual gap deteriorates quadratically. The relative-bound constant necessarily grows in this family. It is not a Wilson counterexample. It demonstrates an exact mathematical obstruction to a tempting inference.

## 3. Charged sectors: orientation overlap and a bulk anchor test

For a finite abelian cut-twist symmetry group H acting freely on the refined labels, choose orbit representatives u and orientation g in H. For fixed b>=1 write exact Q_b as
    Q_b((u,g),(v,h))=q_b(u,v) r_uv(g^(-1)h),
    pi_Z(u,g)=barpi(u)/|H|.
All r distributions are arbitrary on edges with q_b=0. The kernel is equivariant, reversible and positive; detailed balance gives
    w(u,v,k)=barpi(u)q_b(u,v)r_uv(k)=w(v,u,k^(-1)).
For a character chi, functions are f(u,g)=chi(g)F(u). The Dirichlet energy on this sector is exactly
    D_chi(F)=(1/2) sum_u,v,k w(u,v,k)|F(u)-chi(k)F(v)|².          (5)
The neutral quotient energy D_0 on amplitudes h(u)=|F(u)| is <=D_chi(F) by the reverse triangle inequality. If its centered gap is B0>0 then
    Var_barpi(|F|) <= D_chi(F)/B0.                               (6)
For a one-point quotient the left side is zero, and one may take B0=1.

### 3.1 Relative orientation overlap

For a probability r on H and z in H, set (S_z r)(k)=r(z^(-1) k), and o_z(r)=sum_k min(r(k), S_z r(k)). Let
    C_chi(z)=1-|1+chi(z)|/2.
This is strictly positive for chi(z)!=1. Put m=min(r,S_(z^-1)r). Then m<=r and S_z m<=r, so (m+S_z m)/2<=r and sum m=o_z. Decompose r into this positive submeasure plus its positive remainder. The Fourier transform of the submeasure has magnitude at most (1-C_chi(z)) o_z, and the remainder at most 1-o_z. Thus
    |rhat(chi)| <= 1-C_chi(z)o_z(r).                            (7)
This improves on demanding pointwise minority orientation probabilities on every edge. Define exact coarse row overlap and loss
    O_z(u)=sum_v q_b(u,v)o_z(r_uv),
    Dloss_chi(u)=1-sum_v q_b(u,v)|rhat_uv(chi)|.
Then Dloss>=C_chi(z) O_z(u) for each u and any chosen z (which may vary with u). Reversible absolute edge weights and 2|F(u)F(v)|<=|F(u)|²+|F(v)|² imply the stronger energy statement
    D_chi(F) >= sum_u barpi(u) Dloss_chi(u)|F(u)|².               (8)
If Dloss>=d>0 globally, the gap on this entire character sector is >=d.

A **bulk anchor** suffices: let S have barpi(S)>=p>0 and Dloss_chi>=d there. For h=|F| and m0=E h, inequality m0²<=2h(u)²+2(h(u)-m0)² on S gives
    ||F||² <= (1+2/p) Var(h)+(2/p) sum_{u in S} barpi(u)|F(u)|².
Using (6),(8),
    gap_chi >= [(1+2/p)/B0+2/(p d)]^(-1).                       (9)
At microscopic time, B0>=b0 a and d>=d0 a with p common imply a gap proportional to a, without requiring overlap on exceptional or rare label orbits. At physical duration b, uniform B0,d,p give a uniform gap. For that physical-duration case, even average O_z(u)>=s>0 integrated against barpi suffices: since 0<=O_z<=1, mass of O_z>=s/2 is at least s/2 (for a single fixed z with chi(z)!=1). The neutral gap is still required. At microscopic time average O_z>=c a alone does not guarantee common p. These statements are actual exact character-energy comparisons; none bounds the needed Wilson overlap.

### 3.2 A stronger alternative for deterministic orientation edges — holonomy loops

The row test can vanish identically even if a charged sector has a strict gap: edge orientations may be deterministic but have nontrivial holonomy around cycles. Use directed multiedges e=(u,v,k) of positive weight w_e in (5), treating distinct orientations as distinct edges even for the same endpoints. Choose for each u in S a distribution on nonempty finite loops gamma from u back to u, following these edges. Write L_gamma for length, k_gamma for the ordered product of edge orientations and n_e(gamma) for the number of traversals of e. Assume
    E_{gamma|u}|1-chi(k_gamma)|² >= kappa>0     for u in S,
    sum_{u in S} barpi(u) E_{gamma|u}[L_gamma n_e(gamma)]
        <= C_path w_e                        for every e.        (10)
The weighted path cost is exact in the true coarse edge weights; it must not be evaluated from a different Gibbs sampler. Telescoping the differences along gamma with the accumulated unit-modulus phase shows
    |1-chi(k_gamma)|² |F(u)|²
       <= L_gamma sum_{e in gamma} |F(e.start)-chi(e.orientation)F(e.end)|².
Average, sum over u and apply (10), obtaining
    D_chi(F) >= (kappa/(2 C_path)) sum_{u in S} barpi(u)|F(u)|².   (11)
Use (9) with d=kappa/(2C_path), or the direct full-anchor bound if S is all orbits. In particular B0>=b0 a, C_path<=C1/a, common p and kappa>0 would yield a linear microscopic charged gap. At physical duration the required C_path is bounded. All path congestion factors matter; existence of one center-twisting route or uniform orientation in the stationary distribution alone is insufficient. A finite signed triangle calibration in the tests has deterministic orientation on every edge, row loss zero, but a frustrated loop with product -1 yielding a strict lower bound. It is not a Wilson simulation.

Combine neutral (4) with charged (9) or (11), taking the minimum over all characters (finite for fixed group), then use (1) if working at physical duration. This includes all functions on the full refined labels by finite Fourier decomposition, provided every actual quotient/character bound is established. For center-trivial groups only the neutral obligation remains. The neutral quotient can still contain collective winding/topological observables; fixing the center is not a classification of topology.

## 4. Actual Wilson path weights and label Markovization without assuming lumpability

The exact label process Z(X_t) of stationary P need not be Markov. For the action-budget cells (1) of ActionBudgetCoarseTransfer, set d=exp(-2 eta). For x,x' of the same label the whole next-row probability comparison P(x,dy)>=d P(x',dy) holds. Taking averages over arbitrary conditional distributions on that label shows that the conditional law of Z_{i+1} given any finite label history ending at z is within factors d and d^(-1) of the exact one-step compressed row Q_1(z,.). The first transition given only Z_0 is exactly Q_1. Consequently for path z_0,...,z_l with l>=1, actual stationary label probability J_l and artificial Markov probability M_l=pi_Z(z_0) product_i Q_1(z_i,z_{i+1}) obey
    d^(l-1) M_l <= J_l <= d^(-(l-1)) M_l.                       (12)
No assumption of hidden conditional independence. Summation transfers this to events and nonnegative path functionals, and endpoint Dirichlet forms are within the same factors for Q_l versus Q_1^l. In particular if eta<=k a (further refine the action-budget partition, e.g. each coordinate diameter <=k a/(beta J)), and l=ceil(tau/a), then the comparison factors are bounded by exp(2 k tau) uniformly. The price is even finer cells and no claim of computational efficiency. At fixed eta the path comparison deteriorates exponentially in the number of microscopic steps, although the earlier endpoint comparison stays uniform. Equation (12) permits actual Wilson-history weights to be used in a path-certificate search with explicit controlled distortion on fixed physical intervals, but does NOT create either a neutral gap or a bounded path congestion by itself.

## 5. Actual Wilson twist-history action bound and an averaged sufficient criterion

Let T^0 be the unprojected temporal-gauge Wilson transfer, with the same positive invariant ground h as the gauge-projected T (strict positivity and gauge invariance imply uniqueness/invariance; projection commutes). Let P^0 be its ground-transformed kernel and A_g spatial gauge averaging. Then P=P^0 A_g=A_g P^0 and P^b=(P^0)^b A_g for b>=1. For actual unprojected path conditional on x_0, its density is proportional to the product of temporal factors exp(-beta V(x_{t,i} x_{t+1,i}^-1)), internal spatial plaquette factors and endpoint half-weights, multiplied by h(x_b)/h(x_0) lambda0^(-b). This follows by cancellation of all intermediate ground factors. The final independent Haar gauge averaging implements the projected endpoint row. Here V is the normalized real trace deficit of the actual unitary representation, included for temporal and spatial plaquettes.

Take a periodic spatial direction and a transverse cut of m_cut links (a noncontractible center symmetry). Let z be a central element and choose A in the represented Lie algebra with exp(A)=rho(z) arising from a one-parameter subgroup of connected G. At time t multiply each positively oriented cut link on the left by c_t^+=exp(t A/b) or c_t^-=exp(-t A/b), interpreted in G. Endpoints t=0 unchanged, t=b twisted by z or z^-1. Each path transformation preserves product Haar in internal and final coordinates; the final spatial action and ground h are unchanged by the center twist. The transformations can act on arbitrary fields, not just flat configurations. Let Delta_+, Delta_- be the full beta-weighted action changes on an original path, including every internal spatial term. At each temporal edge crossing the cut,
    Re tr rho(c_t U c_(t+1)^-1)/dim = Re tr (D U)/dim,
where D=exp(-A/b) for the plus path and D^-1 for minus. The average change of the two deficits is
    Re tr[(I-(D+D*)/2) rho(U)]/dim
      <= ||I-D||_op²/2 <= ||A||_op²/(2 b²).
This uses I-(D+D*)/2=(I-D)*(I-D*)/2 and unitary trace norm bound. All other temporal edges unchanged. Let C_sp(path) be the sum of the two spatial action changes divided by two, including beta, over t=1,...,b-1 (ends contribute zero). It is an exact signed quantity on the interacting Wilson path. Hence
    (Delta_+ + Delta_-)/2 <= beta m_cut ||A||_op²/(2 b)+C_sp(path).
                                                                    (13)
No good-field bound on temporal plaquettes is needed for this **symmetrized** temporal cost. C_sp is not zero for general noncentral interpolation: intermediate spatial plaquettes crossing the cut can change. For an ordinary nondegenerate cut-crossing plaquette, rotate the ordered product (and invert the plaquette if needed, which leaves V unchanged) so that its holonomy is X D_sp^(-1) with X the product of the first three links and D_sp the transverse link connecting the two cut crossings on the side where the left multipliers attach. Twisting its two oppositely oriented cut links gives c X c^(-1) D_sp^(-1) or c^(-1) X c D_sp^(-1). In the representation let U=Ad_c act on matrices with normalized complex Hilbert-Schmidt inner product and use its real part. The average deficit change equals
    Re <D_sp,(I-(U+U*)/2) X>_HS
       = (1/2) Re <(I-U) D_sp,(I-U) X>_HS
       <= (1/2)||[c,D_sp]||_HS ||[c,X]||_HS.                  (13a)
This follows from unitarity of conjugation, not approximate commutativity. It identifies the spatial-action control as a sum of products of actual commutator norms for such plaquettes. The formula does not assume those products are small at weak coupling; a small plaquette deficit by itself does not force commutators with a chosen c to be small. At degenerate periodic lattice sizes use the actual signed action difference instead of this two-crossing formula. A deterministic upper bound for C_sp is 2 beta M_cut (b-1) with M_cut the number of spatial plaquettes incident to the cut. This is not useful uniformly. In the prescribed continuum scaling m_cut~a^-2, beta~log(1/a), b~1/a, even the displayed temporal upper bound grows like beta/a at fixed cross-sectional area. Thus (13) is not the missing uniform estimate. More refined spatial/temporal twist paths or actual relative action estimates are necessary.

**Conversion from actual path costs to charge-sector overlap, without posterior pointwise good-field bounds.** Fix starting x and row law mu on endpoints of the unprojected path. Let G_x be any measurable set of original histories on which min(Delta_+,Delta_-)<=L, L>=0, and choose a measurable disjoint split G_x^+, G_x^- satisfying the corresponding inequalities. For each sign the mass of the transformed histories ending in z^{sign} A for any endpoint event A is at least exp(-L) times the original good-sign mass ending in A, by Haar preservation and the exact changed action density. Thus the overlap between mu and its twisted pushforward is >=exp(-L) Prob(G_x^sign) for that sign (common submeasure). Gauge averaging cannot decrease overlap and commutes with center twists, nor can projection to center-equivariant labels decrease overlap. Average over pi given Z_0=(u,e). The good-sign probabilities average over x in the cell; use the larger sign to obtain
    max(O_z(u),O_(z^-1)(u)) >= (1/2) exp(-L) Prob(G | Z_0=(u,e)).
                                                                    (14)
This works even if the preferred sign depends on the initial orbit. (7) has equal C_chi(z)=C_chi(z^-1). In fact the same common mass of a row and its translate equals that for the inverse translate. Either form suffices. For a character with chi(z)!=1, (8) and (9) therefore give a gap if the exact good-history probabilities and neutral quotient bound are controlled on a common stationary-positive-mass set of orbits. At physical duration it would even suffice to obtain a uniform nonzero *stationary average* of the good-event probability: threshold at half its mean to obtain such an anchor set. For the microscopic criterion require uniform scaled d and anchor mass, or use the physical-duration criterion with (1).

Equations (13)-(14) rigorously reduce one charged-mode obligation to explicit action costs and true Wilson history mass, without replacing the stationary law or assuming a relative posterior in every terminal label. They do not prove a uniform L or good-history probability. Mere symmetry or endpoint action invariance does not justify dropping intermediate spatial plaquettes. The construction is only for the nontrivial finite center and appropriate periodic cut; the neutral quotient estimate remains essential. Uniformity of (13) is not claimed, nor is this a proof of confinement or of the physical mass gap.

### 5.1 Calibration: decoupled compact-group kinetic reference

The previous compact connected kinetic reference bound from MultiscaleWilsonBounds gives centered single-link convolution gap >=c_G/(1+beta), with normalized Haar and kinetic density p_beta. Its normalizer bounds give ||p_beta||_2<=C (1+beta)^(dim(G)/4), using ||p_beta||²_2=Z_(2 beta)/(Z_beta)². After b steps,
    ||p_beta^{*b}-1||_2 <= C (1+beta)^(dim(G)/4)
                         exp[-c_G (b-1)/(1+beta)].
The exact unprojected decoupled J-link kernel is a product of left/right translates of these densities. Telescoping product measures gives total variation distance from Haar product <=J/2 times this L2 bound. The bound is row-uniform, and gauge average and label projection cannot increase TV. For J polynomial in 1/a at fixed physical volume, beta=O(log(1/a)), b=ceil(tau/a), this tends to zero, so overlap with any fixed center-twisted row tends to one by the triangle inequality through invariant Haar. This validates the overlap gate for the **kinetic reference** in that ordered limit, not the interacting law or unlimited simultaneous volume growth. The actual spatial multipliers and Perron state alter path weights; no product-measure replacement is justified there.

## 6. Milestones and remaining obligations

- YM-53B.7a **proved analytically:** scale-preserving restriction/aggregate/relative boundary-energy theorem, explicit finite counterexample to dropping the relative boundary estimate.
- YM-53B.7b **proved analytically:** exact magnetic/character Dirichlet form, relative translated-row overlap, positive-mass anchor test and weighted holonomy-loop certificate, with no assumption of random phase on each edge.
- YM-53B.7c **proved analytically for actual finite cutoff:** controlled label history Markovization; actual Haar-preserving Wilson twist path action and overlap inequality. Uniform weak-coupling cost and probability unresolved; reference overlap proved only for decoupled kinetic kernel.
- YM-53B.7d **OPEN:** construct a physical neutral-sector partition and prove u0,v0,C0 uniformly (or direct quotient Poincare bound); obtain positive-mass charge-row overlap or bounded weighted frustration congestion on the actual interacting law. Then (1),(4),(9),(11) close the microscopic gap criterion.
- YM-54/55 **OPEN:** selected-phase continuum identification and full relativistic reconstruction, with nonzero interacting trace/curvature excitation.
- YM-32/33 staged exact H2 proofs unchanged. No new upstream target, submission or merge claimed.

Scalar Lean candidates and exact finite regression tests accompany this draft. They test only supporting arithmetic and finite algebra, not the interacting weak-coupling inequalities or operator reconstruction. A genuine proof of B_1(a,V)>=c a remains unachieved. Standard background: [Clay problem statement](https://www.claymath.org/millennium/yang-mills-the-maths-gap/), Jaffe–Witten [official formulation](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf); M. Jerrum, J.-B. Son, P. Tetali, E. Vigoda, [Elementary bounds on Poincare and log-Sobolev constants for decomposable Markov chains](https://arxiv.org/abs/math/0503537), 2004. The finite energy, Fourier, flow and trace arguments are written out above; no external citation is asserted to supply a missing Wilson estimate.
