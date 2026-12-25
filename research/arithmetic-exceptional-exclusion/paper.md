# Arithmetic exceptional-set exclusion: coprime-six correction certificates and record-growth reductions

**Ilakkuvaselvi Manoharan** · ORCID 0009-0008-8073-5416 · 24 December 2026 (Central time)

Research draft; AI-assisted (ChatGPT). Not peer-reviewed. The Collatz conjecture and the 59 other universal cycle-entry conjectures remain open in this work.

## Abstract

We sharpen the Phase II exceptional-itinerary necessary condition by exploiting the eventual avoidance of multiples of three and the spacing of distinct odd shortcut Collatz inputs. An exact rational telescoping correction yields a ninth-power integer inequality, an explicit upper bound on the minimum of any primitive positive cycle, and a logarithmic parity-discrepancy restriction at record times of a putative divergent orbit. The latter excludes divergent trajectories whose slope surplus is eventually smaller than `(8/9) log k` by a fixed logarithmic margin; proving such a restriction for all ordinary positive integers remains open. Six supporting modular and spacing lemmas have passed Lean 4.19.0 CI. Direct finite rank-exit scans independently cover both Collatz clocks through one million seeds and all 59 fractal-inspired maps through 100,000 seeds each; a further shortcut scan covers four million seeds. With the cycle-minimum bound this independently excludes primitive non-target shortcut cycles of periods 1 through 10,000. These are deliberately modest finite checks, not an improvement on the best published computational cycle bounds.

## 1. Definitions and exact open target

Use `T(x)=x/2` for even x and `T(x)=(3x+1)/2` for odd x. Its closed target cycle is `{1,2}`. For positive seed n write `x_j=T^j(n)` and `o_k` for the number of odd inputs among `x_0,...,x_(k-1)`. The depth-k survivor set consists of n with `x_j>=n` and `x_j` outside the target for all `0<=j<=k`. The intersection over k is empty exactly when every positive seed eventually enters the target: the forward direction is strong induction on n using a strict descent or target hit; the reverse follows immediately from entry. This was established in Phase II and is not a new proof of convergence.

If an orbit repeats then its tail is a cycle. If it never repeats, every bounded set contains only finitely many of its states, hence its states tend to positive infinity. Accordingly complete integer exclusion reduces to two genuinely separate obligations: exclude a non-target cycle and exclude an infinite nonrepeating orbit. A high-dimensional or measure-zero symbolic set does not on its own prove either obligation.

## 2. Coprime-six tail reduction (paper proof; supporting Lean lemmas)

For an odd input x, `2 T(x)=3x+1`, so `3` does not divide `T(x)`. For an even input nondivisible by 3, division by 2 preserves this property. Therefore `3` does not divide any orbit state after the first odd update. Each positive orbit reaches an odd input after finitely many initial halvings. A nonrepeating divergent orbit can be recentered at the least state of its tail after that odd update. The recentered minimum n is odd, since an even n would descend; n is not divisible by 3 and n>=5 since the target must be avoided. All subsequent states are at least n and every odd state is congruent to 1 or 5 modulo 6. The same statements hold for the minimum of a non-target primitive positive cycle: it has an odd input and the post-odd invariant propagates around the cycle, and its least state cannot be even.

In the increasing list of positive integers coprime to 6, successive gaps alternate 2 and 4, so any three distinct such integers in increasing order span at least 6. If the distinct odd inputs of a prefix, in sorted order, are `u_0<...<u_(o-1)` then `u_(2j)>=n+6j`; the other odd input in each pair is also at least this value. This proof only assumes pairwise distinct inputs before the endpoint; the endpoint itself is permitted to coincide with the first input for a primitive cycle.

## 3. Exact ninth-power correction bound

For any prefix with distinct inputs, n>=5, every input `x_i>=n`, and every odd input coprime to 6, the exact multiplicative identity is

    x_k / n = (3^o / 2^k) E_k,
    E_k = product over odd inputs x_i of (1 + 1/(3 x_i)),   o=o_k.

Let q=ceil(o/2). For each pair of sorted odd inputs, including a possible padded single final input, their contribution to `log E_k` is at most `2/(3(n+6j))`, using `log(1+t)<=t`. For v>3, the elementary integral inequality

    log((v+3)/(v-3)) = integral from 0 to 3 of (1/(v-t)+1/(v+t)) dt >= 6/v

holds because the integrand is `2v/(v^2-t^2)>=2/v`. Thus the ninth power of each pair factor is at most `(v+3)/(v-3)`. Multiplying over j=0,...,q-1 telescopes; if o=0 the product is 1. This proves

    E_k^9 <= (n+6q-3)/(n-3).

Clearing positive denominators gives the exact integer test (no logarithm approximations):

    (2^k x_k)^9 (n-3) <= (3^o n)^9 (n+6q-3).       [C9]

Under the no-descent premise x_k>=n, this implies

    2^(9k) (n-3) <= 3^(9o) (n+6q-3).              [ND9]

A violation of ND9 therefore forces a descent by time k, provided the distinct-input and admissibility assumptions hold (a repetition instead requires the cycle analysis). This is sharper in asymptotic correction exponent than the earlier all-distinct-input harmonic budget: correction growth is bounded by O_n(k^(1/9)). It does not presume any probability law for parities.

## 4. Record-growth restriction for a divergent positive orbit

Recenter on the minimum n from Section 2. At every new global prefix-record time k, the distinct integer states `x_0,...,x_k` all lie in `[n,x_k]`, so `x_k>=n+k`. A divergent orbit has infinitely many record times. From C9 and `6q<=3k+3` we get at each such time

    (3^o / 2^k)^9 >= ((n+k)/n)^9 * (n-3)/(n+3k).

Taking natural logarithms and absorbing constants depending on the fixed n yields

    o_k log 3 - k log 2 >= (8/9) log k + O_n(1)

along infinitely many k. In particular, with `alpha=log(2)/log(3)`, every divergent positive orbit satisfies

    limsup_{k->infinity} (o_k-alpha*k)/log k >= 8/(9 log 3).

The finite recentering does not change this limsup: both the odd count and time shift differ by fixed constants, and the denominator changes asymptotically by a factor tending to one. An eventual inequality `o_k log 3 - k log 2 <= (8/9-epsilon) log k` with fixed epsilon>0 contradicts divergence. A density bound `liminf o_k/k>=alpha` alone is insufficient, and even exact asymptotic density alpha allows the necessary logarithmic excess.

**Open arithmetic obligation FDA-C2-R:** prove that no positive-integer shortcut orbit can sustain the record-time inequality above at infinitely many record times. One sufficient, stronger target is a uniform-in-time (but seed-dependent) upper slope-surplus estimate strictly below `(8/9) log k`. This is a new formulation to investigate, not an established theorem. In fact every eventually periodic positive orbit has a negative average slope (Section 5); therefore a global subcritical parity-discrepancy theorem would exclude precisely the remaining divergent case. Do not count the reformulation as solving it. An infinite symbolic word can satisfy the slope condition without corresponding to a positive integer.

## 5. Primitive-cycle minimum bound

Let k be the least period of a non-target positive cycle; n its least state, and o its odd count (at least one). Since `x_k=n` and E_k>1, necessarily `3^o<2^k`. The k inputs of a primitive cycle are distinct and the coprime-six bound applies. Rearranging ND9 gives

    n <= 3 + floor(6 ceil(o/2) * 3^(9o) / (2^(9k)-3^(9o))).    [CM9]

For fixed k, the RHS is nondecreasing in o whenever `3^o<2^k`. The largest possible o is computed by integer comparison, not logarithm rounding. Thus the maximum RHS bounds the minimum of every such cycle of period k. A rank scan verifying all seeds through a bound B is sufficient to rule out every cycle whose CM9 upper bound is <=B. The cycle length is in shortcut steps, not ordinary steps or odd-only steps. The known target is not excluded by this argument because it is not in the n>=5 domain.

Our independent finite scan verifies all seeds through 4,000,000 in the shortcut clock by strict descent or target entry in at most 224 steps, from which strong induction establishes target entry for that finite seed interval. For each k<=10,000, CM9 has upper bound at most 3,323,101 (maximum at k=9971, o=6291; periods without an odd input cannot be cycles). All these hypothetical non-target primitive periods are therefore excluded. This is a finite self-contained certificate; the bound is not a claim of an improved literature record.

## 6. Transfer to all 59 residue-affine maps (general exact correction, no unit assumption)

Write `T(mq+r)=a_r q+b_r` with `a_r>0` and positive-state preservation. Put `c_r=m b_r-a_r r`; the correction factor on state x is `1+c_r/(a_r x)>0`. Choose the nonnegative integer `C=max_r ceil(max(c_r,0)/a_r)`. If k input states are distinct and at least n>0, sort them; the jth is at least n+j. By Bernoulli's inequality,

    product_i (1+c_(r_i)/(a_(r_i) x_i))
      <= product_j (1+1/(n+j))^C = ((n+k)/n)^C.

With `A=product_i a_(r_i)` this proves the integer inequality

    m^k x_k n^C <= n A (n+k)^C.

For an escaping orbit recentered at a tail minimum, mean logarithmic slope is therefore nonnegative in the lower limit (as in the prior adic paper). This is a necessary condition even for nonunit branches, without a Bernoulli coding assumption; the exact test may be weak when C is large. It does not supply any entropy bound for nonunit systems, nor an exclusion of all exceptional integers. Residue-specific sparsity or branch-dependent groups could sharpen the exponent in the same way as the coprime-six Collatz bound. The 59 systems require separate cycle and escape arguments; do not transfer the Collatz-specific modulus-six statement to them.

## 7. Finite experiment and verification

The rank-exit checker directly iterates each map until a strict decrease or specified target hit with a cap of 10,000 operations per seed. It processes the seeds in ascending order and halts the verified interval at the first failure. This is a finite natural-rank proof by induction, rather than an unqualified prediction from sample trajectories. All listed endpoints are positive. For each scanned map every seed in the stated interval is checked; the SHA-256 of the newline-separated `seed,step_count,endpoint` transcript is recorded. The hash records reproducibility; it is not a formal proof of the computation or a cryptographic substitute for replay. No cached suffix shortcut is used.

- Ordinary Collatz through 1,000,000: maximum rank-exit time 287, at seed 626331 (endpoint 597017).
- Shortcut Collatz through 1,000,000: maximum rank-exit time 176, at seed 626331 (endpoint 597017).
- Shortcut extension through 4,000,000: maximum rank-exit time 224, at seeds 1126015 and 2252031.
- All 59 other maps through 100,000 each: all prefixes verified. Ternary seven-cycle max 202 at seed 56938. The largest time across these variants is 9842, for Deleted cells d=10 at seed 78733.
- Total distinct map/seed combinations across these scans: 10,900,000 (ordinary 1M + shortcut 4M + 59*100k; the 1M shortcut prefix is included, not counted twice).
- Exact C9 endpoint inequalities checked for 19,712 distinct-input prefixes from 3,332 seeds at most 10,000 coprime to six and at least 5. ND9 violated at the first rank exit for 3,331 of those seeds. No conclusion beyond these tested prefixes follows. A second affine-numerator implementation agreed with 31,000 prefix checks and replayed 93 longest-time witnesses; both cycle-bound JSON records were regenerated exactly. See `check_evidence.py` and `verification.json`.

`exclusion.py` uses the pinned Phase II `audit.py` catalogue. `cycle_bounds.py` computes CM9 using only integer powers and comparisons. JSON records store results, not a claim of independently peer-verified evidence. To reproduce from this directory:

```sh
PYTHONPATH=../fractal-atlas-phase2/experiments python3 exclusion.py > evidence.json
PYTHONPATH=../fractal-atlas-phase2/experiments python3 -c 'import json; from exclusion import rank_scan, SHORTCUT; print(json.dumps(rank_scan(SHORTCUT,4_000_000,10_000),indent=2))' > shortcut-4m.json
python3 cycle_bounds.py --verified-bound 1000000 > cycle-evidence.json
python3 cycle_bounds.py --verified-bound 4000000 > cycle-4m-evidence.json
```

## 8. Formal proof scope and next steps

In Lean 4.19.0, the six declarations `shortcut_positive`, `shortcut_odd_avoids_three`, `shortcut_preserves_nonmultiple_three`, `trajectory_avoids_three`, `odd_nonmultiple_three_residue`, `coprime_six_spacing` extend the earlier 11 declarations. The [CI run](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51698053915) succeeded at commit `e09c2e4f0536501d7583b5b21d438faf9a8538c8`, including separate Lean execution; the six new axiom reports contain only `propext` and `Quot.sound`. These verify modular/spacing ingredients, not the full analytic telescoping proof, its logarithmic corollary, integer cycle enumeration, or universal exclusion. All those status distinctions matter. The accompanying full Lean file is a source snapshot of that commit.

Next: formalize sorted-pair telescoping and CM9 in Mathlib with a proof-producing integer certificate, derive residue-aware correction exponents for the remaining maps, and investigate how the exact binary digits of a fixed positive integer constrain the arithmetic record-time parity discrepancy. Proving a bound on symbolic word counts or increasing finite seed caps cannot suffice on its own.

## References and provenance

- Ilakkuvaselvi Manoharan, [Phase II survivor trees and exceptional adic sets](https://sci-layer.vercel.app/articles/collatz-fractal-atlas-survivor-entropy-coupling), 2026.
- Ilakkuvaselvi Manoharan, [Exact reductions for ordinary Collatz orbits using descent, harmonic bounds, and parity counts](https://sci-layer.vercel.app/articles/ordinary-collatz-exact-reductions), 2026; earlier distinct-input harmonic argument.
- Ilakkuvaselvi Manoharan, [Fractal structure and exceptional trajectories](https://sci-layer.vercel.app/articles/fractal-structure-exceptional-trajectories), 2026; earlier necessary mean-log-slope and symbolic cover criteria.
- K. G. Monks and J. Yazinski, [The autoconjugacy of the 3x+1 function](https://doi.org/10.1016/S0012-365X(03)00125-0), Discrete Mathematics 275 (2004), 219–236; prior restrictions on odd density.
- T. Tao, [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8), Forum of Mathematics, Pi 10 (2022), e12; logarithmic-density result, not all seeds.

The elementary steps above are independently derived from the stated definitions; priority/novelty and the analytic proofs require external review. No claims of solving an open conjecture are made.
