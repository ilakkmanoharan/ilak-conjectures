# CSBAD-04: Black Hole Information Boundaries
Author: Ilakkuvaselvi Manoharan, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD-04 | Version: 1.0 | Date: 2026-12-27
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
Forward-closed directed regions. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
Event horizons are causal boundaries in relativity. A directed reachability model isolates a logical feature of no escape. It does not establish horizon formation, quantum information loss, or a universal garbage collector.

## Research questions, definitions and assumptions
Let edge:S→S→Prop be a directed relation and inside:S→Prop. Paths consist of zero or more directed steps. Assume every edge from an inside state ends inside.

## Reductions, lemmas and proofs
R04.1: Every path starting inside terminates inside. Proof by path induction: the empty path has the same endpoint; for an appended edge, apply the closure premise to the induction hypothesis. R04.2: If x is inside and y outside, a path from x to y contradicts R04.1. Hence no path exists.

## Counterexamples and limitations
An edge from inside directly to outside falsifies the closure premise; deleting or adding such an edge changes reachability. Absence of an outgoing path to an observer is not deletion of information.

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/CSBAD04.lean in the research packet. Run lean lean/CSBAD04.lean from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: 2688; this tests the model within a finite domain and is not a universal proof.
'CSBAD04.region_closed' does not depend on any axioms

'CSBAD04.no_escape' does not depend on any axioms

## Open hypothesis and next research objective
H04-A: Derive an appropriate forward-closed causal region from a convergent discretization of a known spacetime and show convergence of its boundary to the relevant continuum horizon; separately investigate information accessibility in quantum models.

## References
NASA, Black Holes, https://science.nasa.gov/universe/black-holes/ ; NASA, Shedding Light on Black Holes, https://science.nasa.gov/science-research/astrophysics/shedding-light-on-black-holes/

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
