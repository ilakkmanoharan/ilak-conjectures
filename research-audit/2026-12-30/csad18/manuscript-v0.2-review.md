---
title: "Residue-wheel minimum cap and bounded cycle exclusion for shortcut Collatz"
author: "Ilakkuvaselvi Manoharan (ORCID 0009-0008-8073-5416)"
date: "30 December 2026 | CSAD-18.R3.H3, proposed v0.2 (author review)"
geometry: margin=0.9in
fontsize: 11pt
---

## Abstract

We refine the CSAD-18 minimum-state cap for hypothetical nontrivial simple cycles of the shortcut Collatz map. Every such cycle consists of nonmultiples of three, and its minimum is 7 or 11 modulo 12. Sorting distinct odd states against the exact residue wheel yields a ninth-power telescoping inequality. An exact integer computation then restricts all possible cycle minima for shortcut periods through 40,000 to a bounded set; direct finite replay of all 47,632,364 admissible minimum candidates below 285,794,184 gives a first descent in at most 368 shortcut steps. Consequently this bounded computation, together with the analytic inequalities, excludes nontrivial simple cycles in that period range. This is not a world-record cycle bound, universal cycle exclusion, a full Collatz proof, or a claim of independent novelty. The ninth-power necessary condition has a recorded Lean kernel check; the integer enumeration remains computational evidence.

## 1. Problem, assumptions and relation to prior work

Use the shortcut map $T(x)=x/2$ for even positive integers and $T(x)=(3x+1)/2$ for odd ones. Let $x_j=T^j(n)$ and suppose $k>0$, $x_k=n\ge2$, all $k$ inputs $x_0,\dots,x_{k-1}$ distinct, and $n=\min_j x_j$. Write $o$ for the number of odd inputs and sort those inputs as $s_0<\cdots<s_{o-1}$. All are positive. An all-even cycle is impossible because every step would strictly decrease. Multiplying the step identities and cancelling the positive common factors gives

$$ 2^k=\prod_{i<o}\frac{3s_i+1}{s_i}=3^o\prod_{i<o}(1+1/(3s_i)). $$

In particular $o>0$ and $2^k>3^o$. CSAD-18.R3.H2 supplies the historical cubic cap

$$ n\le 1+\left\lfloor\frac{o(3^o)^3}{(2^k)^3-(3^o)^3}\right\rfloor. $$

That cap and its exact source/axiom audit are recorded in the [staged public archive](https://github.com/ilakkmanoharan/ilak-conjectures/pull/83). This extension preserves the original proof. The present objectives are: (H3a) prove wheel constraints; (H3b) derive a new necessary bound within the CSAD-18 approach; (H3c) use exact finite arithmetic to close a specified bounded period range. Classical work on hypothetical cycles is much stronger than this small bounded screen; see Simons and de Weger [1]. Hercher [3] treats the number of local minima, not shortcut period, and derives a lower bound of 92 local minima. Angeltveit [4] develops a distinct algorithm for finite convergence verification. The present contribution is an auditable residue-wheel refinement and exact scoped formalization; it is not an improved global computational record. We do not assert priority or independent novelty over known Collatz estimates.

## 2. H3a: the residue wheel

An odd step satisfies $2T(x)=3x+1$, hence $T(x)$ is nonzero modulo 3. An even step from a nonmultiple of 3 divides by 2 and remains a nonmultiple of 3. Every state on a cyclic orbit is reachable from the successor of an odd input, so all states are nonmultiples of 3. The minimum $n$ must be odd (otherwise the next state is smaller). If $n\equiv1\pmod4$ and $n>1$, the next state is even and

$$ T^2(n)=(3n+1)/4<n. $$

Thus $n\equiv3\pmod4$ and $3\nmid n$, equivalently $n\equiv7$ or $11\pmod{12}$; in particular $n\ge7$.

Since the odd inputs are distinct and coprime to 6, the sorted sequence is coordinatewise at least the ordered list of admissible integers from $n$. For $i=2j+r$, $r\in\{0,1\}$, the $i$th such integer is $n+6j$ if $r=0$, and $n+6j+4$ if $r=1,n\equiv1\pmod6$, or $n+6j+2$ if $r=1,n\equiv5\pmod6$. In every case,

$$ s_i\ge q_i:=n-1+3i\ge6. $$

No analogous nonmultiple-of-3 premise is asserted for arbitrary surviving prefixes: this constraint uses cyclicity.

## 3. H3b: ninth-power bound

For $t\ge0$, the derivative of $(1+t)^9(1-9t)$ is $-90t(1+t)^8\le0$. Its value at zero is 1. Substituting $t=1/(3q)$ for $q>3$ proves the rational inequality

$$ (1+1/(3q))^9\le q/(q-3). $$

The correction factor is decreasing in its positive argument. Therefore, using H3a and telescoping,

$$
\left(\frac{2^k}{3^o}\right)^9
=\prod_{i<o}(1+1/(3s_i))^9
\le\prod_{i<o}\frac{q_i}{q_i-3}
=\frac{n-4+3o}{n-4}.
$$

Since $n\ge7$ and $2^k>3^o$, multiply by positive denominators and rearrange:

$$ (n-4)\big((2^k)^9-(3^o)^9\big)\le3o(3^o)^9. $$

Equivalently,

$$ n\le 4+\left\lfloor\frac{3o(3^o)^9}{(2^k)^9-(3^o)^9}\right\rfloor. $$

Intersect the two caps from Sections 1 and 3 rather than asserting the new one always improves the old cap. For fixed $k$, both rational right-hand quotients are nondecreasing in $o$ over the allowed range $3^o<2^k$: both numerator factors increase while the positive denominator decreases. Thus use the largest such $o$ without floating point. Round the smaller integer cap down to the largest integer in residue classes 7 or 11 modulo 12. A hypothetical minimum must lie below or at that rounded cap.

There is an exact product envelope using the ordered admissible wheel instead of $q_i$; it is sharp for the class of distinct admissible integer lists, but need not be realizable by Collatz trajectories. The ninth-power inequality is a computationally efficient closed form, not that exact envelope. In particular no conclusion follows for arbitrary large $k$: the gap between powers can be tiny relative to their size.

## 4. H3c: bounded exact finite replay

The supplied Python 3 script uses only integer arithmetic, incrementally updating powers with shifts and multiplication and computing quotients by integer division. It screens every $1\le k\le40000$. The maximum old cap is 285,809,786; maximum ninth-power cap is 285,794,189, both at $(k,o)=(24727,15601)$. After intersecting and applying the minimum residue constraint, the largest admissible candidate is 285,794,183.

The first independent replay interval is $[2,67108864)$; the second is $[67108864,285794184)$. For all integers in these intervals with residue 7 or 11 modulo 12, iterate the exact shortcut map until the first value below the seed, with a fixed limit of 10,000 steps. Results:

| Interval | Candidate minima | Descent steps | Max first descent |
|:--|--:|--:|--:|
| First | 11,184,810 | 111,519,074 | 305 |
| Second | 36,447,554 | 363,402,333 | 368 |
| Total | 47,632,364 | 474,921,407 | 368 |

No candidate failed to descend within the limit. The maximum witness in the second interval is 95,592,191. The first interval alone covers 39,998 of the 40,000 screened periods (the unclosed periods were 23,673 and 24,727); the second closes the remaining bound. The 6 regression tests cover wheel enumeration, local ninth-power inequality, minimum residues, monotonicity, product envelope and exact finite replay. These are deterministic mathematical computations, not experimental physical data or Lean-certified enumeration.

If a hypothetical simple positive cycle of shortcut period at most 40,000 existed with minimum at least 2, its minimum would be in the checked set by Sections 1–3. A descent below it contradicts minimality. This is finite-period exclusion conditional on correctness of the executed integer replay and analytic proof.

## 5. Verification boundary and reproducible source

The 30 December verification addendum to the original v0.1 reports an actual local Lean 4.19.0 Std kernel run (compiler commit `6caaee842e94`), not hosted CI or peer review. In namespace `CSAD18Wheel`, `simple_cycle_ninth_cap` establishes, for the actual shortcut orbit with positive period, return to its minimum at least two, and distinct period inputs, the residue classes, strict power gap and denominator-cleared ninth-power cap. `periodic_cycle_ninth_cap` is the related periodic-cycle formulation. The checked source replays historical `DistinctCorrection.lean` and derives the wheel bound, reverse Bernoulli inequality, and product telescope. The compiler log gives 17 helper and 9 integration theorem-specific verdicts; another 27 historical dependency declarations were replayed. Reported axiom sets contain only propext, Classical.choice and Quot.sound or subsets; no sorryAx in the accepted output.

The exact public archive [manuscript](https://github.com/ilakkmanoharan/ilak-conjectures/blob/79dbffc54037bd3e923e8f1903c5eec597266efc/research/CSAD-18/extension-R3-H3/manuscript.md), [compiler and axiom log](https://github.com/ilakkmanoharan/ilak-conjectures/blob/79dbffc54037bd3e923e8f1903c5eec597266efc/research/CSAD-18/extension-R3-H3/evidence/lean-final-20261230.log), [WheelHelpers.lean](https://github.com/ilakkmanoharan/ilak-conjectures/blob/79dbffc54037bd3e923e8f1903c5eec597266efc/research/CSAD-18/extension-R3-H3/lean/WheelHelpers.lean), [WheelCycle.lean](https://github.com/ilakkmanoharan/ilak-conjectures/blob/79dbffc54037bd3e923e8f1903c5eec597266efc/research/CSAD-18/extension-R3-H3/lean/WheelCycle.lean), and historical [DistinctCorrection.lean](https://github.com/ilakkmanoharan/ilak-conjectures/blob/85b8c08fc3931ded4a7fb5e8d8e51827eb5a0253/research/CSAD-18/lean/DistinctCorrection.lean) preserve the checked evidence. In an isolated directory copy those three Lean source files, then run:

```sh
lean -o DistinctCorrection.olean DistinctCorrection.lean
lean -o WheelHelpers.olean WheelHelpers.lean
LEAN_PATH=. lean WheelCycle.lean
```

The six Python regressions are reported replayed. The original period scan and 47,632,364 candidate-minimum replay are historical exact-integer computation, not rerun by this editorial audit and not certified by the Lean kernel. The analytic cap is checked under the stated hypotheses; the finite exclusion conclusion uses the separate computational replay. Neither the unbounded arithmetic escape/drift and repeat exclusion nor general Collatz descent follows. No exact eligible registered upstream target, official receipt, peer review, or independent novelty is established.

Next: independently review the source and complete a reproducible enumeration certificate, and study near-resonant powers for larger periods. This proposed consolidated v0.2 is an editorial replacement candidate for the existing paper, not a new record or companion. Retain the original v0.1 plus dated verification addendum, the original component and parent review history, and public archive PR #97. Do not deposit separately or revise a live component without owner review.

## References and disclosure

[1] J. Simons and B. de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1-problem*, Acta Arithmetica 117(1), 51–70 (2005). DOI: [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3). Bibliographic record checked at the journal publisher; this paper is background, not a claim that its results are reproduced here.

[2] I. Manoharan, CSAD-18, original verified restricted source and historical axiom audit, public review archive [ilak-conjectures #83](https://github.com/ilakkmanoharan/ilak-conjectures/pull/83), 28 December 2026.

[3] C. Hercher, *There are no Collatz-m-Cycles with m <= 91*, arXiv:2201.00406v3 (2023). [Version record](https://arxiv.org/abs/2201.00406v3).

[4] V. Angeltveit, *An improved algorithm for checking the Collatz conjecture for all n < 2^N*, arXiv:2602.10466v1 (2026). DOI: [10.48550/arXiv.2602.10466](https://doi.org/10.48550/arXiv.2602.10466).

Prepared under Ilakkuvaselvi Manoharan's direction with substantial AI assistance in derivation, programming, mathematical review and writing. The present consolidated text is an AI-assisted editorial proposal based on public original source and the dated verification addendum; manuscript-specific human-conducted research and author review are not independently established. Author and independent scholarly review pending. Intended license CC BY 4.0; no DOI, publication acceptance, official submission or merge claimed.
