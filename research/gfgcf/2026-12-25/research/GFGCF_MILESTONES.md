# GFGCF milestone tracker (2026-12-24 CT)

Parent: FractalDynamicsAtlas M3, issue #39. Stacked on corrected catalogue PR #25.

- [x] GFG-01/02/03/04: general mathematical SCC, reverse reachability, rank and residue abstraction.
- [x] GFG-05/06: conditional contraction / exact path-lifting implementation.
- [x] GFG-07/07B: arithmetic rigidity and separation proofs plus 60 exact premise certificates.
- [x] GFG-08/09: first-level obstruction and bounded cycle census.
- [x] GFG-10D: density decay for all 60 via finite exact fractional moment upper bounds.
- [x] GFG-10Q: finite-window survivor count at logarithmically growing horizons (ordinary proof; not kernel-verified).
- [x] GFG-10H: no globally uniform finite descent horizon (all 60).
- [x] GFG-10B: direct bounded descent/entry audit of 1..100000 per map (max 9842).
- [x] GFG-10 reproducibility: 20 Python tests passed.
- [x] GFG-11A: Lean CI initial kernel check passed (run 51734098349, commit 5640291); 5 named core theorems and 60 generated premise declarations, only standard Lean axioms.
- [x] GFG-11B: extended finite-cutoff equivalence, direct factor cancellation and explicit graph-rank soundness; CI run 51734475782 at commit 76a86ef passed; 69 printed declarations (9 core, 60 finite premise checks), only standard Lean axioms.
- [ ] GFG-11 extension: formalize CRT path lifting, finite-state conditional distributions and moment density theorem.
- [ ] GFG-10P: exclude every individual never-descending non-target positive integer; universal least-survivor divergence OPEN.
- [ ] GFG-12: independent review; universal target entry OPEN.

Status: ordinary proofs, exact finite certificate verification, finite observations, and conditional reductions. Do not merge as a solved conjecture.

## GFG-10P follow-up

- [x] GFG-10P-A: direct 1,000,000-seed cutoff per map; zero unresolved, max first discharge 9,842.
- [x] GFG-10P-B: all 60 mixed-cycle and infinite-expansion certificates; 23 also require infinite contraction in any nonrepeating survivor.
- [x] GFG-10P-C: exact finite period bounds (histograms, distinct-state rank packing); ordinary Collatz >=7,667 ordinary steps; deleted cells d=9,10 >50,000 steps.
- [x] GFG-10P-D: pointwise logarithmic pressure bound and exact residue-packed necessary inequality for distinct-state survivors (ordinary proof).
- [x] GFG-10P-L: nine Lean kernel-checked exact product and cycle minimum lemmas; CI run 51736911306 passed on code commit 77b5531. Only standard Lean axioms. Reproducibility replay and 28 regression tests also passed.
- [ ] GFG-10P-R: eliminate remaining competing mixed cycles and near-critical/positive-pressure realized aperiodic survivors; OPEN.

## GFG-10P-R follow-up (2026-12-25 CT)

- [x] R1: exact high-pressure finite-window counts, improved fractional-moment certificates for 60 maps.
- [x] R2/R3: sliding-window pressure budget and superlinear magnitude/quantile obstruction; uniform exponent 1000/997; Collatz shortcut 1000/951 (ordinary mathematical proofs).
- [x] R4/R5: exclude regular polynomial pressure below the map exponent, prove mandatory polynomial draw-up; six independent regression tests.
- [x] R-Lean: seven generic additive telescoping / budget / count bridge lemmas passed proof job 51738938590; real analysis not kernel-formalized.
- [x] R6: first-N orbit sparsity, summable reciprocals and convergent affine correction for every injective orbit (ordinary proof; exact rational exponents).
- [ ] R7: exclude all realizable supercritical survivors satisfying P_k -> infinity and superlinear maxima; unrestricted mixed-cycle exclusion separately OPEN.

## GFG-10P-R7 follow-up (2026-12-25 CT)
- [x] R7-A exact square-admissibility and denominator/pressure theorem.
- [x] R7-B finite repeated displacement and linear/square-root/logarithmic fixed-template defect lower bounds.
- [x] R7-C improved recurrent orbit compression, all 60 exact exponents and quantitative normalized correction tail.
- [x] Exact 154,019-motif audit, 149,987 rational rate checks, 120,484 additional repetition-modulus checks (longer motifs sampled).
- [ ] R7-D/E general irregular supercritical arithmetic survivor exclusion; unrestricted cycles OPEN.
- [ ] R7-F full analytical/CRT Lean formalization, independent reconstruction and research review.

The R7 results are partial; see GFG10PR7.md and CI receipts.

- [x] R7 supporting seven Lean declarations: proof job 159965262005 in CI run 51745243082 passed at fc3bf57ee5f2448c0ec13a49c5fc0ecd8ee70518; standard axioms only. Initial run failed at cap-sum proof and was corrected.


## GFG-10P-R7-D5E-R — 25 December 2026

- [x] Arithmetic window order and endpoint correction; conditional polynomial cycle-minimum bound.
- [x] Pointwise record-gap packing inequality; restricted exclusion for gaps o(B^s).
- [x] Exact 10-billion Collatz coefficient-to-descent transfer; periods 1–301,993 excluded under the replayed cutoff.
- [x] Exact two-slope map period sieve: 2,992,588 of 3,000,000 combinations excluded.
- [x] Five supporting Lean declarations checked in canonical CI: https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51828036652 .
- [ ] Unrestricted near-neutrality and large-gap exclusion remain open.
- [ ] Full analytical Lean formalization and universal competing cycles remain open.

Source: https://github.com/ilakkmanoharan/FractalDynamicsAtlas/pull/40 ; mirror: `research/gfg-r7d-20261225/research/GFG10PR7D5ER.md`.
