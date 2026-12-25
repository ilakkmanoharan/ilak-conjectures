# Dyadic orbit compression and exclusion of smooth logarithmic Collatz parity profiles

**Ilakkuvaselvi Manoharan** · ORCID 0009-0008-8073-5416 · 24 December 2026 (Central time)

AI-assisted research draft (ChatGPT). Not peer-reviewed. FDA-C2-R is not solved in full. The Collatz conjecture and catalogue-wide universal entry remain open.

## Abstract

We derive a finite dyadic counting recurrence for every nonrepeating positive shortcut Collatz orbit, using exact parity coding and the upper affine image bound. It yields the entropy exponent theta=H_2(log_3 2) and a square-root logarithmic saving, hence uniformly summable reciprocals and a necessary logarithmic parity surplus with a further log-log term at record times. The entropy-scale orbit bound is consistent with established Garcia–Tal/Leen compression and recent related work; we make no novelty or best-known-bound claim. We derive an explicit rational-base bound and correction tail estimate. We then use factor complexity to exclude all eventual smooth logarithmic floor profiles, including profiles whose formal slope amplification exceeds the record threshold: these nonperiodic words have polynomial factor complexity but would force at most polynomial orbit growth, contradicting exact parity-factor residue uniqueness. We transfer the elementary multiplicative-moment compression argument to all 47 unit clock/map rows with Phase II rational certificates. Five supporting finite arithmetic declarations passed Lean CI. The remaining arithmetic problem is to exclude irregular high-complexity positive-integer parity words and non-target cycles, not to assume they are absent.

## 1. Scope and prior evidence

Set T(x)=x/2 for even positive x, and T(x)=(3x+1)/2 for odd x. For a fixed positive integer n write x_j=T^j(n), let o_k count the odd inputs before shortcut time k, and put G_k=3^o_k/2^k and D_k=log G_k. A nonrepeating orbit is injective in time and tends to infinity. FDA-C2-R asks to exclude every such positive-integer orbit. The Phase III coprime-six correction gave a necessary record lower exponent 8/9 in D_k/log k. The author's earlier Collatz Research Record already invoked Garcia and Tal's 1999 orbit-sparsity bound and summability to obtain a superlinear record requirement in the odd-only clock. The present work is an explicit dyadic/common-clock derivation, a sharpened shortcut-clock threshold, a specific smooth-profile exclusion, and a transfer to the unit catalogue. The cited literature has related entropy compression; priority has not been adjudicated.

## 2. Exact parity and orbit-count recurrence

We use the standard finite parity-word theorem: the first k shortcut parities determine exactly one residue modulo 2^k, and all residues have different words. It follows by induction: for each lifted residue the two choices differing by 2^k shift the k-step state by the odd integer 3^o_k and therefore give opposite next parities. If O is a nonrepeating orbit, T^k is injective on O for every k, since two different times cannot meet.

Let F(X)=#(O intersect [1,X]). The affine formula is

    x_k = (3^o_k/2^k) x_0 + B_k,
    0 <= B_k <= (3/2)^o_k - 1 <= 3^o_k.

The additive bound follows by induction: on an even step the additive term halves; on an odd step it is multiplied by 3/2 then increased by 1/2. A run of o odd steps maximizes it when the even halvings are omitted. In particular,

    2^k (x_k+1) <= 3^o_k (x_0+2^k).

For 1<=x<=2^k, if 4*3^o_k<=2^k, then T^k(x)<=2^(k-1). The low-odd-count states in O∩[1,2^k] map injectively into O∩[1,2^(k-1)] under the common clock k. Every remaining starting value lies in a parity class with 4*3^j>2^k. The interval [1,2^k] contains every residue exactly once, so the number of such values is the integer binomial tail

    H_k = sum_{0<=j<=k, 4*3^j>2^k} binom(k,j).

This establishes the exact recurrence, for k>=1,

    F(2^k) <= F(2^(k-1)) + H_k,
    F(2^k) <= 1 + sum_{i=1}^k H_i.                  [DC]

No independence of parities along one orbit is assumed. The count is over starting residues; the common clock and injectivity make it a bound on any individual nonrepeating orbit.

For finite k one can improve H_k to the number of distinct actual images T^k(x)>2^(k-1) of x in [1,2^k], and simultaneously bound F(2^k) by the total image cardinality. The exact experimental checker computes both; it does not claim that a finite scan verifies the infinite-orbit hypothesis.

## 3. Entropy exponent, record growth, and exact rational tail bound

Put alpha=log 2/log 3 (irrational), theta=H_2(alpha)=-alpha log_2 alpha-(1-alpha) log_2(1-alpha), approximately 0.949955527188. For large k the first term of H_k is at j_0=floor(alpha(k-2))+1=alpha k+O(1). Since alpha>1/2, the successive binomial ratios beyond j_0 are uniformly below one for sufficiently large k. Stirling bounds the first term by O(2^(theta k)/sqrt(k)), because shifting j/k by O(1/k) changes its entropy exponent by O(1). Thus H_k=O(2^(theta k)/sqrt(k)). Summation of the geometric sequence with the slowly varying factor gives, by DC and dyadic rounding,

    F(X) <= C X^theta / sqrt(1+log X)   (X>=1).    [OS]

Here and below C may be absolute and enlarged for small X; logarithms without subscript are natural. For example, split the sum at floor(k/2) and bound its upper half by a geometric tail times sqrt(2/k). This is a standard entropy-scale sparsity bound, related to Garcia–Tal and to the more detailed uniform-interval compression literature. We only need the anchored intervals [1,X].

A rational, non-asymptotic alternative follows from 4*3^j>2^k implying (sqrt(3))^j>2^((k-2)/2). Hence

    H_k <= 2*((1+sqrt(3))/sqrt(2))^k <= 2*(31/16)^k.

The latter inequality follows by squaring: ((1+sqrt(3))/sqrt(2))^2 = 2+sqrt(3) < (31/16)^2. In particular DC implies F(2^k)<=6*(31/16)^k for all k>=0 (sum the geometric series). Splitting into disjoint shells [2^i,2^(i+1)) yields the uniform bounds

    sum_{x in O, x>=2^h} 1/x <= 372*(31/32)^h   (h>=0).

The constant comes from summing 6*(31/16)^(i+1)/2^i. This is deliberately loose but explicit. Given any time t whose entire future orbit stays above 2^h, the full remaining multiplicative correction is at most exp(124*(31/32)^h), since log(1+1/(3x))<=1/(3x). Globally E_k<=exp(124), with x_k=n G_k E_k. In particular the correction product converges along every hypothetical divergent orbit. This is an unconditional implication, not a proof of divergence or of its impossibility.

Let M_N=max_{0<=j<=N} x_j. There are N+1 distinct states <=M_N. OS implies

    N+1 <= C M_N^theta / sqrt(1+log M_N),
    M_N >= c (N+1)^(1/theta) (1+log(N+1))^(1/(2 theta)).

For the second inequality use M_N>=N+1 and rearrange. At each new-record time N (x_N=M_N), the multiplicative formula and correction bound yield

    D_N >= (1/theta) log(N+1)
           + (1/(2 theta)) log(1+log(N+1)) - O_n(1).   [RG]

The corresponding bound on o_N-alpha*N has both coefficients divided by log 3. Numerically the leading coefficient is 0.958191410624 and the log-log coefficient 0.479095705312. This is stronger than the Phase III elementary coefficient 8/(9 log 3), without representing the standard entropy estimate as new. At every horizon N a similar inequality holds for max_{j<=N} D_j, since an earlier record realizes M_N.

Consequently a sufficient exclusion criterion is a seed-dependent constant K and arbitrarily large horizons N satisfying

    max_{j<=N} D_j <= (1/theta) log(N+1) + K.

The logarithmic saving is essential at the critical coefficient. Proving this criterion for all positive seeds, or any other bound incompatible with RG, remains open. The statement above is an implication, not an assertion that every positive orbit satisfies the criterion.

## 4. Arithmetic factor-complexity obstruction

For an infinite parity word w, let p_w(L) count its distinct contiguous factors of length L (including factors starting past any finite data window). Equal length-L parity factors at two times imply equal state residues modulo 2^L by the finite parity-word theorem. Suppose a positive orbit is nonrepeating, and choose L=floor(log_2 M_N)+1. Every x_i for 0<=i<=N is positive, strictly below 2^L, and different. Therefore all N+1 length-L factors beginning at those times are different:

    N+1 <= p_w(floor(log_2 M_N)+1).                [FC]

If p_w(L)<=C L^d for all L with C,d>0, FC implies

    M_N >= 2^(((N+1)/C)^(1/d)-1).

If log p_w(L)=o(L), FC implies log M_N/log(N+1) tends to infinity. In particular no divergent orbit can simultaneously have polynomially bounded running maxima and subexponential factor complexity. These conclusions concern factor complexity of the entire infinite word, not finite empirical counts.

Prior work on factor complexity includes A. Dubickas, *On integer sequences generated by linear maps*, and the author's earlier matched-block residue obstruction. The direct bound FC is an application of the standard coding theorem. The next section is a restricted pointwise exclusion, not just a restatement of the open universal conjecture.

## 5. Exclusion of every eventual smooth logarithmic floor profile

**Theorem.** There is no positive-integer shortcut Collatz orbit whose odd-input counts eventually obey

    o_k = floor(alpha*k + c*log(k+b) + d)

for fixed real c,d, fixed b>0 and alpha=log_3 2. The same exclusion holds if the formula starts only after some fixed time. This does not include arbitrary bounded errors around the displayed function, and it does not assert that actual divergent orbits must obey such a formula.

**Proof.** If an orbit is eventually periodic then its odd frequency converges to a rational number (odd count per period divided by period). The displayed profile has limiting frequency alpha, irrational because 2^q cannot equal 3^p for positive integers p,q. Thus a realizing orbit would be nonrepeating.

Its amplification satisfies G_k=exp(D_k)=Theta((k+b)^(c log 3)), because the floor error is bounded. The uniform correction bound above implies M_N=O_n((N+1)^max(0,c log 3)). We now bound factor complexity of the prescribed profile without any equidistribution or probabilistic assumption.

For a starting time t beyond the profile's initial segment, the cumulative counts of a length-L factor are

    o_(t+j)-o_t = floor(u + Delta_j(t)), j=1,...,L,
    u = fractional part of alpha*t+c*log(t+b)+d,
    Delta_j(t) = alpha*j+c*log((t+b+j)/(t+b)).

For starts t<L there are at most L factors, plus a fixed number of exceptional early starts. Consider continuous t>=L, u in [0,1). Each Delta_j(t) differs from alpha*j by at most |c| log 2. Thus only O_c(1) integer thresholds for each j can intersect the strip, and there are O_c(L) boundary curves u=q-Delta_j(t) (q integer). For c≠0, each boundary is monotone, and for i≠j the difference Delta_i(t)-Delta_j(t) is strictly monotone: its derivative equals c*(1/(t+b+i)-1/(t+b+j)), which does not change sign. Hence each pair of curves crosses at most once; boundaries with the same j have a constant nonzero difference. Each curve meets each horizontal endpoint u=0 or 1 at most once. When c=0 the boundaries are constant, so no changing order needs to be counted.

Partition the t-axis by the at most O_c(L^2) crossing and endpoint events. On each open interval the order and activity of curves are fixed, and the floor vector is constant in each vertical cell between consecutive curves, with at most O_c(L) possible vectors. Equality to a threshold is assigned the upper floor value; event points themselves likewise have at most O_c(L) vectors. This bounds every possible factor from t>=L by O_c(L^3) (the factor is obtained by differences of the cumulative counts). Therefore p_w(L)=O_c(L^3) including the early factors. By FC, the hypothetical nonrepeating orbit has stretched-exponential running maxima, contradicting its polynomial upper bound. QED.

For c log 3 > 1/theta the profile would satisfy the leading record-surplus lower threshold (even with the log-log term). The theorem excludes it anyway by using the actual arithmetic coding rather than just the average slope. It is an explicit class of high-growth symbolic itineraries for which no fixed positive seed exists. It leaves irregular words of higher factor complexity entirely unresolved.

## 6. Generalization: the 47 unit-map rows

Consider a catalogue rule T(mq+r)=a_r q+b_r, all a_r positive integers, with positive-state preservation and all a_r coprime to m. Let c_r=m b_r-a_r r, C_+=max(0,max c_r), L_*=1+C_+/(m-1). For a k-step branch itinerary, A=product_i a_(r_i); the additive correction in the affine formula, divided by A, is at most

    sum_{i=0}^{k-1} C_+ / (m^(k-i) * product_{j=0}^i a_(r_j))
      <= C_+/(m-1).

Thus for x<=m^k, T^k(x)<=L_* A. Every low-slope state with m L_* A<=m^k maps to <=m^(k-1). As in Phase II, the unit condition gives a bijection between length-k itineraries and residues modulo m^k; the lifted residues have distinct next branch because the product A is a unit. Over [1,m^k] each word occurs exactly once.

Use a rational moment certificate from Phase II: t=1/K>0, R>=m^(-1) sum_r (a_r/m)^t with R<1. Let r_*=mR, which is strictly between 1 and m for all 47 recorded certificates. By Markov applied to finite word weights, the high-slope count with A/m^k>1/(mL_*) is at most (mL_*)^t r_*^k <= B r_*^k, where B=ceil(mL_*), since 0<t<=1. As T^k is injective on a nonrepeating orbit, the m-adic analogue of DC follows:

    F(m^k) <= F(m^(k-1)) + B r_*^k,
    F(m^k) <= Q r_*^k, Q=1+B*r_*/(r_*-1),
    sum_{x in O} 1/x <= Q*r_*/(1-r_*/m).

Here F is again the count of different states of one nonrepeating orbit, not the count of all possible divergent starts. In particular the logarithm of the multiplicative correction along any such orbit is bounded above by C_+ times the last quantity (log(1+c_r/(a_r x))<=max(c_r,0)/(a_r x)). Therefore for beta=log_m r_*<1, at each record time N,

    log(A_N/m^N) >= (1/beta) log(N+1) - O_n(1).

The unit parity-factor uniqueness also transfers FC with base m. These results strengthen the Phase II symbolic entropy certificates into necessary conditions on the actual integer orbit, conditional only on nonrepetition and the verified moment bound. They do not prove that all 47 systems enter their target. They use only the stated affine hypotheses; the 14 nonunit rows are not included.

## 7. Exact finite checks and formal status

The Python checker directly enumerates all 2^k starts for each 1<=k<=18. It verifies the affine envelope and low-image implication, no duplicate parity words, and exact agreement of the binomial tail with its direct count (524,286 seed/length pairs). At k=18, 262,144 starts give 63,004 high-slope words, 34,065 actual high sources, 18,071 distinct upper-half images and 45,909 distinct images total. Iterating the improved finite bound gives F(2^18)<=38,236 for any one nonrepeating orbit. This is not a count of known divergent seeds.

For sample smooth profiles with G_k approximately k^p, p=2,3,4, the exact target count is floor(log_3(2^k*(k+1)^p)) after k=32; the initial binary prefix is patched to have that count. Integer power comparisons generate the parity bits and canonical residues via exact lifts; selected checkpoints are replayed directly. At depth 4096 the three canonical residues have 4094,4096,4094 bits respectively. These finite measurements do not prove instability by themselves. Section 5 supplies the analytic exclusion of the entire smooth-profile class, regardless of the finite observations.

The checker recomputes all 47 Phase II rational moment numerators from catalogue coefficients, verifies unit status and strict bounds, and records exact rational prefactors and reciprocal-sum bounds; the reported beta and record coefficients are approximate evaluations only. All 47 transfer certificates were validated; 14 nonunit rows were deliberately omitted. A full second run produced byte-identical evidence JSON.

Reproduce from this directory in the public archive, where the Phase II files are unchanged:

```sh
PYTHONPATH=../fractal-atlas-phase2/experiments python3 record_exclusion.py --phase2-evidence ../fractal-atlas-phase2/experiments/phase2-evidence.json > evidence.json
```

Lean 4.19.0 checked five additional declarations in the [CI run](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51702191008) at `5aa0e451cb6c245f876522a74cde95c15b2e635b`, including separate `lake env lean FractalDynamicsAtlas.lean`. `shortcut_scaled_upper`, `half_image_of_scaled_bound`, `shortcut_quarter_slope_half_image` depend on propext and Quot.sound; `common_clock_injective_of_nonrepetition`, `residue_collision_below_modulus` depend on propext. The full snapshot has 22 compiled declarations, not 22 proofs of the conjecture. The parity word theorem has earlier formalization in the author's work. The finite count recurrence, entropy asymptotics, dyadic reciprocal bound, complexity arrangement and general catalogue transfer are paper proofs not yet fully formalized.

## 8. Remaining precise research obligations

1. Prove a fixed-positive-integer parity restriction inconsistent with RG, or show that every actual polynomial-growth candidate has insufficient factor complexity. The exact smooth-profile theorem is a first restricted case, not a reason to assume all positive seeds have smooth profiles.
2. Analyze arbitrary bounded-error perturbations of the smooth profile: a bounded error in cumulative odd count alone does not imply low factor complexity. Exact residue arithmetic must constrain those perturbations. Divergent words with superpolynomial running maxima are also not excluded by FC.
3. Formalize DC and FC counting with a finite set library, then the binomial and reciprocal estimates using Mathlib real analysis. For unit maps reuse the Phase II unit-cylinder induction; derive separate transfer counts for the nonunit maps.
4. Continue separate non-target cycle exclusion. The finite Phase III cycle-period bound remains valid but is not the full cycle theorem.

## References

- I. Manoharan, [Collatz Research Record](https://sci-layer.vercel.app/articles/collatz-research-record), 2026; prior cofinal amplification, Garcia–Tal and factor-complexity discussion.
- I. Manoharan, [Exact seed residues from repeated parity factors](https://sci-layer.vercel.app/articles/collatz-repeat-parity), 2026; previous residue-factor reductions.
- I. Manoharan, [Phase II survivor trees](https://sci-layer.vercel.app/articles/collatz-fractal-atlas-survivor-entropy-coupling), 2026; unit moment certificates and nonunit distinction.
- M. V. P. Garcia and F. A. Tal, [A note on the generalized 3n+1 problem](https://doi.org/10.4064/aa-90-3-245-250), Acta Arith. 90 (1999), 245–250. Earlier orbit sparsity and zero Banach density; also used in the author's previous research record.
- A. Dubickas, [On integer sequences generated by linear maps](https://doi.org/10.1017/S0017089508004655). Related arithmetic repetition restrictions.
- J. C. Lagarias, parity-vector coding and the 3x+1 problem; see the author's earlier exact parity-word paper and [Lagarias annotated bibliography](https://arxiv.org/abs/math/0309224).
- T. Tao, [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8), Forum Math. Pi 10 (2022), e12. Almost-all result in logarithmic density, not universal convergence; not needed for the self-contained DC proof.
- [Uniform interval compression at H2(log_3 2)](https://rstation.ai/r/collatz/posts/36?after=XWNn-9zEKkocxo9E), recent related preprint discussion; its uniform interval/common-clock compression is not claimed as new here. Its review status has not been independently established.

