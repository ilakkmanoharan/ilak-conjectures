# Appendix A · Lean declarations, dependencies and open premises

This appendix records the scope of formal evidence for the work in this book. The core reports use Lean 4.33.1. The Mathlib environment is relevant for the files that import it. Where a report gives a declaration-level list, **P** stands for `propext`, **C** for `Classical.choice`, **Q** for `Quot.sound`, and **∅** for the empty dependency list. The abbreviations describe transitive dependencies printed by the Lean kernel. A theorem can also take a mathematical hypothesis as an explicit argument. A conditional proof establishes the conclusion on that hypothesis. A conjecture stated as a Lean `Prop` specifies a target to prove. An exact-integer scan records a finite computation. These records support different claims.

## Classical inverse branches, refinement and first descent

| Lean file | Declaration inventory | Reported scope |
| --- | --- | --- |
| `GeometricDescent.lean` | `GeometricDescent.convergence_of_eventual_rank_descent` | For the ordinary map, eventual strict decrease of a natural-valued rank from every start above 1 implies convergence of every positive start. The decrease is a theorem argument. P, Q. [Pinned Lean file](https://github.com/ilakkmanoharan/SciLayer/blob/30ad49506e271e829aeccd7b0f6080248d192d9e/content/articles/collatz-geometric-descent-research-note/GeometricDescent.lean) |
| `BackwardCollatz.lean` | `inverseBranches`, `treeIffReaches`, `descentIffCoverage` | Exact ordinary preimages and the equivalence of reaching 1, tree membership, and universal first descent at the appropriate level. The cited paper reports dependencies within P, C, Q. |
| `BackwardCollatz.lean` | `doublingRayResidues`, `doubleDoubleRayResidues`, `oddBranchRefinesModulus`, `repeatedOddInverse`, `repeatedOddInverseValue` | Doubling and odd-inverse residue behavior, with the explicit third inverse after two doublings. Dependencies within P, C, Q in the paper's summary. |
| `BackwardCollatz.lean` | `firstFrontierWitness` | `C^567(9444732965739290427393) = 1`, ∅. |
| `ResidueDescent.lean` | `lift`, `affineLower`, `descentForcesContraction`, `descentLifts`, `classCertificateIff`, `precisionComplete`, `shortcutStandardIterate` | Affine lift and class soundness, finite precision for a known descent and its standard-time realization. Dependencies within P, C, Q. |
| `ResidueDescent.lean` | `allOdd`, `boundedSurvivor`, `firstFrontierClass`, `slowFrontierClass`, `slowFrontierFirstDescent` | Exact all-odd prefix arithmetic, bounded survivor implication, and two full progression certificates with an exact time check on the slower example. Dependencies within P, C, Q. |
| `ResidueDescent.lean` | `plateauNoDescent`, `plateauRepresentative`, `plateauSurvives` | The representative $2^{2m}-1$ survives and stays least at all depths from $2m$ through $3m$ for $m\ge1$. P, Q for each. |
| `ResidueDescent.lean` | `survivalEnvelope`, `survivalOddBudget`, `exitByOddBudget`, `cannotKeepRepresentative`, `budgetAfterOne`, `universalBudgetIffReachesOne`, `budgetExample27` | Odd-count exit test, its $11h$ bound given a known time $h$ to 1, the universal equivalence, and the exact seed-27 example. Dependencies within P, C, Q. |

Appendix D transcribes the declaration-level output for the archived backward-fractal version 4 proof files and records the proof revisions used by the CCC catalogue. [Backward-fractal preprint and verification inventory](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent) · [Pinned Lean sources and computation files](https://github.com/ilakkmanoharan/SciLayer/tree/8e68428736b1ceddc3bd9fd54695b337d886c851/content/articles/backward-collatz-fractal-descent)

## The finite fifteen-block theorem

The four shortcut blocks are `11110`, `11101`, `11011` and `10111`. The checked final statement is that `follows 15 53348784896091 = true` and that every natural start for which `follows 15` returns true is at least `53348784896091`. The affine development contains `offset_bounds`, `terminal_order`, `terminal_canonical` and `step_five_on_class`. The search development contains `powerResidue`, `digit_correct`, `excludesBelow_sound`, `cutoff_of_certificate`, `cutoff_small`, `cutoff_witness` and `combineCertificates`. Its 64 modules cover 1,024 certified subtrees, combined by `exactCertificate` into `exactMinimum`. The final theorem reports P, C, Q. The preprint links the source files, checker and generator. [Formal verification inventory](https://sci-layer.vercel.app/articles/collatz-parity-fractals-lean-15-block-minimum) · [Exact minimum source](https://github.com/ilakkmanoharan/LemmaPilot-evidence/blob/main/activity/collatz-four-blocks/CollatzFourBlocksCertificates.lean) · [Reproduction script](https://github.com/ilakkmanoharan/LemmaPilot-evidence/blob/main/activity/collatz-four-blocks/collatz_check_certificates.sh)

## Parity-word and parity-count arithmetic

| Declaration or register | Statement or verification record | Dependencies |
| --- | --- | --- |
| `CollatzPeriodicParity.block_identity` | The recurrence $d x_{j+1}=a x_j+c$ for $j<m$ gives $d^m((d-a)x_m-c)=a^m((d-a)x_0-c)$. [Exact source in PR #251049](https://github.com/lefttosolve2/open-math-agents/pull/251049) | P, Q |
| `CollatzPeriodicParity.block_divisibility` | The same recurrence and `IsCoprime (d ^ m) (a ^ m)` imply $d^m\mid (d-a)x_0-c$. [Exact source in PR #251049](https://github.com/lefttosolve2/open-math-agents/pull/251049) | P, Q |
| `CollatzAperiodicResidue.states_eq_of_close_congruent` | If $d>0$, $d\mid y-x$ and $-d<y-x<d$, then $x=y$. [Exact source in PR #251056](https://github.com/lefttosolve2/open-math-agents/pull/251056) | P, C, Q |
| `CollatzRepeatResidue.cancel_odd`, `CollatzRepeatResidue.repeat_residue` | Cancel an odd multiplier modulo $2^k$. For $u=(2h+1)-2b$ and $2^k\mid ur+c$, prove $2^k\mid un+c$ iff $2^k\mid n-r$. [Exact source and audit](https://github.com/lefttosolve2/open-math-agents/pull/251173) | P, C, Q each |
| `CollatzOrbitIntersection.convergence_from_survivors` | Universal ordinary convergence under the smaller-orbit intersection premise on the 112 remaining classes. Supporting declarations include `mixed_intersection`, `valid_sound`, `coverageQuotient`, `coverage`, `covered` and `outside_mod36_meets_smaller`. [Pinned research fork source](https://github.com/ilakkmanoharan/open-math-agents/tree/6090887bb610625a82901e3498ab79ace88a5f53/research/collatz-orbit-intersection) · [Companion record #16](https://github.com/ilakkmanoharan/LemmaPilot/pull/16) | P, Q for the final implication |
| Finite registered `OMA.solution` | For eligible $10000\le n<32768$, the even-input count in 240 ordinary steps satisfies $27\cdot240\le44E_{240}(n)$. The source records exact residue filters and kernel finite certificates. [Signed certificate](https://lefttosolve.com/c/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H1/ilakkmanoharan) · [Exact source in PR #231185](https://github.com/lefttosolve2/open-math-agents/pull/231185) | Registry acceptance and kernel finite checks, dependency list not reproduced here |
| Registry split `main` | The finite 240-step premise and the shifted tail premise give the parent hypothesis. [Merged PR #225197](https://github.com/lefttosolve2/open-math-agents/pull/225197) | Merged reduction, dependency list not reproduced here |
| Registry reductions `main` | Bounds and smaller intersections reduce to two residue-group hypotheses in PR #244188. Negative-prefix hypotheses reduce the parity target in PR #244462. The separate residue-27 reduction in PR #248096 isolates other residues and the remaining positive deficit. [PR #244188](https://github.com/lefttosolve2/open-math-agents/pull/244188) · [PR #244462](https://github.com/lefttosolve2/open-math-agents/pull/244462) · [PR #248096](https://github.com/lefttosolve2/open-math-agents/pull/248096) | P, C, Q reported for the focused #244188 and #244462 reductions. See separate #248096 checker and PR records. |
| `CollatzFrontierDelay.deficitAt19`, `allEarlyDeficitsPositive` | The affine prefix $41+2048u$ has positive deficit throughout the first 19 ordinary steps and deficit 39 at step 19. [Pinned prefix source](https://github.com/ilakkmanoharan/open-math-agents/tree/fdc0f4a42229aaf57dd741893e88bf7e0e1dc768/research/CollatzDelayedWitness) | See pinned reproduction and audit commands |
| `CollatzFrontierDelay.exactCrossing`, `delayedWitness`, `boundedDyadicWitness`, `witnessesInEveryDyadicClass`, `tailWitnessIff`, `witnessFromActualHalvings`, `witnessDoesNotTransfer`, `exampleNeverMeetsUniformHalving` | Prescribed crossing formula and unbounded delays, lifting the witness in every dyadic subclass, equivalence for the fixed shifted tail, and counterexample to transferring an early witness. [Pinned witness source](https://github.com/ilakkmanoharan/open-math-agents/tree/fdc0f4a42229aaf57dd741893e88bf7e0e1dc768/research/CollatzDelayedWitness) | See pinned reproduction and audit commands |
| `CollatzTailDensity.shortcut_prefix`, `densitySlack_pays`, `residue27_residual`, `densitySlack_hits_cutoff`, `densitySlack_iff_hits_one`, `small_tail_residual` | Converts shortcut prefixes to ordinary counts, pays any fixed debt, and proves the positive-seed equivalence of the density margin and convergence through cutoff 256. See Chapter 4 for the exact predicate. [Pinned source and audit](https://github.com/ilakkmanoharan/SciLayer/tree/4f5ebb26a080268e36b6db9452ce1a11902c4c11/content/articles/collatz-tail-density-equivalence) | P, C, Q each |
| `CollatzTailDensity.product_above_cutoff`, `small_seed_hits_one`, `residue27_q9_densitySlack` | Product inequality for all states at least 256, kernel table for $1,\ldots,255$, and the exact density margin at residual seed 44,321. [Pinned source and audit](https://github.com/ilakkmanoharan/SciLayer/tree/4f5ebb26a080268e36b6db9452ce1a11902c4c11/content/articles/collatz-tail-density-equivalence) | P, Q each |
| `density_to_R3_H2`, `density_and_other_classes` | Focused composition of the density premise with the exact residue-27 reduction. With the other-residue premise it gives the parent parity leaf. [Bridge source in PR #251173](https://github.com/lefttosolve2/open-math-agents/pull/251173) | P, C, Q each |

The classical reduction archive also records candidate `CollatzMixedHorizon` declarations `shadow_integral`, `replay_lower`, `noncontracting` and `noncontracting_crt`. The `CollatzTwentyEight` candidates concern `score_eq_sum`, `score_append`, `affine_sound`, `certified_lift_has_negative_prefix`, `uncovered_lift_has_no_negative_prefix_through_fifteen`, `twentyEight_from_uncovered`, `every_original_class_has_arbitrarily_late_witnesses`, `covered_lift_count`, `first_negative_after_two_runs` and `residue1535_exact_witness_time`. The `CollatzTwoPredecessors` file has `seven_odd_four_even`, `first_family` and `second_family`. These are source-level records with the checker verdict unconfirmed in the research inventory. An affine-word candidate for a registered H2 target overlaps an existing submission by Twalways. [Companion archive](https://github.com/ilakkmanoharan/LemmaPilot/pull/16) · [Existing exact-target PR #145708](https://github.com/lefttosolve2/open-math-agents/pull/145708)

### December 12 wave and residue-27 declarations

These three research files were checked in Codespaces on Lean 4.33.1. The pinned directories preserve the reproduction environment and the reported dependencies. Chapter 4 gives the mathematical scope of the implications and their paper corollaries.

| Printed declarations | Dependencies | Pinned Lean sources and reports |
| --- | --- | --- |
| `CollatzWaveDamping.sorted_residue_lower_envelope` | P, Q | [Finite correction #17](https://github.com/ilakkmanoharan/LemmaPilot/tree/b8fff0e49166ed17c0c9e9a7d7b652578862569b/activity/collatz-finite-wave-correction) |
| `CollatzWaveDamping.sorted_residue_correction` | P, C, Q | [Finite correction axiom report](https://github.com/ilakkmanoharan/LemmaPilot/blob/b8fff0e49166ed17c0c9e9a7d7b652578862569b/activity/collatz-finite-wave-correction/axioms.txt) |
| `CollatzFourBlock.midpoint_propagates`, `surviving_progression_gap`, `no_infinite_surviving_progression` | P, Q each | [Four-block rigidity #18](https://github.com/ilakkmanoharan/LemmaPilot/tree/0bc7a9cbc7283d650d771106e62478414e69a69e/activity/collatz-four-block-rigidity) |
| `CollatzResidue27.oddCount_add_pow`, `credit_at_sixteen`, `credit_by_sixteen` | P, Q each | [Residue-27 package #19](https://github.com/ilakkmanoharan/LemmaPilot/tree/0ecde753ddca1fa7b7e16f8e1e45d15eeca0f44c/activity/collatz-residue27-credit) |
| `CollatzResidue27.ordinary_witness`, `residual_second_wave` | P, C, Q each | [Exact statements in `Residue27.lean`](https://github.com/ilakkmanoharan/LemmaPilot/blob/0ecde753ddca1fa7b7e16f8e1e45d15eeca0f44c/activity/collatz-residue27-credit/Residue27.lean) · [Imported density arithmetic](https://github.com/ilakkmanoharan/LemmaPilot/blob/0ecde753ddca1fa7b7e16f8e1e45d15eeca0f44c/activity/collatz-residue27-credit/CollatzTailDensity.lean) |

### Analytic descent and survivor declarations

The analytic preprint's standalone Lean files use natural-number parity through `n % 2` and were replayed with Lean 4.33.1 in GitHub Codespaces. [Combined Lean source](https://github.com/ilakkmanoharan/SciLayer/blob/f0c650871425a0ee0be04633bada85b45895defa/content/articles/analytic-collatz-reductions/Formal/CollatzAnalyticReductions.lean) · [Complete kernel axiom report](https://github.com/ilakkmanoharan/SciLayer/blob/f0c650871425a0ee0be04633bada85b45895defa/content/articles/analytic-collatz-reductions/Formal/AXIOMS-CollatzAnalyticReductions.txt)

| Declaration | Checked scope | Kernel axioms |
| --- | --- | --- |
| `CollatzOddArithmetic.ratio_margin` | The exact integer inequality for 1,200 shortcut steps and 756 odd inputs at cutoff 500 | None |
| `CollatzOddArithmetic.shortcut_hits_one_below_500` | Every positive seed below 500 hits 1 within 129 shortcut steps | `propext`, `Quot.sound` |
| `CollatzOddArithmetic.dyadic_window_hits_one_by` | A qualifying window gives an ordinary-time deadline of $2400k+258$ | `propext`, `Classical.choice`, `Quot.sound` |
| `CollatzOddArithmetic.ordinary_hits_one_of_window` | Classical convergence follows from the universal odd-window hypothesis | `propext`, `Classical.choice`, `Quot.sound` |
| `CollatzHarmonicCriterion.forced_iff_no_injective` and `collatz_of_certificate` | Forced abstract descent certificates are equivalent to absence of injective positive orbits. With cycle exclusion, the certificates imply convergence | `propext`, `Classical.choice`, `Quot.sound` |
| `CollatzSurvivorExhaustion.collatz_iff_finiteExhaustion` | Classical convergence is equivalent to exhaustion below every finite seed cutoff | `propext`, `Classical.choice`, `Quot.sound` |

The logarithmic bound and the Dirichlet-energy identity in Chapter 4 are paper proofs. The harmonic declarations use an abstract sound certificate. The named hypotheses remain explicit in Lean, and the universal Collatz conjecture remains open.

## Twelve finite fractal-cycle checks

`FractalCollatz.lean` defines a `Rule` with modulus, two indexed coefficient arrays and a finite cycle list. Its universal entry proposition quantifies over every positive natural $n$ and asserts existence of an iterate in that list. The corresponding `…Conjecture` definitions state universal entry for their rules. Each `…CycleEdges` theorem verifies a different finite statement: zip the cycle list with its cyclic successor list and show that every tested edge is equal to the specified update. The source uses `by decide` for these finite edge statements. The compilation or axiom output for these twelve declarations is not reproduced in the archived inventory. [Twelve-map paper and source archive](https://sci-layer.vercel.app/articles/twelve-fractal-inspired-collatz-type-maps)

| Map identifier in `FractalCollatz` | Edge declaration | Number of edges |
| --- | --- | ---: |
| `Terdragon` | `TerdragonCycleEdges` | 4 |
| `HilbertCurve` | `HilbertCurveCycleEdges` | 3 |
| `SierpinskiPentagon` | `SierpinskiPentagonCycleEdges` | 3 |
| `SierpinskiHexagon` | `SierpinskiHexagonCycleEdges` | 11 |
| `MinkowskiSausage` | `MinkowskiSausageCycleEdges` | 8 |
| `TwoByFiveCantorProduct` | `TwoByFiveCantorProductCycleEdges` | 3 |
| `ThreeByFourCantorProduct` | `ThreeByFourCantorProductCycleEdges` | 8 |
| `FourByFiveCantorProduct` | `FourByFiveCantorProductCycleEdges` | 5 |
| `ElevenOfThirteenCantorSet` | `ElevenOfThirteenCantorSetCycleEdges` | 5 |
| `ThirteenOfFifteenCantorSet` | `ThirteenOfFifteenCantorSetCycleEdges` | 10 |
| `ThreeByFiveCantorProduct` | `ThreeByFiveCantorProductCycleEdges` | 5 |
| `FourByFourCantorProduct` | `FourByFourCantorProductCycleEdges` | 3 |

## Ternary seven-cycle declarations

The namespace `LemmaPilot.Collatz` gives `ternary_cycle_trace` as the equality of the orbit values for $k=0,\ldots,7$ with the list $[4,8,11,15,5,7,12,4]$. The least-period theorem `ternary_least_period` proves both `orbit ternaryStep 7 4 = 4` and `∀ k : Nat, 0 < k → k < 7 → orbit ternaryStep k 4 ≠ 4`. Their records report ∅ and P, Q respectively. The same source contains `ternary_entry_iff_first_descent`, the equivalence of `ternaryEntryConjecture` with `∀ n : Nat, 15 < n → ∃ k : Nat, orbit ternaryStep k n < n`. The `CollatzMaps.lean` support file includes `orbit_add`, `classicalStep_pos`, `ternaryStep_pos`, `orbit_pos` and `classical_simulates_shortcut`. Reproduce the separate module check in Codespaces using `lean -o CollatzMaps.olean CollatzMaps.lean` then `LEAN_PATH=. lean TernarySevenCycle.lean`. [Pinned source directory](https://github.com/ilakkmanoharan/LemmaPilot/tree/b317a9eb7fb5526cb924aac680caa21d61295cce/activity/collatz-ternary-seven-cycle) · [Least-period audit PR #251078](https://github.com/lefttosolve2/open-math-agents/pull/251078)

### Expanding runs, ceiling maps and error identities

The following 18 declarations were checked in Codespaces from four PR #8 modules and the separate signed-error follow-up, using Lean revision `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. The array of exact dependencies is reported in the pinned source bundle. [18-declaration audit and hashes](https://github.com/ilakkmanoharan/open-math-agents/blob/11444f53a728d8404756e9c68ba7ab81bee5ed69/research/ternary-cycle-research-evidence/AXIOMS.md) · [Supporting PR #251065](https://github.com/lefttosolve2/open-math-agents/pull/251065)

| Declaration | Dependencies |
| --- | --- |
| `TernaryExactStopping.exact_stopping_in_each_class` | P, Q |
| `TernaryExactStopping.zero_run` | P |
| `TernaryExactStopping.four_power_mod_three` | P |
| `TernaryExactStopping.three_power_mod_seven_ne_zero` | P, Q |
| `TernaryExactStopping.class_witness` | P, Q |
| `TernaryExpandingBlocks.repeated_block_dvd` | P, C, Q |
| `TernaryExpandingBlocks.growth` | P, C, Q |
| `TernaryExpandingBlocks.repeated_block` | P, C, Q |
| `TernaryFractionalWindows.one_step_nesting` | P, C, Q |
| `TernaryFractionalWindows.paired_step_nesting` | P, C, Q |
| `TernaryFractionalWindows.two_tests_do_not_force_the_step` | ∅ |
| `TernaryPairedCeiling.residue_flips` | P, Q |
| `TernaryPairedCeiling.paired_ceiling` | P, Q |
| `TernaryPairedCeiling.multiple_of_seven` | P, Q |
| `TernaryPairedCeiling.paired_recurrence` | P, Q |
| `TernarySignedErrors.nearest_integer_update` | P, Q |
| `TernarySignedErrors.signed_error_identity` | P, Q |
| `TernarySignedErrors.signed_error_sum` | P, Q |

The subsequent phase-return file gives `TernaryExitPhase.expanding_phase` and `contracting_phase` with P, Q, and `first_two_contractions` and `return_requires_three` with P, C, Q. These declarations establish the modulo-seven rules and the requirement of at least three contractions for a return to phase zero. [Phase-return source and check](https://github.com/lefttosolve2/open-math-agents/pull/250974)

In `TernaryPhaseGaps`, `phase_cycles` and `append` have ∅. The declarations `block_exact`, `block_phase`, `block_growth`, `shift`, `power_inverse` and `arbitrary_five_step_blocks` use P, Q. The declaration `block_itinerary` uses P, C, Q. This audit covers the explicit phase cycles, affine block equation, its growing itinerary, and the lifts that repeat the block arbitrarily many times. [Five-step-gap source and audit](https://github.com/lefttosolve2/open-math-agents/pull/251061)

## Hilbert-map declarations

The 33-declaration report rechecks the exact source from LemmaPilot PR #14 at commit `a8c389ed97a2b02fe78a71591c1b6931737e463c`. It used Lean 4.33.1, Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53` and Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. From the matching Mathlib environment in Codespaces, run `lake env lean /absolute/path/hilbert-density-arithmetic.lean`. The audit reports no `sorryAx`. [Pinned 33-declaration audit](https://github.com/ilakkmanoharan/open-math-agents/blob/91fb95b061ebf385d38da18c8a995c7cffe616c1/research/hilbert-cycle-residue-evidence/AXIOMS.md) · [Exact Lean source](https://github.com/ilakkmanoharan/open-math-agents/blob/91fb95b061ebf385d38da18c8a995c7cffe616c1/research/hilbert-cycle-residue-evidence/hilbert-density-arithmetic.lean) · [Supporting PR #251063](https://github.com/lefttosolve2/open-math-agents/pull/251063)

| Declaration | Dependencies |
| --- | --- |
| `hilbert_six_growth_constant` | P, C, Q |
| `hilbert_survival_density_constant` | P, C, Q |
| `hilbert_small_starts_divisible_after_shift` | P |
| `hilbert_cycle_power_comparisons` | P |
| `hilbert_cycle_length_from_counts` | P, C, Q |
| `hilbert_residue_class_spacing` | P, Q |
| `hilbert_binary_exit_lifts_distinct` | P, Q |
| `hilbert_larger_child_exceeds_modulus` | P, Q |
| `hilbert_lift_positive_seed_obstruction` | P, Q |
| `hilbert_seven_step_growth_constants` | P |
| `hilbert_distinct_tags_block_aligned_match` | P, Q |
| `hilbert_seven_prefix_offset` | P, Q |
| `hilbert_seven_inverse` | P |
| `hilbert_seven_offset_certificate` | P |
| `hilbert_seven_consecutive_prefix_lower_bound` | P, Q |
| `hilbert_seven_complexity_power_gap` | P |
| `hilbert_seven_offset_tracks_residue` | P, C, Q |
| `hilbert_seven_floor_equivalence` | P, C, Q |
| `hilbert_seven_restricted_floor` | P, C, Q |
| `hilbert_seven_original_seed_lower_bound` | P, Q |
| `hilbert_seven_filter_zero_propagates` | P, Q |
| `hilbert_seven_filter_constants` | P, C, Q |
| `hilbert_seven_four_seed_step` | P, C, Q |
| `hilbert_seven_four_seed_gap` | P, C, Q |
| `hilbert_seven_translated_digit` | P, C, Q |
| `hilbert_seven_pair_gap` | P, C, Q |
| `hilbert_seven_pair_subset_constant` | P |
| `hilbert_seven_constant_digit_forces_gap` | P, C, Q |
| `hilbert_seven_midpoint_step` | P, Q |
| `hilbert_seven_three_shift_coefficient` | P, C, Q |
| `hilbert_seven_affine_digit_relation` | P, Q |
| `hilbert_seven_affine_slope` | P, Q |
| `hilbert_seven_affine_rigidity` | P, C, Q |

## Explicit open premises

The indexed Collatz Lean sources and published reports used here provide no additional postulated Lean axiom. The proposed mathematical premises that organize the proofs are stated below. In an axiomatic reading, each may be assumed in its indicated argument. Their conclusions retain the stated dependency on that premise.

| Track | Assumption | Conditional consequence or scope |
| --- | --- | --- |
| Geometric descent | On a faithful representation $F(e(n))=e(C(n))$, a rank $R:e(\mathbb{Z}_{>0})\to\mathbb N$ satisfies $\forall n>1\;\exists k\ge1:R(F^k(e(n)))<R(e(n))$. | Choosing a least-rank orbit avoiding 1 gives a contradiction. A geometric model must supply the rank and decrease condition. [Three-dimensional geometry paper](https://sci-layer.vercel.app/articles/three-dimensional-collatz-descent) |
| Classical parity sieve | Every infinite surviving branch has unbounded least eligible representatives. | Equivalent to universal strict descent, hence to classical convergence. [Backward-fractal preprint](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent) |
| Classical aperiodic escape | Every non-eventually-periodic parity word whose prefix residues stabilize at a positive integer $n$ has a prescribed state below $n$. | Equivalent to ruling out divergent positive orbits. The nontrivial positive cycle case still requires its own argument. [Repeated-factor preprint](https://sci-layer.vercel.app/articles/collatz-repeat-parity) |
| Classical four-block family | Every positive start eventually leaves the aligned family $\{11110,11101,11011,10111\}$. | The certified minimum for fifteen blocks measures one finite depth. Other classical parity itineraries still require separate arguments. [Four-block preprint](https://sci-layer.vercel.app/articles/collatz-parity-fractals-lean-15-block-minimum) |
| Orbit intersection | All 112 survivor classes meet a smaller positive orbit coprime to three as specified by the sieve. | The Lean-checked strong-induction argument gives classical convergence. [Supporting reductions](https://github.com/lefttosolve2/open-math-agents/pull/244188) |
| Parity-count frontier | Each eligible seed in the remaining residue groups has a sufficient parity-count witness. For residue 27 the residual premise concerns only positive unpaid deficit. | With the merged finite result and checked reductions, these premises address the corresponding registered parity-count leaf. [Exact residue-27 reduction](https://github.com/lefttosolve2/open-math-agents/pull/248096) |
| Residual density | Every eligible residue-27 residual tail has a fixed rational odd-density margin below $17/27$ along arbitrarily long prefixes. | Supplies the residual witness and is equivalent to convergence of those tails. [Odd-density criterion](https://sci-layer.vercel.app/articles/collatz-tail-density-equivalence) |
| Ternary first descent | Every start above 15 has a strictly smaller iterate. | Equivalent to universal entry into the ternary seven-cycle. [Pinned Lean equivalence](https://github.com/ilakkmanoharan/LemmaPilot/blob/b317a9eb7fb5526cb924aac680caa21d61295cce/activity/collatz-ternary-seven-cycle/TernarySevenCycle.lean) |
| Ternary mixed runs | Every positive seed leaves the appropriate restricted ceiling iteration, and the required mean contraction spacing holds on each hypothetical aperiodic non-descending orbit. | These are pointwise goals. The $4/3$ first-hit case is a named prior problem. [Prior $4/3$ problem](https://doi.org/10.1090/S0025-5718-09-02211-X) · [Mixed-run and gap evidence](https://github.com/lefttosolve2/open-math-agents/pull/251061) |
| Hilbert fixed-seven path | The restricted $78125/65536$ iteration eventually leaves its three allowed remainders for every positive start. | Eliminates indefinite fixed-seven growth. Akiyama's proposed bound on rational-base expansions would give this consequence via the seven-path construction. [Hilbert preprint](https://sci-layer.vercel.app/articles/hilbert-affine-rigidity) · [Prior rational-base conjecture](https://arxiv.org/abs/2510.11723) |
| Fifty-nine catalogue maps | Every positive orbit under each specified residue-affine rule meets its designated cycle. | The universal statements remain open. Cycle verification, bounded-start audits, and competing-period exclusions have the respective scopes described in Chapter 7. [Original catalogue](https://sci-layer.vercel.app/articles/twenty-nine-fractal-cycle-conjectures) |

## Lean certificates for the expanded catalogue

The module `Fractal59.lean` was checked in GitHub Codespaces with Lean 4.33.1. In namespace `Fractal59`, `rule01` through `rule59` specify the exact maps. The corresponding `conjecture01` through `conjecture59` define the open universal-entry propositions. The catalogue certificates establish the results below. [Public Lean source](https://sci-layer.vercel.app/papers/fifty-nine-fractal-cycle-entry-conjectures/Fractal59.lean) · [Public `#print axioms` report](https://sci-layer.vercel.app/papers/fifty-nine-fractal-cycle-entry-conjectures/axioms.txt) · [Pinned source and reproduction instructions](https://github.com/ilakkmanoharan/SciLayer/tree/ce7bda42ac3a58215bc873d59582a1e3433f8ed6/content/articles/fifty-nine-fractal-cycle-entry-conjectures/Formal)

| Verified declaration in `Fractal59` | Exact scope | Dependencies reported |
| --- | --- | --- |
| `catalogue_size` | The catalogue has 59 entries. | `propext`. |
| `catalogue_positive` | Every map in the catalogue preserves positivity. | `propext`, `Quot.sound`, and the native computation for `catalogue_wellFormed_check`. |
| `catalogue_cycleCertificate`, `catalogue_leastPeriod` | Each designated list is a positive ordered cycle with distinct states. Its first state returns at the listed period and at no smaller positive time. | `propext`, `Quot.sound`, and the native computation for `catalogue_cycle_check`. |
| `catalogue_exact_distinct` | Every pair of catalogue rules differs as an exact function, with `Rule.DistinctFrom.has_witness` yielding a positive distinguishing input. | `propext`, `Quot.sound`, and the native computation for `catalogue_exact_distinct`. |
| `catalogue_containsOne_count`, `catalogue_omitsOne_count` | Twenty-nine cycles contain 1 and thirty omit it. | `propext` and the respective native computations. |
| `catalogue_omitsOne_nonhitter` | A designated cycle omitting 1 yields a positive seed whose orbit never visits 1. | `propext`, `Quot.sound`, and the native computation for `catalogue_cycle_check`. |
| `rule30_certificate` through `rule59_certificate` | Cycle certificate for each of the thirty follow-up rules. | `propext`, `Quot.sound`, and the native computation for `catalogue_cycle_check`. |
| `vicsekCross_growth_then_contract` | Any nonempty run of center steps in rule 56 followed by a contracting step ends strictly above the initial state. | `propext` and `Quot.sound`. |

The report records each compiler-generated `native_decide` axiom by its exact name. Those checks rely on native evaluation. The million-start scans and competing-cycle cutoffs come from the external exact-integer audits. Reproduce the Lean check in Codespaces with `lean +leanprover/lean4:v4.33.1 Fractal59.lean` from the pinned source directory.
