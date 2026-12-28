# CSBAD-03: Distributed Clocks and Spacetime Geometry
Author: Ilakkuvaselvi Manoharan, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD-03 | Version: 1.0 | Date: 2026-12-27
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
Positive causal ticks and clock comparison. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
General relativity predicts position-dependent elapsed proper time. For a supported stationary clock in a Schwarzschild exterior, dτ/dt=sqrt(1-r_s/r), r>r_s. A software clock model is not evidence for a physical simulation or computational lag.

## Research questions, definitions and assumptions
Let a,b:Nat→Nat be nonnegative discrete tick increments. Define C_a(0)=0 and C_a(n+1)=C_a(n)+a(n).

## Reductions, lemmas and proofs
R03.1: If a(n)>0 at every n, then C_a(n+1)>C_a(n), by addition of a positive natural. R03.2: If a(n)≤b(n) for all n, then C_a(n)≤C_b(n) for all n. Induct on n: zero is equal; use the induction hypothesis and the pointwise inequality with monotonicity of addition.

## Counterexamples and limitations
Zero increments violate strict step ordering. Matching a single time-rate curve does not identify a metric or a causal continuum; different schedules can yield the same terminal total.

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/CSBAD03.lean in the research packet. Run lean lean/CSBAD03.lean from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: 216; this tests the model within a finite domain and is not a universal proof.
'CSBAD03.clock_step_strict' depends on axioms: [propext, Quot.sound]

'CSBAD03.clock_comparison' does not depend on any axioms

## Open hypothesis and next research objective
H03-A: Construct a locally determined causal event graph and a refinement sequence whose independent clock ratios, redshift and causal observables converge to those of a specified relativistic metric. Prove convergence without encoding the desired observables as inputs.

## References
NASA, What Happens When Something Gets Too Close to a Black Hole?, https://science.nasa.gov/universe/black-holes/what-happens-when-something-gets-too-close-to-a-black-hole/

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
