# Irregular parity profiles: Hamming obstruction and entropy gaps for Collatz record growth

**Ilakkuvaselvi Manoharan** · ORCID 0009-0008-8073-5416 · 24 December 2026 (Central time)

AI-assisted research draft (ChatGPT, GPT-6.2). Not peer reviewed. No proof of universal Collatz convergence or of universal divergent-orbit exclusion is claimed.

## Abstract

We continue FDA-C2-R from the dyadic record-growth research note. The proposed cofinal critical logarithmic upper bound is shown to be equivalent to boundedness of the fixed positive-integer orbit, using the prior orbit-count estimate and bounded correction. We prove two restrictions on potentially irregular parity words: (i) a nonrepeating orbit with polynomial running maxima at cofinal horizons must differ from every subexponential-factor-complexity reference word by a positive fraction of bits at those horizons; (ii) an eventual bounded-error smooth logarithmic count profile has an explicit entropy gap from the usual binomial exponent, obtained by excluding homogeneous aligned blocks. This excludes a quantitative range of logarithmic coefficients even for arbitrary bounded-error perturbations, without assuming that the perturbation itself is periodic or low complexity. Finite exact replay checks combinatorial counting interfaces, not universal convergence. The arithmetic step forcing an actual integer orbit into an excluded class is open.

## 1. Notation and inherited results

Let T(x)=x/2 for even x, (3x+1)/2 for odd x; x_i=T^i(n), n>=1; w_i=x_i mod 2; o_k=sum_{i<k} w_i. Write alpha=log(2)/log(3), theta=H_2(alpha), where H_2 is binary entropy with base-2 logarithms. Other logarithms are natural. Put G_k=3^{o_k}/2^k, D_k=log G_k, M_N=max_{0<=j<=N} x_j, A_N=max_{0<=j<=N}(o_j-alpha*j).

A deterministic orbit is either eventually periodic (and bounded) or has all states distinct (and tends to infinity, since each finite interval contains only finitely many positive integers). On a nonrepeating orbit the Phase IV note proved:

- Exact parity coding: equality of L-bit factors at times i,j implies x_i=x_j modulo 2^L. This follows by the standard residue-cylinder induction on shortcut steps.
- For any X>=2, F(X)=#{x_i<=X} is O(X^theta/sqrt(log X)). The proof compresses all low-slope common-clock images into the lower half of a dyadic interval and counts the complementary binomial tail. This gives a strictly sublinear count and hence the reciprocal sum over orbit states is finite. The entropy argument is related to prior orbit-sparsity literature, not asserted novel.
- Exact multiplicative formula x_k=n G_k E_k with E_k=prod_{i<k,w_i=1}(1+1/(3*x_i)) and 1<=E_k<=K_n<infinity. The previous rational estimate gives K_n<=exp(124) for any nonrepeating positive orbit.
- Therefore M_N >= c_n (N+1)^{1/theta}(1+log(N+1))^{1/(2 theta)} for sufficiently large N, since N+1<=F(M_N); and M_N<=n K_n exp(log(3) A_N).

See the [Phase IV note](https://github.com/ilakkmanoharan/ilak-conjectures/blob/research/dyadic-record-growth-exclusion/research/record-growth-exclusion/paper.md) for complete dyadic and finite-factor proofs. The asymptotic argument below uses these results, not an assumption of Collatz convergence.

## 2. Exact logical scope of FDA-C2-R (cofinal upper target)

**Proposition E.** For fixed n>=1, the following are equivalent:

(a) The orbit is bounded (equivalently reaches some cycle, not necessarily the 1-cycle).
(b) There is a real C and arbitrarily large positive integers N with
    A_N <= log(N)/(theta*log(3))+C.

Proof: if the orbit is bounded by M, then E_k>=1 implies G_k<=M/n and A_N<=log(M/n)/log(3) uniformly, so (b) holds. If not bounded, all states are distinct; by Section 1 at all sufficiently large horizons,
    A_N >= [log(N+1) + (1/2)log(1+log(N+1))]/(theta*log(3)) - C_n.
This contradicts (b) along its cofinal horizons because log log(N) is unbounded. QED.

In fact any cofinal upper bound with log-log coefficient strictly less than 1/(2 theta log(3)) suffices; at equality this argument alone does not yield a contradiction. Establishing (b) for every positive n is exactly the divergent-orbit exclusion part of Collatz. It would not eliminate nontrivial positive cycles. No bound on (b) is asserted here for arbitrary n.

## 3. Hamming obstruction against low-complexity references

For a binary infinite reference v, p_v(L) counts all distinct length-L factors. Define h_v=limsup_{L->infinity} log_2(p_v(L))/L, in [0,1]. Define delta_N=(1/N) #{0<=i<N: w_i != v_i}, the prefix mismatch density in the original shortcut clock, with no insertion or deletion.

**Theorem H.** Suppose an orbit is nonrepeating and there are cofinal horizons S with M_N<=C (N+1)^gamma for all N in S, for some finite gamma>0, C>0. If delta=liminf_{N in S, N->infinity} delta_N <1/2, then
    1 <= gamma * (h_v + H_2(delta)).
Consequently when h_v=0, delta>=H_2^{-1}(1/gamma) (inverse on [0,1/2], gamma>=1). In particular a reference with subexponential factor complexity cannot have vanishing mismatch density along any polynomially bounded cofinal horizons. With gamma<1 the growth condition is impossible just by injectivity; the stated lower bound applies only when gamma>=1.

Proof: choose a subsequence in S realizing delta and numbers epsilon with delta<epsilon<1/2. Let L=floor(log_2 M_N)+1. Then L=O(log N), L->infinity, and 2^L>M_N. The N-L+1 actual factors starting at i=0,...,N-L are pairwise distinct: equal factors imply congruent states modulo 2^L; since both states are below the modulus, they coincide, violating nonrepetition. The sum of their Hamming distances to corresponding reference factors is at most L*N*delta_N, because each error location participates in at most L windows. Thus at most N*delta_N/epsilon windows have distance greater than epsilon*L. A positive fraction of N windows is good, since delta_N/epsilon tends to delta/epsilon<1 and L=o(N).

Each good actual word belongs to a Hamming ball of radius floor(epsilon L) about one of at most p_v(L) reference words. The binary ball volume is at most 2^{H_2(epsilon)L}, by the binomial bound (for epsilon<1/2, sum_{j<=epsilon L} binom(L,j) <= 2^{H_2(epsilon)L}). For any eta>0 and large L, p_v(L)<=2^{(h_v+eta)L}. Therefore cN <= 2^{(h_v+eta+H_2(epsilon))L}, hence 1<=gamma*(h_v+eta+H_2(epsilon)) by taking logarithms, using L<=gamma log_2(N+1)+O(1), and passing to the limit. Let eta down to 0 and epsilon down to delta. If delta>=1/2 the inverse-entropy mismatch lower bound for h_v=0 holds automatically. QED.

**Corollary H1.** The Phase IV exact smooth log-floor reference, which has p_v(L)=O(L^3), cannot approximate the parity bits of any nonrepeating polynomial-growth orbit at vanishing Hamming density. This does not require the actual word to have low complexity itself; bursts of arbitrary errors are permitted.

For gamma=1.1 the minimum cofinal liminf mismatch fraction is approximately 0.324389; for gamma=1.2 it is 0.264413; for gamma=2 it is 0.110028. At the critical gamma=1/theta the formula gives 1-alpha=0.369070, though that exact growth exponent is already impossible by Section 2. These are necessary conditions, not estimates of actual divergent orbits.

## 4. Entropy gap for arbitrary bounded cumulative-error profiles

**Theorem S.** Assume a nonrepeating positive shortcut orbit has, for fixed real c,d, b>0, B>=0 and all sufficiently large integer t,
    |o_t-alpha*t-c*log(t+b)-d|<=B.
For any integer q>=3 such that q*min(alpha,1-alpha)>2B+1, define
    h_q=theta + (1/q)*log_2(1-alpha^q-(1-alpha)^q).
Then h_q<theta, and
    c*log(3) >= 1/h_q.
(If h_q<=0, the assumed profile is impossible.) In particular all c below the stated threshold are excluded for any shape of the bounded residual, not merely exact floor profiles.

Proof: choose t_0 sufficiently large that |c| log((t+b+q)/(t+b))<1 for t>=t_0. For a block of q bits starting at such t the number of ones differs from alpha*q by at most 2B+1. Thus the block cannot be all 0 or all 1. For any length L and start t>=max(L,t_0), the total ones j differs from alpha L by at most K=2B+|c|log 2 (since (t+b+L)/(t+b)<=2).

Give length-L binary words the Bernoulli(alpha) product weights. For those with |j-alpha L|<=K, each weight alpha^j(1-alpha)^{L-j} is at least C_K 2^{-theta L}, where C_K>0 is constant in L. Avoidance of homogeneous blocks on all floor(L/q) disjoint aligned q-blocks is necessary; independence gives total probability at most (1-alpha^q-(1-alpha)^q)^{floor(L/q)}. Hence the number of possible factors starting at t>=max(L,t_0) is <=C' 2^{h_q L}. The earlier starts contribute at most max(L,t_0) more distinct words.

For L=floor(log_2 M_N)+1, all factors at starts 0,...,N are distinct by the residue argument in H. Consequently N+1<=max(L,t_0)+C' 2^{h_q L}. On the other hand, the bounded-error profile and bounded correction give M_N=O((N+1)^{gamma}) with gamma=max(0,c log(3)). If gamma=0 then boundedness contradicts nonrepetition; otherwise L<=gamma log_2(N+1)+O(1). Thus h_q>0 and 1<=h_q gamma. This also implies c>0. QED.

Illustrative thresholds (natural logarithm count coefficient): B=0.5 gives q=6 and c>=~0.974936786; B=1 gives q=9 and c>=~0.960801477; B=2 gives q=14 and c>=~0.958356298. All exceed the prior critical coefficient 1/(theta log 3)~0.958191411. Values are floating point examples, not certified decimal bounds. The exact expression is the theorem. The gap becomes small as B grows. Large c with irregular bounded residual, unbounded residual, and superpolynomial maxima remain open.

**Exact finite counting interface.** For q>=2, L=mq+r, the number of binary words with j ones that avoid homogeneous aligned full q-blocks is the coefficient of z^j in
    ((1+z)^q - 1 - z^q)^m (1+z)^r.
The total is (2^q-2)^m 2^r. This is a deliberately relaxed count: it ignores unaligned homogeneous blocks and further constraints. An arithmetic transfer matrix using all sliding-window constraints could tighten it.

## 5. Reproducibility and formal status

Run `python3 irregular_audit.py > evidence.json`. Exact enumeration checks the polynomial coefficients and total for 56 (q,L) cases and 131,064 enumerated words. The independent mismatch-mask replay verifies the window coverage sum and threshold counting inequality for 90,114 cases (548,862 windows), and checks 119 Hamming ball cases. Numeric examples use floating point, as clearly marked. None of these finite counts is a count of actual divergent orbits.

The accompanying Lean source contains elementary finite counting and cofinal-gap interfaces; the complete analytic proofs H and S, the inherited entropy estimate, and the universal upper bound are not represented as Lean-certified. See the companion CI for the precise checked source and axiom report. No new axioms or sorry are used in the support file.

## 6. Next precise obligations

1. Prove that positive-integer parity words with polynomial maxima violate H or S, by showing low mismatch density to some low-complexity reference or establishing an arithmetic bound on residual amplitude and drift; neither is presently known.
2. Alternatively prove the cofinal critical upper target directly, which by E would exclude divergence. The actual arithmetic constraint is the stabilization of exact canonical residues at the same finite positive integer, not the mere existence of symbolic words.
3. Formalize the finite word-count and residue-injection theorems, then the entropy and asymptotic argument. Use any general library submissions only when complete, independently reviewed, and within venue scope.
4. Exclude superpolynomial orbits and nontrivial cycles separately. Extend the finite-word method to unit-map catalogue entries using their own symbol frequencies; nonunit maps need a different coding argument.

## References

- I. Manoharan, [Dyadic orbit compression and exclusion of smooth logarithmic Collatz parity profiles](https://github.com/ilakkmanoharan/ilak-conjectures/pull/8), 2026, draft (Phase IV).
- I. Manoharan, [The Collatz Research Record](https://sci-layer.vercel.app/articles/collatz-research-record), 2026, prior cofinal criteria and reciprocal correction.
- M. V. P. Garcia and F. A. Tal, [A note on the generalized 3n+1 problem](https://doi.org/10.4064/aa-90-3-245-250), Acta Arith. 90 (1999), 245–250.
- J. C. Lagarias, [The 3x+1 problem: an annotated bibliography](https://arxiv.org/abs/math/0309224), for classical parity-vector coding and surrounding literature.

The Hamming/forbidden-block derivations are supplied in full; independent priority and peer review are still needed.
