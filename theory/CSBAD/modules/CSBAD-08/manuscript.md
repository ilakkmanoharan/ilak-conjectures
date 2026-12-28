# CSBAD-08: Internal Language Generation
Author: Ilakkuvaselvi Manoharan, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD-08 | Version: 1.0 | Date: 2026-12-27
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
Gated outputs and non-identifiability. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
Inner speech is an internally experienced linguistic representation; research implicates production, perception and monitoring systems, and the mechanisms vary. An abstract gated output illustrates why an absent external utterance need not imply a unique internal state.

## Research questions, definitions and assumptions
Define output(gate,latent):Option Nat as some(latent) when gate is true, and none otherwise. Latent symbols are abstract labels, not a brain model.

## Reductions, lemmas and proofs
R08.1: For any x,y, output(false,x)=output(false,y)=none, by definition. R08.2: If output(true,x)=output(true,y), then some(x)=some(y); constructor injectivity gives x=y.

## Counterexamples and limitations
Closing the gate conflates x=0 and y=1. Silence gives no unique internal latent in this model. The model does not show that an external speaker, agent or server causes a person's inner voice.

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/CSBAD08.lean in the research packet. Run lean lean/CSBAD08.lean from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: 144; this tests the model within a finite domain and is not a universal proof.
'CSBAD08.silent_latents_collide' does not depend on any axioms

'CSBAD08.active_output_injective' depends on axioms: [propext]

## Open hypothesis and next research objective
H08-A: Connect latent speech representations to independently collected neural and behavioral measurements, test gated-output predictions against plausible competing models and characterize uncertainty.

## References
Alderson-Day and Fernyhough, Inner Speech: Development, Cognitive Functions, Phenomenology, and Neurobiology, https://pmc.ncbi.nlm.nih.gov/articles/PMC4538954/ ; Perrone-Bertolotti et al., What is that little voice inside my head?, https://pubmed.ncbi.nlm.nih.gov/24412278/

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
