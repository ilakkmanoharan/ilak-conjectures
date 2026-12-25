# Signed mismatch budgets, certified transfer spectra, smooth escape profiles and odd-run cycle screening
**Ilakkuvaselvi Manoharan**, ORCID 0009-0008-8073-5416 · 24 December 2026 (Central time). AI-assisted research draft (ChatGPT GPT-6.2); not peer reviewed. Phase VII, appended to the existing Phase VI review PRs. No claim of resolving Collatz or of priority over existing research.

## Setting
Use the positive shortcut map T(x)=x/2 if even, (3x+1)/2 if odd, x_i=T^i(n); w_i=x_i mod 2; alpha=log(2)/log(3), a=log_2(3). Use natural logarithms except log_2. In a nonrepeating orbit, Phase IV derives x_i=n 3^{o_i} 2^{-i} E_i with 1<=E_i<=K (a finite constant from the reciprocal-summability estimate). Also, equal length-L parity words imply equal starting residues modulo 2^L. These are the inherited Phase IV hypotheses/theorems under review, **not assumptions of Collatz convergence**. The results below using that correction estimate are paper-level deductions from it.

## R1A — signed mismatch and local span
Fix any critical mechanical reference v_j=floor(alpha(j+1)+u)-floor(alpha*j+u). For a window [t,t+N), let m count mismatches, p count 0-to-1 mismatches and
D=max_{0<=j<=N} sum_{0<=i<j}(w_(t+i)-v_i).
Let R=max_{0<=j<=N} x_(t+j)-min_{0<=j<=N} x_(t+j), L=floor(log_2 R)+1 for R>=1, and L=1 otherwise. In a nonrepeating orbit,
  N <= (m+2)L,
  L <= log_2(x_t K)+a(D+1)+1,
  D <= p <= m.
Indeed, two starts in the span cannot differ by a positive multiple of 2^L. The N-L+1 prefix factors (if L<=N) are therefore distinct; at most mL contain mismatches and clean factors number at most L+1 because mechanical words have at most L+1 distinct length-L factors. Rearrangement proves the first inequality, also true when L>N. The actual cumulative odd count deviates above alpha*j by at most D+1, so x_(t+j)<=x_t K 3^(D+1), and the span bound follows. The correction ratio on any subinterval is <=K because E_i is nondecreasing. This yields
  m >= N/(log_2(x_t K)+a(D+1)+1)-2.
This is stronger than the preceding unconditional square-root bound when the signed maximum is small compared with the unsigned mismatch count. In particular for fixed t=0 and D=O(N^beta), 0<beta<1, m=Omega(N^(1-beta)); if D=o(sqrt N), m/sqrt N tends to infinity. A mismatch-free interval has N<=2(log_2(x_t K)+a+1). The same exact bound using the actual span may be appreciably smaller than a maximum-based bound. If m/N->0 then D can still grow; no proof of uniform positive mismatch density or arithmetic upper control is claimed.

## R2A — certified finite transfer spectra
Use exactly the Phase VI window tests of all lengths 1<=ell<=R (S=2B integer): 3^(j+S)>=2^ell and (j<S or 3^(j-S)<=2^ell), j the number of ones. States are legal (R-1)-suffixes, edges append a bit if all newly ending windows pass. Assign weight Q-P to a zero edge and P to a one edge, with p=P/Q in (0,1). Let A be the resulting nonnegative integer matrix. This graph is a relaxation of all infinite window constraints, not the full actual integer itinerary problem.

For finite positive vector u and nonzero nonnegative vector v, exact row inequalities
  A u <= r_+ u,    A v >= r_- v
imply r_- <= rho(A) <= r_+. For the upper bound apply induction A^k u<=r_+^k u and compare the all-ones vector with u by a positive scalar; row sums then bound the induced infinity norm. For the lower bound A^k v>=r_-^k v implies ||A^k||>=r_-^k since v is nonzero. The usual finite-matrix spectral-radius formula (or Jordan form and the same inequalities) gives both conclusions; the kernel-checked interfaces concern the integer induction, not the analytic spectral-radius formula. Normalizing by Q supplies exact rational spectral intervals. A rational super-vector can be searched via monotone integer iteration; no trust in the search is needed since every final row inequality is checked directly. A nonnegative lower witness can contain zeros; its nonzero requirement is essential.

For late factors of a hypothetical bounded-error logarithmic profile, the count of ones is alpha L+O(1) for start t>=L. Each has Bernoulli(p) probability >=const*2^{-H_cross(alpha,p)L}. The total probability of graph-valid words decays at most with exponential upper factor r_+/Q from the positive super-vector. Thus
  h <= H_cross(alpha,p)+log_2(r_+/Q),
  c log(3) h >= 1
when the right-hand entropy upper bound is positive and the orbit is nonrepeating, using factor-residue injection as in Phase VI. If it is nonpositive, polynomial-growth nonrepetition is impossible. Here H_cross=-alpha log_2 p-(1-alpha)log_2(1-p). Finite exceptions and early starts add only O(L); take max(0,h) for entropy.

The verified integer certificates cover five choices (12,691 rows total including separate tilted instances). For B=1, R=14, p=630929/1000000,
  873730/1000000 <= rho(A/Q) <= 874730/1000000.
This yields h <= approximately 0.7568652061, c >= approximately 1.2026437724 (Phase VI block-norm result 1.186989). Three tilt choices were checked; the best upper entropy among them is the central one. This is **not** a globally optimized tilt or an infinite-window optimum. Deduced logarithmic decimal figures are illustrative; the inequalities on rational spectral endpoints are exact. For B=2 the R=14 certificate is weaker than Phase VI's R=16 estimate, so retain the better prior bound. For B=1/2 the analytic zero-entropy result from Phase VI remains stronger than the finite graph estimate. The lower spectrum bound alone is not a lower bound on the entropy of the actual orbit.

## R3A — conditional exclusions for intermediate and stretched-exponential growth
### Linear complexity versus orbital growth
If a nonrepeating orbit has factor complexity p_w(L)<=C L+O(1) and limsup log(M_N)/N=lambda, then lambda>=log(2)/C: choose L=floor(log_2 M_N)+1 and N+1 distinct factors starting at 0,...,N. In particular any subexponentially growing orbit with linear complexity is excluded, and any intermediate exponential rate below log(2)/C is excluded in this class. More generally p_w(L)<=C L^d implies log M_N=Omega(N^(1/d)). These are quantitative class exclusions, not universal growth bounds.

### Smooth stretched-exponential floor profiles
**Theorem:** No nonrepeating positive shortcut orbit has eventual cumulative parity
  o_t=floor(alpha*t+c*(t+b)^beta+d)
for any c>0, b>0, d real, 0<beta<1/2.
The same assertion with a fixed integer offset is included in d. This concerns an exact floor profile, not arbitrary bounded error.

Proof: the bounded correction gives M_N<=C_n exp(c log(3)*(N+b)^beta) and L=floor(log_2 M_N)+1=O(N^beta). We show p_w(L)=O(L^2). Put T_L=ceil(L^(1/(1-beta))) plus a fixed constant for the eventual start. For starts t>=T_L, the factor is determined by successive differences of floors of
  u+alpha*j+c*((t+b+j)^beta-(t+b)^beta), 0<=j<=L,
where u ranges over [0,1). By concavity the nonlinear increment is bounded by c beta L (t+b)^(beta-1)<=c beta, uniformly. For each j, only O_c(1) integer thresholds occur as u varies, giving O(L) curves in the (t,u) strip. For distinct j the difference of any two threshold functions is strictly monotone since (t+b+j)^(beta-1)-(t+b+j')^(beta-1) has fixed nonzero sign; for equal j curves are parallel or coincide. Every pair therefore intersects at most once. Each curve is monotone and meets each horizontal boundary at most once (constant curves can be treated separately). The arrangement has O(L^2) vertices, open curve segments and two-dimensional regions: split curves at intersections and boundary hits, count O(L^2) segments, add curves one by one, each segment increasing the number of regions by at most one. The same count covers ties on curves and vertices because floor values are fixed in each stratum. Thus O(L^2) possible floor difference patterns for t>=T_L. Early starts contribute O(T_L)=O(L^(1/(1-beta)))=O(L^2). Exact parity coding now gives N+1<=p_w(L)=O(N^(2beta)), impossible since 2beta<1. QED.

This rules out a specific family of stretched-exponential growth profiles and shows why recurrent low-complexity behavior is an arithmetic obstruction. More irregular stretched-exponential or intermediate exponential trajectories are not excluded. We have no valid universal argument forcing their parity sequences to satisfy either complexity or smoothness hypotheses.

## R4 — formalization
SpectralInterfaces.lean supplies a Nat-only generic binary weighted graph operator, monotonicity, homogeneity, rational super- and sub-vector path induction, mismatch count budget, congruence span and odd-run correction. The actual finite vectors and log intervals are replayed in Python; the analytic logarithm, arrangement complexity, full factor-count injection, spectral-radius limit and entropy proofs have not been formalized. Nothing in the Lean file asserts Collatz convergence. Atlas CI verifies the standalone declarations embedded in the project root; read the PR CI result instead of assuming a build has passed.

## C3 — odd-run cycle screen
In any nontrivial cycle pick its local minima y_i (the starts of maximal odd runs), with r_i>=1 odds and s_i>=1 evens before the next minimum. Set k=sum(r_i+s_i), o=sum r_i, m=number of runs. The exact shifted identity after r_i odd steps gives
  x_after+1=(3/2)^r_i (y_i+1).
Relative to pure multiplication (3/2)^r_i, its correction is 1+(1-(2/3)^r_i)/y_i < 1+1/y_i. Even steps have no correction. Closing the cycle yields
  0 < delta=k log 2-o log 3
    < sum_i 1/y_i < m/B
if all minima exceed B. This uses log(1+x)<=x; m<=min(o,k-o). For one odd run and one even run, write y=2^o z-1 (z positive integer), giving
  (2^k-3^o) z=2^(k-o)-1.
Hence the positive gap must divide and not exceed the right hand side. This is the classical local-minimum chain equation in a special case, not an original cycle theorem.

The independent C++ rank replay checks each seed 2 through 4,000,000 for an iterate smaller than itself (13,951,255 steps, max first descent 224; explicit 128-bit overflow check; n=1 anchors the induction). Thus no nontrivial cycle has minimum <=4,000,000. The Python screen uses outward exact log intervals at scale 10^24 based on
  log x=2 sum_{j>=0} t^(2j+1)/(2j+1), t=(x-1)/(x+1),
with the positive tail <=2*t^(2K+1)/((2K+1)(1-t^2)). For each k<=1,000,000, o_upper=floor(k*upper_log2/lower_log3). Smaller o are excluded by an exact integer check that B*(k*lower_log2-(o_upper-1)*upper_log3)>k_cap/2, with logs normalized by the scale. The remaining candidate o_upper must satisfy m>B*(k*lower_log2-o_upper*upper_log3), and m<=min(o_upper,k-o_upper). The screen yields 41,994 unresolved period values without a run cap (958,006 eliminated by this necessary-condition screen); the previous Phase III separate period check through 10,000 remains valid. For m<=10 only three periods remain (301,994; 603,988; 905,982); for m<=100 only 23; for m<=1000 only 224. For m=1, all three candidates fail the exact divisibility/size test, giving no nontrivial single-run cycle of period <=1,000,000. These are finite, reproducible research checks, **weaker than known published global m-cycle and period lower bounds**. In particular Hercher (2023) excluded m<=91 via stronger methods. No claim is made that these finite numbers are state of the art or that any unresolved period admits a cycle.

## Reproduction and scope
Run `python3 certify.py verify evidence.json.gz.b64` to reconstruct the graph and verify each stored integer row inequality, exact log/cycle screen and 197,086 odd-run identities, 165,442 distinct parity-factor checks and 8,206 finite mismatch budgets. `python3 certify.py > regenerated.json` searches the vectors afresh. The compressed base64 file is the full JSON, not executable code. Run `c++ -std=c++17 -O2 rank_prefix.cpp -o /tmp/fda-rank && /tmp/fda-rank` to replay the rank premise; output in rank-prefix.json. These finite checks are not examples of divergent infinite orbits.

The next tasks remain: arithmetic upper control on irregular parity and signed discrepancy; optimized infinite-window entropy and full Lean formalization; unrestricted subexponential and intermediate exponential escape; nontrivial cycles. Independent mathematical review is needed. The Collatz conjecture remains open.

## References and credit
- I. Manoharan, [Phase IV](https://github.com/ilakkmanoharan/ilak-conjectures/pull/8), [Phase V](https://github.com/ilakkmanoharan/ilak-conjectures/pull/9), [Phase VI](https://github.com/ilakkmanoharan/ilak-conjectures/pull/10), research drafts.
- J. Simons and B. de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1 problem*, Acta Arith. (2005), [paper](https://math.deweger.net/papers/%5B35%5DSidW-3n%2B1-ActaArith%5B2005%5D.pdf).
- C. Hercher, *There are no Collatz m-Cycles with m<=91*, Journal of Integer Sequences 26 (2023), [paper](https://www.emis.de/ft/36022).
- Classical finite nonnegative matrix spectral-radius and super/sub-eigenvector inequalities; no novelty asserted for classical tools.
