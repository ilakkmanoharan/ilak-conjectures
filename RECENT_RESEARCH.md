# Recent research manuscripts (open PRs)

Snapshot 25 December 2026. PR-head commit links below are immutable. The PR bodies contain reported CI and publication receipts; review those separately. A manuscript, draft, repository PDF, DOI and accepted publication are different evidence states. Some branches are stacked and contain earlier drafts; they are listed once within each PR to preserve its actual contents. No new proof or publication acceptance is asserted.

## December 30, 2026 — P versus NP / SAT selector-cache review candidate

**Sharp Cache Cardinalities for Three Exhaustive Selector Contracts** — [ComputationalComplexityLab review PR #1](https://github.com/ilakkmanoharan/ComputationalComplexityLab/pull/1), exact source head `050675dd1e62e603afcd0ff4909e60b84f060938`, non-draft/open at observation. [Manuscript](https://github.com/ilakkmanoharan/ComputationalComplexityLab/blob/050675dd1e62e603afcd0ff4909e60b84f060938/research/handoff/2026-12-30-selector-cache-contracts/manuscript.md) · [PDF](https://github.com/ilakkmanoharan/ComputationalComplexityLab/blob/050675dd1e62e603afcd0ff4909e60b84f060938/research/handoff/2026-12-30-selector-cache-contracts/manuscript.pdf) · [finite replay](https://github.com/ilakkmanoharan/ComputationalComplexityLab/blob/050675dd1e62e603afcd0ff4909e60b84f060938/research/handoff/2026-12-30-selector-cache-contracts/replay.py) · [evidence](https://github.com/ilakkmanoharan/ComputationalComplexityLab/blob/050675dd1e62e603afcd0ff4909e60b84f060938/research/handoff/2026-12-30-selector-cache-contracts/evidence.json) · [review checklist](https://github.com/ilakkmanoharan/ComputationalComplexityLab/blob/050675dd1e62e603afcd0ff4909e60b84f060938/research/handoff/2026-12-30-selector-cache-contracts/REVIEW.md).

Source contributions: merged CSLib Frontier [#17580](https://github.com/cslib-community/cslib-frontier/pull/17580) and [#17643](https://github.com/cslib-community/cslib-frontier/pull/17643). The new note gives analytic sharp cache sizes 2^n, 2^(n+1)-1 and 3^n under complete-only, all-state existential, and all-state universal closure contracts respectively. The finite replay n=0,...,7 verified 3,280 partial states and 255 complete assignments; it was rerun and matched the public evidence JSON. The new claims are not Lean-verified, not general arbitrary SAT complexity bounds, and not a proof of P versus NP. Independent mathematical/novelty review and author accountability pending. No external submission, DOI, publication, or acceptance for this new paper recorded. Historical CSLib source merges are not new submissions. This is a post-snapshot cross-reference, not an increment of the historical inventory counts.

## yangmills

### [PR #6: Research draft: Yang–Mills Wilson physical-scale block certificates](https://github.com/ilakkmanoharan/ilak-conjectures/pull/6)

- Pinned head: [`11384ff2ea52`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3) — 67 paths not present on the audited main branch.
- [YM-53B.6f–j / YM-54–55 — action-budget refinement, physical coarse transfer and time-axis reconstruction](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/ActionBudgetCoarseTransfer.md) — research manuscript/source.
- [YM-53B.6 — collar-prediction obstruction and a coarse/fine defect bridge](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/CollarRemoval.md) — research manuscript/source.
- [YM-52B.3 / YM-53B.3 — interacting Wilson localization, finite connected certificates](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/ConnectedWilson.md) — research manuscript/source.
- [YM-53B.5 — exact chart-label interaction tails, collar screening, and collective holonomy sectors](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/ExactChartLabelRG.md) — research manuscript/source.
- [YM-52B / YM-53B — conditional-channel localization of the Wilson transfer](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/LocalizedTransfer.md) — research manuscript/source.
- [YM-53B.7 — microscopic sector decomposition, holonomy obstruction certificates and Wilson twist histories](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/MicroscopicCollectiveGap.md) — research manuscript/source.
- [Midpoint free energy of global center transport on the Wilson lattice: an endpoint obstruction and localized conditional criterion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/MidpointWilsonObstruction.md) — research manuscript/source.
- [YM-52B/53B: an exact decimation bound and the weak-coupling renormalization gate](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/MultiscaleWilsonBounds.md) — research manuscript/source.
- [Physical-scale Wilson blocks: separator histories and recursive centered-correlation certificates](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/PhysicalScaleBlocks.md) — research manuscript/source.
- [YM-53B.7d — uniform Wilson plaquette energy, fixed-frame obstruction and tree-aligned twist](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/SectorTwistAudit.md) — research manuscript/source.
- [YM-53B.7d-H2 — signed-action midpoint free energy, spread twists, and an exact congestion obstruction](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/SignedTransportCongestion.md) — research manuscript/source.
- [YM-53B.4 — weak-coupling chart control, square-summable leakage, and the coarse-sector gate](https://github.com/ilakkmanoharan/ilak-conjectures/blob/11384ff2ea52a3b7ab97d60ecef6d2cb28bfeec3/research/yang-mills-wilson-2026-12-24/WeakCouplingChartRG.md) — research manuscript/source.

## gfg and record growth

### [PR #7: Research draft: arithmetic exceptional-set exclusion and coprime-six record-growth criterion](https://github.com/ilakkmanoharan/ilak-conjectures/pull/7)

- Pinned head: [`199285d411e4`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/199285d411e49d91133316e2ff4138c673832c83) — 11 paths not present on the audited main branch.
- [Arithmetic exceptional-set exclusion: coprime-six correction certificates and record-growth reductions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/199285d411e49d91133316e2ff4138c673832c83/research/arithmetic-exceptional-exclusion/paper.md) — research manuscript/source.

### [PR #8: FDA-C2-R: entropy record-growth bound and smooth logarithmic parity-profile exclusion](https://github.com/ilakkmanoharan/ilak-conjectures/pull/8)

- Pinned head: [`6cb37bda9025`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/6cb37bda9025ff5cb932d63cac149bded7d32a44) — 16 paths not present on the audited main branch.
- [Arithmetic exceptional-set exclusion: coprime-six correction certificates and record-growth reductions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6cb37bda9025ff5cb932d63cac149bded7d32a44/research/arithmetic-exceptional-exclusion/paper.md) — research manuscript/source.
- [Dyadic orbit compression and exclusion of smooth logarithmic Collatz parity profiles](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6cb37bda9025ff5cb932d63cac149bded7d32a44/research/record-growth-exclusion/paper.md) — research manuscript/source.

### [PR #9: FDA-C2-R Phase V: irregular parity profiles and entropy-gap exclusions](https://github.com/ilakkmanoharan/ilak-conjectures/pull/9)

- Pinned head: [`3619edeb3bd3`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/3619edeb3bd30f910842b9c9b71499147bcbd15d) — 21 paths not present on the audited main branch.
- [Arithmetic exceptional-set exclusion: coprime-six correction certificates and record-growth reductions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/3619edeb3bd30f910842b9c9b71499147bcbd15d/research/arithmetic-exceptional-exclusion/paper.md) — research manuscript/source.
- [Dyadic orbit compression and exclusion of smooth logarithmic Collatz parity profiles](https://github.com/ilakkmanoharan/ilak-conjectures/blob/3619edeb3bd30f910842b9c9b71499147bcbd15d/research/record-growth-exclusion/paper.md) — research manuscript/source.
- [Irregular parity profiles: Hamming obstruction and entropy gaps for Collatz record growth](https://github.com/ilakkmanoharan/ilak-conjectures/blob/3619edeb3bd30f910842b9c9b71499147bcbd15d/research/record-growth-irregular/paper.md) — research manuscript/source.

### [PR #10: FDA-C2-R Phase VI: arithmetic mismatch, sliding-strip entropy and growth ceilings](https://github.com/ilakkmanoharan/ilak-conjectures/pull/10)

- Pinned head: [`ff8dc5c2747e`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59) — 124 paths not present on the audited main branch.
- [Arithmetic exceptional-set exclusion: coprime-six correction certificates and record-growth reductions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/arithmetic-exceptional-exclusion/paper.md) — research manuscript/source.
- [Dyadic orbit compression and exclusion of smooth logarithmic Collatz parity profiles](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-exclusion/paper.md) — research manuscript/source.
- [Irregular parity profiles: Hamming obstruction and entropy gaps for Collatz record growth](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-irregular/paper.md) — research manuscript/source.
- [Arithmetic mismatch counts, sliding-strip entropy, and growth ceilings for positive Collatz orbits](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/paper.md) — research manuscript/source.
- [Arithmetic lift propagation: suffix synchronization, contraction-budget residue covers, and exact depth-nine exhaustion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase10/paper.md) — research manuscript/source.
- [Arithmetic contraction-budget discharge via dominant prefix splices](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase11/paper.md) — research manuscript/source.
- [Dominant splice completeness: binary lift ranks, canonical endpoint profiles, and the ten-lift exhaustion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase12/paper.md) — research manuscript/source.
- [FDA-C2-R-LP-B-S1: Lexicographic dominant splices and sparse-tail obstructions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase13/paper.md) — research manuscript/source.
- [Signed mismatch budgets, certified transfer spectra, smooth escape profiles and odd-run cycle screening](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase7/paper.md) — research manuscript/source.
- [Coefficient-survival rays, the integer-lift obstruction, and the arithmetic regularity gap](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase8/paper.md) — research manuscript/source.
- [Arithmetic lift exclusion: finite lift-budget certificates and gain-occupation obstructions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/ff8dc5c2747e3f7d45ad39236d07c9a28f915b59/research/record-growth-sliding/phase9/paper.md) — research manuscript/source.

### [PR #11: GFGCF: complete research snapshot, pointwise pressure and orbit-sparsity reductions](https://github.com/ilakkmanoharan/ilak-conjectures/pull/11)

- Pinned head: [`efff173e2a3f`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/efff173e2a3f540f4db22befa54ee066e60a363a) — 192 paths not present on the audited main branch.
- [GFG-10P-R — Arithmetic-compatible critical pressure exclusion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR.md) — research manuscript/source.
- [Arithmetic-compatible supercritical pressure: repeating cylinders, template defects, and recurrent orbit compression](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR7.md) — research manuscript/source.
- [Arithmetic-compatible multiscale overlap: centered cylinders and adaptive pressure–modulus stopping](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR7D.md) — research manuscript/source.
- [GFG-10P-R7-D5: Depth-normalized adaptive pressure packing and local residence time](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR7D5.md) — research manuscript/source.
- [GFG-10P-R7-D5E: Uniform orbit compression and near-neutral cycle pressure](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR7D5E.md) — research manuscript/source.
- [GFG-10P-R7-D5E-R: Arithmetic pressure separation, coefficient-to-descent transfer, and pointwise record packing](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR7D5ER.md) — research manuscript/source.
- [Arithmetic record excursions and exact near-neutral cycle lattice strips (GFG-10P-R7-D5E-R-F/G)](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfg-r7d-20261225/research/GFG10PR7D5ERFG.md) — research manuscript/source.
- [Joint Congruence Certificates, Nonmatching Packing and One-Sided Cycle Confinement](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf-s7lma-20261225/GFG10PR7S7LMA.md) — research manuscript/source.
- [Synchronized Image Capacity, Weighted Arithmetic Packing and Single-Expansion Cycle Exclusion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf-s7lmah-20261225/GFG10PR7S7LMAH.md) — research manuscript/source.
- [Critical Pressure Exclusion, Superlinear Escape, and Orbit Sparsity in Residue-Affine Dynamics](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-critical-pressure-and-orbit-sparsity/manuscript.md) — research manuscript/source.
- [Arithmetic-Compatible Fractional Moments and Finite Survivor Counts](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-fractional-moments-survivor-counts/manuscript.md) — research manuscript/source.
- [Generalized Functional Graph Convergence: Graph Reductions and Arithmetic Itinerary Rigidity](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-functional-graph-arithmetic-framework/manuscript.md) — research manuscript/source.
- [Pointwise Pressure Bounds and Exact Competing-Cycle Exclusions in Residue-Affine Maps](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-pointwise-cycle-exclusions/manuscript.md) — research manuscript/source.
- [GFG-10P-R7-S7: Arithmetic lifting, symbolic entropy and the positive-seed obstruction](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-s7-lift-staircase/GFG10PR7S7.md) — research manuscript/source.
- [Mixed-Radix Lifting and Pointwise Obstruction Certificates for Collatz-Type Dynamics](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-s7l-mixed-radix/GFG10PR7S7L.md) — research manuscript/source.
- [Exponential Slope Separation and the Matching-Factor Barrier](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-s7lm-matching-barrier/GFG10PR7S7LM.md) — research manuscript/source.
- [GFG-10P-R7-S — Arithmetic separation, repetition and symbolic complexity](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-symbolic-separation/GFG10PR7S.md) — research manuscript/source.
- [GFG-10: exact arithmetic-compatible survivor-density decay and descent audit](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/research/GFG10.md) — research manuscript/source.
- [GFG-10P — Pointwise arithmetic survivor exclusion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/research/GFG10P.md) — research manuscript/source.
- [GFG-10P-R — Arithmetic-compatible critical pressure exclusion](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/research/GFG10PR.md) — research manuscript/source.
- [Arithmetic-compatible supercritical pressure: repeating cylinders, template defects, and recurrent orbit compression](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/research/GFG10PR7.md) — research manuscript/source.
- [Generalized Functional Graph Convergence Framework (GFGCF)](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/research/GFGCF.md) — research manuscript/source.
- [GFG10PR7S7LMA_Joint_Congruence_Certificates.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf-s7lma-20261225/GFG10PR7S7LMA_Joint_Congruence_Certificates.pdf) — repository PDF.
- [GFG10PR7S7LMAH_Synchronized_Image_Capacity.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf-s7lmah-20261225/GFG10PR7S7LMAH_Synchronized_Image_Capacity.pdf) — repository PDF.
- [paper.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-critical-pressure-and-orbit-sparsity/paper.pdf) — repository PDF.
- [paper.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-fractional-moments-survivor-counts/paper.pdf) — repository PDF.
- [paper.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-functional-graph-arithmetic-framework/paper.pdf) — repository PDF.
- [paper.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/publication/gfgcf-pointwise-cycle-exclusions/paper.pdf) — repository PDF.
- [paper.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-s7-lift-staircase/publication/gfgcf-lift-staircase-symbolic-entropy/paper.pdf) — repository PDF.
- [GFG10PR7S7L_Mixed_Radix_Pointwise_Obstructions.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-s7l-mixed-radix/GFG10PR7S7L_Mixed_Radix_Pointwise_Obstructions.pdf) — repository PDF.
- [GFG10PR7S7LM_Matching_Factor_Barrier.pdf](https://github.com/ilakkmanoharan/ilak-conjectures/blob/efff173e2a3f540f4db22befa54ee066e60a363a/research/gfgcf/2026-12-25/r7-s7lm-matching-barrier/GFG10PR7S7LM_Matching_Factor_Barrier.pdf) — repository PDF.

Recorded publication links (as cited by PR author; live indexing/acceptance not rechecked here):

- https://sci-layer.vercel.app/articles/gfgcf-supercritical-pressure-repetition-and-sparsity
- https://sci-layer.vercel.app/articles/gfgcf-mixed-radix-pointwise-obstructions
- https://ccchallenge.org/#Manoharan2026-12-25b
- https://sci-layer.vercel.app/articles/gfgcf-exponential-slope-matching-barrier
- https://ccchallenge.org/#Manoharan2026-12-25c
- https://ccchallenge.org/#Manoharan2026-12-25d
- https://doi.org/10.5281/zenodo.25637870
- https://doi.org/10.5281/zenodo.25638564
- https://ccchallenge.org/#Manoharan2026-12-25f

## spacetime

### [PR #12: RS-28 — Inhomogeneous recursive Einstein–matter convergence (research packet)](https://github.com/ilakkmanoharan/ilak-conjectures/pull/12)

- Pinned head: [`6ae6f81c2927`](https://github.com/ilakkmanoharan/ilak-conjectures/tree/6ae6f81c2927850da0b8c265d55861c7a75b13a9) — 40 paths not present on the audited main branch.
- [RS-28 — Inhomogeneous recursive Einstein–matter convergence](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs28-inhomogeneous-20261225/RS-28.md) — research manuscript/source.
- [RS-29 — Global Nonlinear Recursive Spacetime Stability Conjecture](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs28-inhomogeneous-20261225/RS-29-Global-Nonlinear-Stability.md) — research manuscript/source.
- [Phase-Renormalized Recursive Einstein–Scalar Geometry: Global Comparison, Cubic Null Resonance, and Horizon Flux](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs28-inhomogeneous-20261225/RS30_Phase_Renormalized_Einstein_Scalar.md) — research manuscript/source.
- [Recursive Einstein–Scalar Cauchy Data: Coupled Cubic Tidal Curvature, Radiation Coefficients, and Scattering Gates](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs31-coupled-radiation-20261225/RS31_Coupled_Cubic_Radiation.md) — research manuscript/source.
- [Recursive Einstein–Scalar Geometry: Constraint Analyticity, Odd-Amplitude Radiation, and Null-Infinity Limit Obstructions](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs32-nonlinear-radiation-map-20261225/RS32_Nonlinear_Radiation_Map.md) — research manuscript/source.
- [Optically Renormalized Einstein–Scalar Radiation: Uniform Radial Transport, Source Budgets, and the Global Differentiability Gate](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs33-optical-renormalization-20261225/RS33_Optical_Renormalization.md) — research manuscript/source.
- [Nonspherical Optical Transport and Frequency-Localized Gravitational Normal Forms](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs34-nonspherical-optics-20261225/RS34_Optical_Gravitational_Normal_Forms.md) — research manuscript/source.
- [Null Tidal Budgets, Soft-Frequency Estimates and Obstructions to Cubic Bondi Radiation](https://github.com/ilakkmanoharan/ilak-conjectures/blob/6ae6f81c2927850da0b8c265d55861c7a75b13a9/research/rs35-resonant-optics-20261225/RS35_Resonant_Optical_Stability.md) — research manuscript/source. · [alphaXiv](https://www.alphaxiv.org/abs/2612.null-tidal-budgets-cubic-bondi-radiation) · [Zenodo](https://zenodo.org/records/25638691) · [DOI](https://doi.org/10.5281/zenodo.25638691)

Recorded publication links (as cited by PR author; live indexing/acceptance not rechecked here):

- https://doi.org/10.5281/zenodo.25631843
- https://sci-layer.vercel.app/submissions?submitted=recursive-einstein-scalar-cauchy-data-coupled-cubic-tidal-curvature-radiation-coefficients-my321vq5
- https://doi.org/10.5281/zenodo.25633577
- https://sci-layer.vercel.app/submissions?submitted=recursive-einstein-scalar-geometry-constraint-analyticity-odd-amplitude-radiation-and-null-my34vws8

