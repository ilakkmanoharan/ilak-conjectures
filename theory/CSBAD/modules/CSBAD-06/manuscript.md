# CSBAD-06: Quantum Barrier Traversal
Author: Ilakkuvaselvi Manoharan, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD-06 | Version: 1.0 | Date: 2026-12-27
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
A discrete attenuation surrogate. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
Electrons can tunnel through classically forbidden barriers. A thick, one-dimensional rectangular barrier has approximate transmission proportional to exp(-2L sqrt(2m(V-E))/hbar) for V>E. This is a restricted single-particle approximation, not a macroscopic phasing model.

## Research questions, definitions and assumptions
Construct an intentionally simplified surrogate: a positive integer layer factor b≥1, thickness n, denominator D(n)=b^n, and qualitative transmission proxy 1/D(n).

## Reductions, lemmas and proofs
R06.1: For b≥1, b^n≤b^(n+1), using b^(n+1)=b^n*b and multiplication monotonicity. R06.2: For d>0 and b≥2, d<d*b because d*b≥2d>d. The reciprocal proxy therefore cannot increase and strictly decreases for b≥2 (the checked Lean claims are the denominator inequalities only).

## Counterexamples and limitations
If b=1 transmission surrogate is constant; strict decrease cannot be concluded. Neither this surrogate nor the single-particle formula directly models interacting macroscopic solids.

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/CSBAD06.lean in the research packet. Run lean lean/CSBAD06.lean from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: 63; this tests the model within a finite domain and is not a universal proof.
'CSBAD06.denominator_step' depends on axioms: [propext]

'CSBAD06.denominator_strict' depends on axioms: [propext, Quot.sound]

## Open hypothesis and next research objective
H06-A: Compare the surrogate, exact barrier scattering and multi-channel models over a specified parameter regime, derive a quantitative approximation error and distinguish experimental predictions from the surrogate. No known technology enables intact humans or solids to phase through walls.

## References
US DOE, DOE Explains...Electrons, https://www.energy.gov/science/doe-explainselectrons ; IceCube, Neutrino Blazar FAQ, https://icecube.wisc.edu/news/neutrino-blazar-faq/

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
