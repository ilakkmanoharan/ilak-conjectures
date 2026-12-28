# CSBAD-01: Biological Agent Liveness
Author: Ilakkuvaselvi Manoharan, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD-01 | Version: 1.0 | Date: 2026-12-27
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
Observation ambiguity and decoder sufficiency. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
Living systems require sustained metabolic and circulatory organization. A distributed-system heartbeat is an analogy for partial observation, not evidence of an external registration service. Model viability by a binary label and observations by arbitrary functions.

## Research questions, definitions and assumptions
Given states S, observations O, observe:S→O, and live:S→Bool, ask when a monitor can exactly classify viability.

## Reductions, lemmas and proofs
R01.1: If two states x,y have equal observations but different viability labels, no function classify:O→Bool agrees with live at all states. Proof: equality of observations implies equality of classifier outputs by congruence; exact classification then gives equal labels, contradiction. R01.2: If a decoder recovers each state from its observation, define classify(o)=live(decode(o)); the left-inverse identity proves correctness.

## Counterexamples and limitations
Distinct states with the same single heartbeat observation can be assigned opposite viability labels in the abstract model. This is a countermodel to universal exact classification from an arbitrary observation, not a medical diagnostic protocol.

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/CSBAD01.lean in the research packet. Run lean lean/CSBAD01.lean from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: 16; this tests the model within a finite domain and is not a universal proof.
'CSBAD01.liveness_collision' does not depend on any axioms

'CSBAD01.liveness_decoder' does not depend on any axioms

## Open hypothesis and next research objective
H01-A: For an experimentally specified physiological state space, a multimodal observation map with explicit time windows could provide rigorously bounded classification error. State distribution, noise and clinical definitions must be specified. A separate empirical validation is required.

## References
OpenStax Biology, Biogeochemical Cycles, https://openstax.org/books/biology/pages/46-3-biogeochemical-cycles

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
