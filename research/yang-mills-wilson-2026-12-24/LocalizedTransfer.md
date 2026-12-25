# YM-52B / YM-53B — conditional-channel localization of the Wilson transfer
Ilakkuvaselvi Manoharan / LemmaPilot — 2026-12-24. AI-assisted analytical draft. Not a Lean certification, novelty claim, or Yang–Mills solution.

## 1. Exact bridge for the actual transfer (YM-52B)

Use the finite Wilson transfer T, its positive normalized ground state phi, S=T/lambda0, pi=phi² Haar, and the reversible stationary Markov operator P from the prior Wilson construction. Fix a physical duration tau>0 and b=ceil(tau/a). Set K=P^b and let (X,Z) have joint law pi(dx) K(x,dz). Reversibility makes E[f(X)|Z]=Kf(Z). For real or complex f in L²(pi),

    E Var(f(X)|Z) = ||f||² - ||Kf||²
                 = <f,(I-P^(2b))f>.

Variance here is E|f-Ef|². The identity follows by orthogonal projection onto functions of Z. In particular no pointwise kernel minorization across the entire spatial lattice is necessary if the following conditional energy can be estimated.

For a set B of spatial links, U=X_{outside B}, let pi_u be the conditional law of X_B given U=u. Let nu_u be the law of Z given U=u and mu_(u,z) the posterior law of X_B. Define

    D_B(f) = E Var(f(X)|U)
    D_B^post(f) = E Var(f(X)|U,Z).

The conditional variance decomposition, conditioning first on Z and then on (U,Z), implies D_B^post <= E Var(f(X)|Z). Consequently for any family B_j with nonnegative weights w_j summing to one,

    ||f||² - ||P^b f||² >= sum_j w_j D_Bj^post(f).       (1)

Gauge invariance: each spatial gauge transformation is a product of coordinate transformations on the retained and removed links. The ground state and pi are invariant; P commutes with the action (and the finite projected kernel is gauge invariant in both endpoints). Since the sigma-algebra of outside coordinates is preserved, its conditional-expectation projection commutes with gauge transformations. The conditional energy inequalities apply on the gauge-invariant sector and hence to the whole physical vacuum complement, not only finitely many test vectors. Disintegrations are used almost everywhere, not as a choice of gauge fixing.

Suppose the blocks (possibly unions of many disjoint tiles in a color) satisfy the following two bounds for gauge-invariant f:
- **G (global block variance factorization):** sum_j w_j D_Bj(f) >= gamma Var_pi(f), with gamma>0.
- **L (localized channel loss):** D_Bj^post(f) >= kappa D_Bj(f), uniformly over j, with 0<kappa<=1.

Combining (1), G and L proves for every gauge-invariant mean-zero f

    ||P^b f||² <= (1-kappa*gamma)||f||².
    ||S^b|phi^perp|| <= sqrt(1-kappa*gamma).

Choose any q in (sqrt(1-kappa*gamma),1) (or q=the bound if positive). If gamma,kappa are uniform in the ordered mesh/volume tails, this gives the desired *rounded* physical duration tau_a=ab. Since S is positive and H=-log(S)/a, it also gives a fixed duration tau: exp(-tau H)=(S^b)^(tau/(ab)) by spectral calculus, so its centered norm is at most q^(tau/(ab)). For a<=tau, ab<=2tau, and the common bound sqrt(q)<1 holds at duration exactly tau. This addresses the rounding rigorously, without interchanging limits. Continuum identification still requires YM-54/55.

Neither G nor L has been established uniformly for the interacting connected 4D Wilson system at logarithmically running coupling. They are explicit, separate targets, not a proof of the gap.

## 2. Actual conditional kernel and rare-field bound (YM-53B)

Write p_b(x,z)>0 for the density of P^b with respect to pi. For fixed u,
m(u,z)=int p_b((u,x),z) pi_u(dx). The conditional law nu_u(dz)=m(u,z)pi(dz); Bayes' formula gives l_x(z)=p_b((u,x),z)/m(u,z) and posterior mu_(u,z)(dx)=l_x(z)pi_u(dx). Thus

    J_u(x,y) = int l_x(z) l_y(z) nu_u(dz)
             = int p_b((u,x),z)p_b((u,y),z)/m(u,z) pi(dz).
    D_B^post(f) = 1/2 int pi(du) pi_u(dx) pi_u(dy)
                     J_u(x,y) |f(u,x)-f(u,y)|².          (2)

Proof: conditional variance is half the expected squared difference of two independent posterior draws. Apply Tonelli, including for nonnegative extended integrals. The actual J is symmetric and has rows integrating to one: int l_y(z)pi_u(dy)=1 and int l_x(z)nu_u(dz)=1. It is the positive stationary Markov kernel obtained by passing through Z and sampling X_B from the posterior. Formula (2) is for the actual ground-transformed transfer, not the finite-temperature periodic law.

Let A_u be a symmetric exceptional pair set. Suppose J_u>=c>0 off A_u and sup_x pi_u({y:(x,y) in A_u})<=epsilon<1/2, for almost every u, with essential supremum. Subtract the conditional mean g=f-E[f|U]. Symmetry and |g(x)-g(y)|²<=2|g(x)|²+2|g(y)|² give

    D_bad <= 2 epsilon D_B(f).
    D_B^post >= c(1-2 epsilon) D_B(f).                  (3)

This is a relative form remainder, not merely a global probability bound. It avoids asking for a small Hilbert–Schmidt norm over the entire configuration space. A sufficient pointwise likelihood condition is: for every x outside conditional null sets, nu_u({z:l_x(z)<alpha})<=delta<1/2. Then the two good sets for x,y overlap with mass >=1-2delta, so J_u>=alpha²(1-2delta). This strong condition can itself deteriorate in large blocks.

**Important limitation:** even for independent local channels the minimum J on a large block can decay exponentially in the number of tiles, although the actual centered norm stays bounded away from one. Do not use the whole-color density minorization as a credible volume-uniform strategy without additional structure.

## 3. Tensorized channel norm: avoid exponential product losses

For fixed outside data u the conditional expectation C_u : L²(pi_u)->L²(nu_u) maps h to E[h(X_B)|U=u,Z]. It maps constants to constants and centered functions to centered functions. Its squared centered norm r_u² is the maximal squared correlation of X_B and Z. If r_u<=r<1 almost everywhere then

    D_B^post >= (1-r²) D_B.

If the conditional joint law factorizes into finitely many independent tile pairs (X_i,Z_i) (an independent nuisance Z is harmless), C_u is the tensor product of the individual C_i. Decompose each input L² into constants and its centered complement, and tensor the orthogonal direct sums. On a summand with nonempty active set I the norm is at most product_{i in I} r_i; summands remain orthogonal on output because each C_i preserves the centered space. The entire centered norm is at most max_i r_i, and equality follows by choosing functions of a single tile and approximating its norm. This avoids multiplying pointwise lower bounds across the full block. The factorization is exact for disconnected Wilson transfer components: T tensorizes, its simple ground state and stationary measure tensorize, and componentwise gauge projection respects this decomposition. It is **not** asserted for connected Wilson lattices after integrating the temporal gauge links and ground state.

For interacting blocks, a quantitative stability target replaces exact products. Use a reference joint product law J0 on (X_B,Z), with marginals mu0,nu0. At fixed u assume actual joint J is absolutely continuous with respect to mu0 x nu0, marginal densities A=dpi_u/dmu0 and B=dnu_u/dnu0 are positive a.e., and j=dJ/d(mu0 x nu0). Under the unitary isometries h->sqrt(A)h, k->sqrt(B)k onto the reference L² spaces, the actual channel has rectangular integral kernel

    M(z,x)=j(x,z)/sqrt(A(x) B(z)),

and its centered kernel is M(z,x)-sqrt(B(z))*sqrt(A(x)). The normalized reference centered kernel is j0(x,z)-1, with j0=dJ0/d(mu0 x nu0). Let R be their difference; if ||R||<=eta and reference centered norm <=r, then actual centered norm <=r+eta. In particular kappa=1-(r+eta)^2 works if r+eta<1.

Weighted rectangular Schur sufficient condition: positive weights h(x),k(z), and constants eta_X,eta_Z, such that

    int |R(z,x)| h(x) mu0(dx) <= eta_Z k(z) a.e. z
    int |R(z,x)| k(z) nu0(dz) <= eta_X h(x) a.e. x.

Applying Cauchy–Schwarz inside the first integral and then the second inequality gives ||R||<=sqrt(eta_X eta_Z). The same estimate applies separately to good and exceptional regions; one may add the resulting error bounds. This is an operator estimate with the changed marginal ground-state factors included, rather than simply comparing unnormalized Boltzmann kernels. A multiscale construction could use a sequence of reference channels and a summable chain of such errors (triangle inequality on a fixed reference L² space after the appropriate unitaries). Uniform eta must actually be proved; the formula does not prove asymptotic independence.

## 4. Two-color sufficient check for G

Let E_i=E[.|outside B_i] restricted to the centered gauge-invariant Hilbert space (orthogonal projections). For two colors with equal weights, if ||E_1 E_2||<=s<1 uniformly, then G holds with gamma=(1-s)/2. Indeed on ran(E_1) x ran(E_2), the operator V(u,v)=u+v satisfies

    ||u+v||² <= ||u||²+||v||²+2s||u||||v||
              <= (1+s)(||u||²+||v||²),

because |<u,v>|=|<u,E_1 E_2 v>|. Thus ||E_1+E_2||=||VV*||<=1+s, and (D_1+D_2)/2 >= (1-s)||f||²/2. This includes every physical mode and excludes a common nonconstant outside-measurable mode. More colors or overlapping physical tiles require an actual block variance bound, not just a bound on one-field fluctuations.

**Counterexample to single-site averaging:** in n independent fair binary variables, f equal to one centered coordinate has variance one but only one of the n single-site conditional variances is nonzero. Equal singleton weights give G no better than 1/n even with complete independent refresh. Large-volume grouping, or a different energy comparison, is essential.

## 5. Finite validation and unresolved milestones

The accompanying test_localized.py uses exact rational arithmetic to check (1)–(3) in finite reversible channels and tensorized disconnected one-loop Z2 Wilson kernels. For one spatial loop and no spatial plaquette, weights 1 and s² with s=e^-beta give the actual normalized two-state convolution K with nonconstant eigenvalue r=(1-s²)/(1+s²). Its tensor products have centered norm r independent of the number of loops, whereas min J=(1-r²)^n. Z2 and disconnected loops are calibration models, not the Clay compact simple group on a connected 4D lattice. These checks do not certify the analytical proof or validate a 4D continuum extrapolation.

- YM-52B.1 **Analytic draft complete:** exact conditional-channel energy bridge and fixed-physical-time rounding.
- YM-52B.2 **Analytic sufficient criterion:** grouped block variance factorization / two-projection bound.
- YM-52B.3 **Open:** derive gamma>0 for actual interacting gauge-invariant ground-state law; control boundary links, global flux sectors, and unbounded volume.
- YM-53B.1 **Analytic draft complete:** posterior-pair kernel, symmetric exceptional pair relative energy bound, tensorized channel.
- YM-53B.2 **Analytic sufficient criterion:** centered channel perturbation with changed marginal factors, weighted Schur residual.
- YM-53B.3 **Open:** derive per-physical-tile correlation bounds and uniform residual at b=ceil(tau/a); show summability of multiscale coupling/errors for actual connected Wilson action. Ground-state law is not the bare spatial Gibbs law.
- YM-54/55 **Open:** selected-phase Wightman spectral identification, thermal tails, nontrivial excitation and full hierarchy/reconstruction remain as in the preceding README.

A meaningful next experiment is small connected gauge-invariant flux sectors with certified ground-state enclosures, comparing posterior conditional channel norms for different groupings, then refining physical-scale slabs. Never extrapolate a numerical trend to uniform constants.

Literature context (not a novelty claim): block variance factorization / block-dynamics Poincaré connection is standard; see Chen, Liu and Vigoda, *Optimal Mixing of Glauber Dynamics: Entropy Factorization via High-Dimensional Expansion*, SIAM J. Comput., https://doi.org/10.1137/21M1443340 (Fact A.3). Their finite-spin hypotheses are not established for Wilson pi. For original finite transfer context see Lüscher, Commun. Math. Phys. 54 (1977) 283–292 and Osterwalder–Seiler, Ann. Phys. 110 (1978) 440–471 (previous README).
