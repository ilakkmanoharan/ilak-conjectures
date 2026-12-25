# Arithmetic mismatch counts, sliding-strip entropy, and growth ceilings for positive Collatz orbits

**Ilakkuvaselvi Manoharan** · ORCID 0009-0008-8073-5416 · 24 December 2026 (Central time).
AI-assisted research draft (ChatGPT, GPT-6.2). Not peer reviewed. This is Phase VI of FDA-C2-R; it is not a proof of the Collatz conjecture.

## Abstract

Three restricted results advance FDA-C2-R1–R3. For any nonrepeating positive shortcut Collatz orbit, comparison with a critical-density mechanical parity reference forces at least order square-root(N) mismatches, independent of any presumed growth regime. Repeated periodic reference blocks also satisfy exact affine divisibility constraints. Uniform equidistribution of a slowly varying irrational rotation, together with an arrangement count for the allowable cumulative parity counts, yields an explicit strip-based upper entropy bound, including exclusion of every finite logarithmic drift whose cumulative error never eventually exceeds one-half. Exact weighted finite-state transfer certificates enforce all sliding-window constraints up to a specified length and tighten the wider-strip bounds. Finally, counting maximal all-odd runs forces at least logarithmically many even steps, excluding near-maximal exponential growth and strengthening the linear factor-complexity obstruction. Unrestricted escape, including other superpolynomial growth, is unresolved.

## 1. Setting and inherited lemmas

Let x_0=n>=1, x_{i+1}=T(x_i), T(x)=x/2 for even x and (3x+1)/2 for odd x. Let w_i=x_i mod 2, o_N=sum_{i<N} w_i, e_N=N-o_N, M_N=max_{i<=N} x_i. Define alpha=log(2)/log(3), a=log_2(3), s=log_2(3/2)=a-1>0, theta=H_2(alpha). Unsubscripted log is natural.

A positive integer orbit is either eventually periodic and bounded or nonrepeating and tending to infinity. In the latter case, Phase IV proved the parity-residue coding property: equal length-L factors at times i,j imply x_i=x_j modulo 2^L. It also derived the finite correction estimate
  x_i=n*(3^{o_i}/2^i)*E_i, 1<=E_i<=K_n<infinity
by sublinear orbit counting and reciprocal summability. See the [Phase IV paper](https://github.com/ilakkmanoharan/ilak-conjectures/pull/8). The Phase V paper proved the cofinal critical bound is equivalent to boundedness of the orbit, and quantified Hamming and aligned-block entropy restrictions; [Phase V](https://github.com/ilakkmanoharan/ilak-conjectures/pull/9). We do not assume universal convergence.

A useful counting fact (FC): set L=floor(log_2 M_N)+1. Then factors of length L starting at 0,...,N are distinct in a nonrepeating orbit, since the starting states lie below 2^L. Thus N+1<=p_w(L), where p_w is factor complexity. If only the original prefix of N bits is used, starts 0,...,N-L give N-L+1 distinct factors when L<=N.

## 2. FDA-C2-R1: Arithmetic mismatch lower bounds

### Theorem M (no growth assumption)

Fix a mechanical word v_i=floor(alpha(i+1)+u)-floor(alpha*i+u), u any real constant. For a nonrepeating positive orbit define m_N=#{i<N:w_i != v_i}. Then, for every N sufficiently large,
  N <= (m_N+2)(a*m_N+C_n)
for a fixed finite C_n (which may depend on n). In particular,
  m_N >= sqrt(N/a)-O_n(1).
This is a lower bound of order N^{-1/2} on mismatch density, not a positive constant density universally. For polynomially bounded cofinal maxima the Phase V Hamming theorem gives the stronger positive liminf density.

Proof: reference cumulative odd counts differ from alpha*j by less than 1. For every j<=N the difference of actual and reference counts is at most m_N in absolute value. The bounded correction thus gives M_N<=n K_n 3^{m_N+1}, so L<=a*m_N+C_n, e.g. C_n=log_2(n K_n)+a+1. If L>N, N<(m_N+2)L already. Otherwise the distinct prefix factors in FC number N-L+1. At most m_N*L windows contain a mismatch; the others are factors of v and number at most L+1, because the reference floor vector as a function of starting phase has at most L+1 distinct cells (the thresholds are distinct modulo 1 by irrationality). Hence N-L+1<=m_N L+L+1, so N<=(m_N+2)L. Combining yields the displayed inequality. For the square-root bound, choose a constant D large enough that (m+2)(a*m+C_n)<=a(m+D)^2 for all m>=0, and rearrange. QED.

### General low-complexity reference

If the reference satisfies p_v(L)<=C L^d (d>0), and its cumulative count differs from alpha*j on the upper side by O(log(j+2)), the same proof gives
  N-L+1 <= m_N L+C L^d,   L<=a*m_N+O_n,v(log(N+2)).
It follows that m_N=Omega(N^{1/max(2,d)}) as N->infinity: otherwise choose a subsequence with m_N=o(N^{1/max(2,d)}), so L has this little-o bound too, L<N, and both terms on the right are o(N). A contradiction proves the claimed uniform asymptotic lower bound. For the Phase IV smooth log-floor reference (where p_v(L)=O(L^3)), this yields m_N=Omega(N^{1/3}) regardless of whether the actual orbit is polynomial, stretched-exponential, or exponential. The reference can be defined by a finite prefix repair if its early count increments are not binary.

A complementary frequency bound follows directly from the multiplicative identity. If the reference mean rho_N=(sum_{i<N}v_i)/N, then
  m_N/N >= |alpha+log(x_N/n)/(N log 3)-log(E_N)/(N log 3)-rho_N|.
In particular for a reference of limiting density rho<alpha, liminf(m_N/N)>=alpha-rho on a nonrepeating orbit. Against critical-density references a strictly positive liminf exponential growth rate lambda forces liminf mismatch density >=lambda/log 3. These do not imply an upper mismatch restriction on actual integer orbits.

### Exact periodic block rigidity

For any fixed period word U of m>=1 bits with b odd bits, there are integers A=3^b, D=2^m, C>=0 such that matching the word gives x'=(A*x+C)/D. They are computed by affine composition: start (A,C,D)=(1,0,1); append even -> (A,C,2D); append odd -> (3A,3C+D,2D). In shifted coordinate z=(A-D)*x+C (signed), D*z'=A*z. Thus k consecutive exact copies give D^k*z_k=A^k*z_0, implying D^k divides z_0 since A is odd. If a match occurs with z_0=0, x'=x, impossible on a nonrepeating orbit. Consequently k*m<=log_2|z_0| for any nonempty match run. With C_U=|A-D|+C, |z_0|<=C_U(x+1).

For an aligned periodic reference U repeated, matched blocks at block-start time m*j have run length k<=s*j+c_{n,U}, because x_{t}+1<=(n+1)(3/2)^t (odd steps multiply x+1 by 3/2, even steps do not increase it). If b_N counts bad aligned blocks in a prefix of N whole blocks, the starts after each matched run and one mismatch advance from j to <=a*j+c_{n,U}+1. Iterating this affine bound, including the last possibly truncated match run, gives N<=C'_{n,U} a^{b_N+1}; hence b_N>=log_a N-O_{n,U}(1). Each bad block contributes at least one mismatch bit. This is an exact arithmetic obstruction to eventually matching any periodic reference; it does not give positive limiting density or exclude all escape.

## 3. FDA-C2-R2: Sliding-strip entropy, all finite window constraints

Assume an eventual smooth bounded-error cumulative-count profile
  |o_t-F(t)|<=B,   F(t)=alpha*t+c*log(t+b)+d,
with b>0, B>=0, c,d real. All nonrepeating orbits with such a profile have M_N=O_n((N+1)^gamma), gamma=max(0,c log 3), by the bounded correction. If gamma=0, nonrepetition is impossible already.

### Theorem U (uniform strip entropy)

Let W=2B, m=floor W, r=W-m. If B<1/2 no such eventual integer-valued count profile exists. Otherwise m>=1 and
  limsup_{L->infinity} (log_2 p_w(L))/L <= h_strip(B)
  h_strip(B)=(1-r)log_2 m+r log_2(m+1).
The right side can also be capped at 1. In particular if B=1/2 the complexity is subexponential. Hence no nonrepeating positive integer orbit has this profile for B<=1/2, for ANY finite real c. If B>1/2, necessarily c log(3)*h_strip(B)>=1. The latter may be weak for wide strips; combine with other entropy bounds.

Proof:
1. Irrationality of alpha follows from 2^p !=3^q for positive integers p,q. For t>=L, j in 0,...,L, and u in [0,1), consider
   f_j(t,u)=u+alpha*j+c*log((t+b+j)/(t+b)).
   For any nonzero integer h, the exponential sum over j of exp(2*pi*i*h*f_j) has O_{h,c}(1) magnitude uniformly in t>=L and u. Indeed the partial geometric sums of exp(2*pi*i*h*alpha*j) are bounded by 2/|1-exp(2*pi*i*h*alpha)|; the multiplier exp(2*pi*i*h*c*log((t+b+j)/(t+b))) has total variation at most 2*pi*|h*c| log 2. Discrete summation by parts proves the claim. Consequently the fractional parts are uniformly equidistributed in this family as L->infinity. To see uniformity for interval indicators, sandwich each indicator by continuous periodic majorants/minorants with arbitrarily small integral difference, approximate them uniformly by trigonometric polynomials, and apply the bound to each of their finitely many nonzero frequencies. The same argument shows uniform o(L) visits to any fixed endpoints (cover by intervals of arbitrarily small length). Equidistribution of F(t) itself follows similarly with t starting at a fixed time and summation by parts O_h,c(log L), divided by L. If 2B<1, a positive-measure interval of fractional parts allows no integer within distance B, contradicting an eventual integer-count profile.

2. For a factor starting at late t>=L, choose u={F(t)}. The integers p_j=o_{t+j}-floor F(t) belong to the closed interval [f_j(t,u)-B,f_j(t,u)+B]. Away from the two possible boundary phases the number of choices is m or m+1, with respective uniform asymptotic fractions 1-r and r. At exact boundary phases the count can be larger when W is integral, but there are o(L) such j uniformly by Step 1. Thus the product of candidate counts for j=0,...,L is at most 2^{(h_strip(B)+o(1))L}, uniformly for t>=L,u. This overcounts, since adjacent p_j must differ by 0 or 1; it is a sound upper bound. Every choice determines the binary factor by successive differences whenever those differences are binary.

3. There are only O_{B,c}(L^3) distinct patterns of the allowable integer sets as (t,u) ranges over continuous t>=L and u in [0,1). Each j contributes O_{B,c}(1) relevant threshold curves u=k +/- B - alpha*j-c*log((t+b+j)/(t+b)), because |c|log((t+b+j)/(t+b))<=|c|log 2. Each curve for c!=0 is monotone (constant for j=0); differences between curves for distinct j are strictly monotone when c!=0; for identical j they are constant. Thus apart from coincident curves, which may be grouped, at most one crossing per pair and at most one crossing of each horizontal strip edge per nonconstant curve. There are O(L^2) event times and O(L) vertical cells and threshold levels per event time or intervening open interval. Within each cell the integer sets are constant, also accounting for closed endpoint equalities. The c=0 arrangement is constant in t. This proves the polynomial count of possible patterns.

4. Multiply the uniform product bound by the arrangement count and add O(L+t_0) early factor starts before max(L,t_0). Taking logarithms proves the upper entropy. In FC, L<=gamma log_2(N+1)+O(1) for the assumed profile. For every eta>0, N+1<=2^{(h_strip+eta)L} for all sufficiently large L. Thus 1<=gamma*(h_strip+eta); let eta down to zero. If h_strip=0 this is impossible for finite gamma. Otherwise c>0 and the required inequality follows. QED.

For B between 1/2 and 1, h_strip=2B-1. Example B=0.55 gives c>=1/(0.1 log 3)~9.10239, rather than the much smaller aligned-block threshold. B=0.75 gives c>=2/log 3~1.82048. B=1/2 excludes all finite c, not merely c below a threshold. We do not claim actual integer orbits have bounded cumulative error.

### Theorem T (finite sliding-window transfer certificates)

For any fixed positive integer R and half-integral B, every sufficiently late length-ell window, 1<=ell<=R, has j ones satisfying
  alpha*ell-2B <= j <= alpha*ell+2B.
Indeed bounded endpoint errors contribute at most 2B; the logarithmic drift on each fixed ell tends to zero. Since 2B is integral and alpha*ell irrational, the distance from each endpoint to the nearest integer is positive. Taking time large enough for the finitely many ell eliminates the additional vanishing drift. For arbitrary B the same proof works with any fixed larger half-integral strip width, or a positive slack.

For width S=2B an integer, this rule is decidable by exact integer comparisons
  3^{j+S}>=2^ell and (j<S or 3^{j-S}<=2^ell).
Make a graph of length R-1 suffixes that satisfy all internal window tests. Append a bit precisely when every suffix of length 1,...,R of the augmented word satisfies the rule, and retain the last R-1 bits. This enforces every sliding window of those lengths, including overlapping windows; longer lengths not tested by this finite graph remain a relaxation.

Choose rational Bernoulli parameter p=P/Q (0<P<Q). For every legal graph state, count exact m-step weighted paths with weight P on each 1 and Q-P on each 0. Start score 1 at every state; update by the weighted sum of successor scores (0 for missing edges). Let V be the largest score after m updates. Then at any valid starting suffix the probability of surviving m future bits is at most V/Q^m. Partition into blocks of m future bits after an initial R-1 prefix. If V<Q^m, total Bernoulli(p) probability of length-L graph-valid words is at most (V/Q^m)^{floor((L-R+1)/m)}. Every factor beginning at sufficiently late t>=L has total count alpha L+O_{B,c}(1), hence individual word mass at least constant times 2^{-H_cross(alpha,p)L}, where
  H_cross(alpha,p)=-alpha log_2 p-(1-alpha)log_2(1-p).
Combining, adding O(L+t_0) early starts, and using FC as in Theorem U gives
  h_transfer=H_cross(alpha,p)+(log_2 V-m log_2 Q)/m,
  c log 3 * h_transfer >= 1
if h_transfer>0 (if h_transfer<=0, polynomial maxima are impossible). The entropy statement with earlier starts uses max(0,h_transfer). This certifies a bound based on an explicit finite integer path count; the conversion to entropy uses mathematical logarithms, not the floating-point printout.

The exact audit uses p=630929/1000000. Six (B,R,m) choices give V<Q^m by integer arithmetic. For B=1, R=14, m=64, 1,956 states give h_transfer approximately 0.766847 and required c approximately 1.186989, versus the prior aligned-block ~0.960801. For B=2, R=16, m=64, 25,175 states yield h_transfer approximately 0.933278 and c approximately 0.975314. Use the smaller valid entropy bound from U, T, and Phase V S. Numerical values are illustrative; exact certificates contain V, Q^m and finite graph construction. Increasing R or m and using certified Perron vectors may improve bounds; no optimality is asserted.

## 4. FDA-C2-R3: a near-maximal superpolynomial growth exclusion

### Theorem G (forced even steps)

For every positive starting integer n (including periodic orbits), the count of even steps satisfies
  e_N >= log_a(N+1)-O_n(1),  a=log_2 3>1.
Proof: in an all-odd run of length r from x, (x_r+1)=(3/2)^r(x+1). Since the left side is integral and 3 is coprime to 2, 2^r divides x+1, so r<=log_2(x+1). Write H=log_2(x+1). At the end of the run H'=H+s*r<=a H. The next even step does not increase H. In a prefix with e=e_N even steps the e+1 odd runs (possibly empty) have lengths bounded by H_0, a H_0,...,a^e H_0. Hence N=e+o_N<=e+H_0(a^{e+1}-1)/(a-1)<=C_n a^e, where e<=a^e/(a-1) follows from a^e>=1+e(a-1). Taking logs proves the bound (adjust constants for N=0). QED.

On a nonrepeating orbit bounded correction upgrades this to
  x_N <= C_n (3/2)^N/(N+1)^kappa,
  M_N <= C'_n (3/2)^N/(N+1)^kappa,
  kappa=log(3)/log(log_2 3).
Indeed x_N<=n K_n (3/2)^N/3^{e_N}; the function (3/2)^N/(N+1)^kappa is eventually increasing and tends to infinity, so enlarge C'_n for a finite initial segment. Bounded orbits satisfy the same type of envelope by a seed-dependent constant. This excludes all hypothetical orbits with near-maximal exponential growth at unbounded horizons M_N>=(3/2)^N/(N+1)^p times a fixed positive constant for p<kappa. It does NOT exclude a general exponential rate smaller than log(3/2), stretched exponential, or arbitrary superpolynomial escape.

### Corollary C (enhanced factor-complexity floor)

For every nonrepeating positive orbit,
  p_w(L) >= L/s + (kappa/s) log_2 L - O_n(1),
where s=log_2(3/2). Choose N=floor((L+kappa log_2 L)/s - D_n) for a sufficiently large seed-dependent D_n. Since log_2(N+1)=log_2 L-log_2 s+o(1), the upper envelope gives log_2 M_N < L for all sufficiently large L (choose D_n to absorb constants). Then all N+1 length-L factors from starts 0,...,N are distinct by residue coding. This proves the floor. In particular any candidate with p_w(L)<=L+O(1) along arbitrarily large L is excluded independently of growth regime, as is any candidate with p_w(L)<=L/s+O(1). This covers low linear-complexity reference families even if their prospective growth is superpolynomial; it is not an upper bound on arbitrary orbit factor complexity.

## 5. Reproducibility, scope and next obligations

Run `python3 sliding_audit.py > evidence.json`. Exact checks:
- direct independent brute-force sliding-word counts by number of ones versus transfer recurrence;
- shifted affine identities and divisibility on finite shortcut-orbit prefixes;
- direct residue-factor distinctness and clean-window mismatch counts on nonrepeating finite prefixes;
- six exact rational weighted-path contraction certificates.
The evidence records counts and optional illustrative floating-point logarithms. Finite prefixes do not prove that an infinite integer orbit diverges. The support Lean file contains elementary shifted-coordinate / weighted-row identities. Full analytical and combinatorial entropy theorems are paper proofs, not kernel-verified. Review status and actual CI results should be taken from the Atlas PR.

Next: identify an arithmetic mechanism forcing every fixed positive integer either to cycle or into a mismatch/entropy class forbidden by M, U, T, G, C. In particular, no bound on all irregular cumulative-error profiles or all intermediate superpolynomial rates has been established. Extending the methods to other unit maps requires a branch-specific affine coordinate and coding argument; nonunit maps remain separate. Nontrivial cycles also remain open. We have not assumed positive integers have generic/random parity words.

## References and related work

- I. Manoharan, [Phase IV](https://github.com/ilakkmanoharan/ilak-conjectures/pull/8) and [Phase V](https://github.com/ilakkmanoharan/ilak-conjectures/pull/9), research drafts, 2026.
- M. V. P. Garcia and F. A. Tal, A note on the generalized 3n+1 problem, Acta Arith. 90 (1999), [DOI](https://doi.org/10.4064/aa-90-3-245-250), earlier orbit sparsity.
- J. C. Lagarias, [annotated 3x+1 bibliography](https://arxiv.org/abs/math/0309224), standard parity coding and related literature.
- Classical Weyl equidistribution via geometric sums, e.g. [P. Hajłasz, Fourier Analysis lecture notes](https://sites.pitt.edu/~hajlasz/Teaching/Math2302Spring2016/FourierAnalysisSpring2008.pdf), section 4. The uniform slowly varying rotation bound is provided explicitly above.

The arguments are supplied for review; no originality claim is made about classical ingredients, and independent literature priority remains to be established.
