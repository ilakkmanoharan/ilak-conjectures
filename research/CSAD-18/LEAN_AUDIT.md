# CSAD-18 — staged Lean certificate archive

Owner and original research author: Ilakkuvaselvi Manoharan (GitHub `ilakkmanoharan`). Substantial AI assistance (Codex/AI-assisted research as disclosed in the private review packet); author/independent mathematical review remains outstanding. This is a public proof-source archive, not an official LeftToSolve submission or a proof of Collatz.

## Original verification provenance

- Source revision: `fb36606179801d69710c9aa1514a83dd10749db0` (owner LemmaPilot PR #147). Three proof source files copied byte-for-byte; two private backup repositories independently read back with the same Git blobs. Original evidence Git blob `dbe6fbbed88079c6c483fd064c3fe599377aaac7` (not published as a raw log).
- Original local verification timestamp: 2026-12-28 10:34:24 UTC. Lean 4.19.0, commit `6caaee842e94`, Std; original verification record reports PASS for all three modules. This archive audit compared exact source SHA-256 to the original verification record; it did not rerun Lean or obtain official checker acceptance.
- 29 new CSAD18 declarations; 21 CSAD17 dependency declarations replayed. Approved foundational axioms only: propext, Classical.choice, Quot.sound; no sorryAx in the 50 original axiom reports. No sorry/admit or custom axiom in checked proof source.
- Scope: finite distinct-state cubic correction, finite simple-cycle minimum cap and conditional clearance; uniform drift and global cycle exclusion remain open. No full Collatz result, upstream registration, publication acceptance, or hosted CI claimed. Numerical experiments are not Lean-verified and not included.

## Exact original source identities

| Source | Git blob |
|---|---|
| `ClearanceBridge.lean` | `5498ff1c88484e67ed2e6582d57d4af7a8d2ea55` |
| `DistinctCorrection.lean` | `b17a30be524389299e419f5d71165d9085a74ba8` |
| `PrefixClearance.lean` | `2e933bba8bf31e36e9d86a969207c71d661f23b0` |

SHA-256 as recorded by original checker and independently recomputed from archived bytes:

```text
78dfbd315a9dd700775426a730e670d9e605332d3f918013843918ab5e747e9f  ClearanceBridge.lean
031bc3d4293b6347b8be3a2f1bf7be3a12cd0a09dcea5cdbd6a14f23f2a7f719  DistinctCorrection.lean
0a21650604c34bbb601ee835e6035b465af6c29aab59ec4b91175f99107ca227  PrefixClearance.lean
```

## Sanitized declaration/axiom evidence

The following entries are extracted from the original local verifier's declaration-level audit, not a raw job log. Only declaration names and foundational axiom dependencies are retained.

| Declaration | Axioms |
|---|---|
| `CSAD18.prod_append` | [propext] |
| `CSAD18.prod_perm` | [propext] |
| `CSAD18.prod_pos` | [propext] |
| `CSAD18.prod_pow` | [propext] |
| `CSAD18.prod_scale` | [propext] |
| `CSAD18.prod_cross` | [propext] |
| `CSAD18.ratio_step` | [propext, Quot.sound] |
| `CSAD18.sorted_harmonic` | [propext, Quot.sound] |
| `CSAD18.sorted_strict_of_nodup` | [propext, Quot.sound] |
| `CSAD18.distinct_harmonic` | [propext, Quot.sound] |
| `CSAD18.local_cube_offset` | [propext, Quot.sound] |
| `CSAD18.local_cube` | [propext, Quot.sound] |
| `CSAD18.distinct_cube_correction` | [propext, Quot.sound] |
| `CSAD18.odds_succ` | [propext, Quot.sound] |
| `CSAD18.twice_step` | [propext, Quot.sound] |
| `CSAD18.orbit_product` | [propext, Quot.sound] |
| `CSAD18.odd_list_bound` | [propext, Quot.sound] |
| `CSAD18.odd_list_nodup` | [propext, Quot.sound] |
| `CSAD18.odd_count_le` | [propext, Quot.sound] |
| `CSAD18.prefix_cube_bound` | [propext, Quot.sound] |
| `CSAD18.cube_escape_exclusion` | [propext, Quot.sound] |
| `CSAD18.escape_from_drift` | [propext, Quot.sound] |
| `CSAD18.prod_odd_strict` | [propext, Quot.sound] |
| `CSAD18.cycle_gap` | [propext, Classical.choice, Quot.sound] |
| `CSAD18.cycle_cube_balance` | [propext, Quot.sound] |
| `CSAD18.cycle_minimum_cap_core` | [propext, Quot.sound] |
| `CSAD18.cycle_minimum_cap` | [propext, Classical.choice, Quot.sound] |
| `CSAD17.clearB_correct` | [propext, Quot.sound] |
| `CSAD17.prefixB_correct` | [propext, Quot.sound] |
| `CSAD17.exact_prefix_32` | [propext, Quot.sound] |
| `CSAD17.lower_prefix_32` | [propext, Quot.sound] |
| `CSAD17.half_bound` | [propext, Quot.sound] |
| `CSAD17.fall_bound` | [propext, Quot.sound] |
| `CSAD17.odd_seed_extended_survival` | [propext, Quot.sound] |
| `CSAD17.all_odd_linear_lower` | [propext, Quot.sound] |
| `CSAD17.orbit_add` | [propext] |
| `CSAD17.step_pos` | [propext, Quot.sound] |
| `CSAD17.orbit_pos` | [propext, Quot.sound] |
| `CSAD17.survive_iff_not_clear` | [propext, Quot.sound] |
| `CSAD17.repeat_persists` | [propext, Quot.sound] |
| `CSAD17.nodup_subset_length` | [propext, Classical.choice, Quot.sound] |
| `CSAD17.interval_injective_bound` | [propext, Classical.choice, Quot.sound] |
| `CSAD17.finite_window_trichotomy` | [propext, Classical.choice, Quot.sound] |
| `CSAD17.conditional_prefix_bound` | [propext, Classical.choice, Quot.sound] |
| `CSAD17.descent_implies_collatz` | [propext, Quot.sound] |
| `CSAD17.odd_step` | [propext, Quot.sound] |
| `CSAD17.odd_prefix` | [propext, Quot.sound] |
| `CSAD17.odd_seed_survives` | [propext, Quot.sound] |
| `CSAD18.orbit_eq` | [propext] |
| `CSAD18.drift_and_no_repeat_clear` | [propext, Classical.choice, Quot.sound] |

For replay, use Lean 4.19.0, compile `DistinctCorrection.lean` and `PrefixClearance.lean` to local .olean files, then compile `ClearanceBridge.lean` with those modules on LEAN_PATH. No new verification or official checker verdict is implied by this instruction.

Previous public CSAD-17 record: [ilak-conjectures #71](https://github.com/ilakkmanoharan/ilak-conjectures/pull/71). The previously published dependency is included here to preserve the exact three-module certificate; it is not counted as a new proof.
