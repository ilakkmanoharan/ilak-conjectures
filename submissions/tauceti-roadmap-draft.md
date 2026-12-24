# Draft for human review — finite residue-affine dynamics and synchronized entry

**Not submitted upstream.** Tau Ceti Roadmap is human-curated; the human author must carefully read/review the scope and confirm it before posting. AI assistance: ChatGPT GPT-6.2 drafted the proposal and mathematical specification. Source: the new [atlas paper](../research/fractal-atlas-phase2/paper.md) and [Lean source](../research/fractal-atlas-phase2/FractalDynamicsAtlas.lean). Existing Collatz-specific PR #6534 was closed; this proposal is general and finite, not a resubmission of that PR.

## Scope

Reusable finite dynamics on natural-number states and finite products, exact integer affine composition for any prescribed valid finite branch word, conditional descent from a natural rank. No conjecture that all Collatz or variant orbits enter a specified cycle; no geometric physics claims.

## Proposed implementation milestones

1. Use Mathlib Function.iterate rather than redefine if the existing APIs suffice. Verify composition and forward-invariant predicates; identify existing equivalents and omit duplicates.
2. Finite indexed entry lemma for a family of functions with forward-invariant targets and per-coordinate hitting hypotheses. Return one common natural time. Extend to finite types only after verifying existing Mathlib lemmas.
3. Well-founded rank entry lemma: for every non-target state there is a finite iterate hitting the target or strictly decreasing a natural-valued rank. Use strong induction; formalize abstract rank and natural specialization, with domain invariance explicit.
4. Exact affine arithmetic recurrence over integers: from D·y=A·x+B and m·z=a·y+c infer (mD)·z=(aA)·x+(aB+cD). Establish finite word recurrence and arithmetic cutoff when A<D; no unsupported division or nonunit bijection.
5. Only after checked interfaces, define finite residue-lift cylinders with m lifts; distinguish units and nonunits. Certify finite interval membership and exclude a specified finite target.

Acceptance: no new axioms or sorry in completed theorems; pinned Mathlib checks; no duplication of existing APIs; explicit conventions and proof obligations. This is a staged proposal only. Survey existing TauCeti ArithmeticDynamics and Mathlib iterate statements and revise the scope with human input before an upstream PR.
