# CSAD-18 per-hypothesis verification matrix

Sanitized public traceability, 2026-12-29. Original source and local checker evidence already archived at [public staged CSAD-18 archive](https://github.com/ilakkmanoharan/ilak-conjectures/pull/83), exact public revision `7e046fdc76c32e23bc72a57e4c066666ab8c8175` and matching proof blobs below. Original historical acceptance: 2026-12-28 10:34:24 UTC, Lean 4.19.0 Std (6caaee842e94). Declaration-level evidence is [LEAN_AUDIT.md](LEAN_AUDIT.md); raw logs are not included. No fresh kernel or official checker run. P = propext; Q = Quot.sound; C = Classical.choice.

| Stable hypothesis | Exact scope/assumptions and claim | Declaration and dependencies | Original verdict / open obligation |
|---|---|---|---|
| CSAD-18.R1.H1 | For natural seed n and prefix k, let S be odd inputs; 2^k T^k(n) product(S) = n product(3x+1 over S). | CSAD18.orbit_product; twice_step, odds_succ, prod_append. D | Historical local PASS P,Q; no general drift bound. |
| CSAD-18.R1.H2 | Distinct list S of naturals x≥m+1, m>0: m product(3x+1)^3 ≤ (m+length S)(3^length S product(x))^3. | CSAD18.distinct_cube_correction; distinct_harmonic, sorted_harmonic, local_cube, prod_cross, prod_scale/pow, positive cancellation. D | Historical local PASS P,Q; finite distinctness only. |
| CSAD-18.R2.H1 | n≥2, all inputs j<k survive and are pairwise distinct: (n−1)(2^k T^k(n))^3 ≤ (n−1+o)(n 3^o)^3. | CSAD18.prefix_cube_bound; R1.H1–H2, odd_list_bound, odd_list_nodup. D | Historical local PASS P,Q; cannot assume distinctness forever. |
| CSAD-18.R2.H2 | n≥2, n≤N≤B, o≤B, A>0, D≤AH, cube bound (n−1)(Ax)^3≤(n−1+o)(nD)^3, 4N²H³<B² imply x<B. | CSAD18.escape_from_drift; cube_escape_exclusion is separate strict-certificate helper. D | Historical local PASS P,Q; drift ceiling remains unproved. |
| CSAD-18.R3.H1 | Positive period k, n≥2, all inputs≥n, T^k(n)=n imply 3^o<2^k. | CSAD18.cycle_gap; prod_odd_strict, R1.H1, positivity. D | Historical local PASS P,Q,C. |
| CSAD-18.R3.H2 | R3.H1 assumptions plus pairwise distinct inputs: (n−1)((2^k)^3−(3^o)^3)≤o(3^o)^3. | CSAD18.cycle_minimum_cap; cycle_cube_balance, cycle_minimum_cap_core, R2.H1, R3.H1. D | Historical local PASS P,Q,C, not full cycle exclusion. |
| CSAD-18.R4.H1 | Same n,N,B,H conditions in bridge, strict width, conditional drift at every distinct prefix j≤B if surviving through B, conditional no repeat i<j≤B if surviving; then some j≤B descends below n. | CSAD18.drift_and_no_repeat_clear; orbit_eq, CSAD17.finite_window_trichotomy, R2.H1–H2. B+D+P17 | Historical local PASS P,Q,C; two hypotheses below still open. |
| CSAD-18.R4.H2 (original CSAD-18A-H1) | Existence of universal integers K≥1,b≥0 for the finite-survivor drift ceiling, H=K N^b, N=2^L, B=4K²N^(2b+2). | No complete Lean proof or corresponding exact registered upstream file. | OPEN; not implied by R2.H1. |
| CSAD-18.R4.H3 (original CSAD-18B-H1) | Universal no-repeat through the preceding B for every surviving seed, equivalently sufficient exclusion of nontrivial positive cycles. | No complete Lean proof or corresponding exact registered upstream file. | OPEN; R3 only necessary inequalities. |
| CSAD-18.R5.H1 | Bounded exact computation: seeds 2≤n<2^22, ≤10000 shortcut steps per seed, 4,194,302 seeds clear, max 224; periods 1–10000 screen within replay. | Original bounded synthetic integer scan (source and raw logs excluded from this public archive); R3.H2. | Historical Python computation and 3 regression tests, NOT Lean/kernel certificate or unbounded proof. |

## Immutable source/evidence anchors

| Alias / file | Git blob | SHA256 |
|---|---|---|
| D: lean/DistinctCorrection.lean | b17a30be524389299e419f5d71165d9085a74ba8 | 031bc3d4293b6347b8be3a2f1bf7be3a12cd0a09dcea5cdbd6a14f23f2a7f719 |
| P17: lean/PrefixClearance.lean | 2e933bba8bf31e36e9d86a969207c71d661f23b0 | 0a21650604c34bbb601ee835e6035b465af6c29aab59ec4b91175f99107ca227 |
| B: lean/ClearanceBridge.lean | 5498ff1c88484e67ed2e6582d57d4af7a8d2ea55 | 78dfbd315a9dd700775426a730e670d9e605332d3f918013843918ab5e747e9f |

Reproduction from the CSAD-18/lean directory under the pinned lean-toolchain: `lean -o DistinctCorrection.olean DistinctCorrection.lean`; `lean -o PrefixClearance.olean PrefixClearance.lean`; `LEAN_PATH=. lean ClearanceBridge.lean`. The sanitized LEAN_AUDIT.md records the original theorem-specific axioms and PASS. No sorryAx or custom axioms among listed historical declarations. This run did not execute Lean; compiler unavailable locally. No upstream submission or unconditional Collatz result. Public archive source blobs remain exact, not a claim of current-head verification.

## CSAD-18.R3.H3 — extension review registration (2026-12-29)

Source: [initial public staged archive](https://github.com/ilakkmanoharan/ilak-conjectures/blob/fa3bf297e613cc2feb8ca174fdba97392ef8f9b8/research/CSAD-18/extension-R3-H3/lean/WheelHelpers.lean), `extension-R3-H3/lean/WheelHelpers.lean`, Git blob 1dffd73db8c9c7381b3e72f3c24562d8d5fd2101, SHA256 e6cbd864ce2c2c631eca3887271dee049461c7ec2fa2bac75d17ace31a5d638f, pinned Lean 4.19.0 Std. No compiler available in current worker; no kernel or axiom verdict. Reproduction from extension-R3-H3/lean with pinned compiler: `lean WheelHelpers.lean` (five print-axiom requests). No unsupported Lean proof or claim of verification.

| ID | Claim, assumptions and dependency | Candidate declaration / status |
|---|---|---|
| CSAD-18.R3.H3.R1.a | Odd natural n has nonzero T(n) mod 3; shortcut definition. | CSAD18Wheel.odd_step_not_three; unexecuted. |
| CSAD-18.R3.H3.R1.b | If n mod 3≠0, then T(n) mod 3≠0; relies on the shortcut parity cases. | CSAD18Wheel.step_preserves_not_three; unexecuted. |
| CSAD-18.R3.H3.R1.c | If n>1, n mod 3≠0, n≤T n and n≤T(T n), then n mod12 is 7 or 11. | CSAD18Wheel.minimum_residue; unexecuted, full orbit-to-minimum setup not encoded. |
| CSAD-18.R3.H3.R1.d | For naturals y≤x, (3x+1)y≤(3y+1)x. | CSAD18Wheel.correction_ratio_antitone; unexecuted. |
| CSAD-18.R3.H3.R1.e | n mod6=1 or5; ordered wheel arithmetic lower bound n−1+3i. | CSAD18Wheel.lower_wheel_formula; unexecuted. |
| CSAD-18.R3.H3.R1 | Positive simple cycle with n≥2 minimum and k>0, o odd inputs: n mod12∈{7,11}, (n−4)((2^k)^9−(3^o)^9)≤3o(3^o)^9; relies on original cycle product/gap, sorted distinct wheel and positive denominator telescope. | Complete analytical derivation in extension-R3-H3/companion/proof.md; full Lean theorem and axiom audit OPEN. Candidate helper declarations do not prove whole inequality. |

All five candidate helpers need actual elaboration and permitted axiom audits at the same pinned source; then formalize sorted distinct odd-list bound, cycle-to-wheel link and product telescope. No official target or accepted verdict.

| CSAD-18.R3.H3.R1.H1 | For shortcut periods 1–40000 intersect the cubic/ninth-power caps, take maximum admissible odd count and restrict minima to 7/11 mod12; finite replay candidates below 285794184 descend within 10000 steps. | Exact Python 6 tests, 47,632,364 candidate minima, 0 nonclearing; NOT Lean. Source extension-R3-H3/experiments/wheel.py blob 080cb9ea2889936efd12588aa995e6a4ef043aeb, SHA256 dcb2702224db55af8c3e99a8b80813f72c74ca281f8c662b89331606e0308f4f; two aggregate JSON result files and CHECKER_STATUS.md. Full formal certificate OPEN. |

## 2026-12-30 correction — supersedes unexecuted extension status

Exact R1 analytic cap is locally kernel-verified at canonical [PR #64](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/pull/64), head `592d3c455452fcd27aa08b739b9502c401d5cdb0`. `CSAD18Wheel.simple_cycle_ninth_cap` derives the residue, strict gap, and ninth-power cap, with 26 extension declarations passing Lean 4.19.0 Std and 27 historical dependency declarations replayed. See [verification addendum](extension-R3-H3/LEAN_VERIFICATION_ADDENDUM.md) and exact compiler/axiom log. The R1.H1 finite screen is not kernel-verified; global Collatz remains open. No official target or submission receipt.
