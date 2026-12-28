# CSBAD-05: Information Preservation Under Disintegration
Author: Ilakkuvaselvi Manoharan, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD-05 | Version: 1.0 | Date: 2026-12-27
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
Exact recovery and collision obstruction. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
Physically persistent constituents need not preserve their original organization. Recovery can be modeled as inversion of an encoding or coarse-graining map, without assuming personal identity survives.

## Research questions, definitions and assumptions
Let encode:S→O and decode:O→S. Exact universal recovery is the hypothesis decode(encode(s))=s for all s.

## Reductions, lemmas and proofs
R05.1: Exact recovery entails injectivity of encode. If encode(x)=encode(y), apply decode to both sides and use the two left-inverse identities to get x=y. R05.2: For distinct x,y with equal encodings the existence of any exact universal decoder contradicts R05.1.

## Counterexamples and limitations
Any mapping of three distinct states into two observation values has a collision; finite exhaustive checks cover 8 encoders and 9 decoders. Global preservation of underlying matter or quantum information is different from recoverability by a particular observer.

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/CSBAD05.lean in the research packet. Run lean lean/CSBAD05.lean from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: 72; this tests the model within a finite domain and is not a universal proof.
'CSBAD05.recovery_injective' does not depend on any axioms

'CSBAD05.collision_no_recovery' does not depend on any axioms

## Open hypothesis and next research objective
H05-A: Specify a coarse-graining, noise model and distortion metric for an open physical system; bound the best attainable reconstruction error. Do not interpret an abstract decoder as restoration of consciousness.

## References
OpenStax Biology, Biogeochemical Cycles, https://openstax.org/books/biology/pages/46-3-biogeochemical-cycles ; NASA, Black Holes, https://science.nasa.gov/universe/black-holes/

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
