# Verification receipt — 2026-12-25 CT

Verified source commit: 11276daae5f70f0fbf2f26079a78a94ee4e99123
CI: https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51745567531
Proof job 159966310002: success. Reproducibility job 159966310415: success. Lean code compiled and each #print axioms report checked. Five generic declarations: standard propext/Quot.sound only; 61 exact numerical inequalities: no axiom dependencies. No sorryAx or native-decide reduction dependencies. 48 combined regression tests passed; all evidence and generated Lean source comparisons passed byte-for-byte, including the eight new tests. This is the authoritative receipt superseding the initial pending status in the snapshot. Graph DP correctness, logarithmic and symbolic/entropy arguments, catalogue reconstruction, and universal exclusion remain outside the kernel verification.

## Exact axiom report

```
'GFGCF.SymbolicSeparation.denominator_dvd_gap' depends on axioms: [propext]
'GFGCF.SymbolicSeparation.same_affine_denominator_dvd' depends on axioms: [propext, Quot.sound]
'GFGCF.SymbolicSeparation.distinct_same_cylinder_gap' depends on axioms: [propext, Quot.sound]
'GFGCF.SymbolicSeparation.same_cylinder_span' depends on axioms: [propext, Quot.sound]
'GFGCF.SymbolicSeparation.separated_sequence_span' depends on axioms: [propext, Quot.sound]
'GFGCF.SymbolicSeparation.Catalogue.rate_0' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_1' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_2' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_3' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_4' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_5' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_6' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_7' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_8' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_9' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_10' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_11' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_12' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_13' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_14' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_15' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_16' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_17' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_18' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_19' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_20' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_21' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_22' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_23' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_24' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_25' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_26' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_27' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_28' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_29' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_30' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_31' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_32' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_33' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_34' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_35' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_36' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_37' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_38' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_39' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_40' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_41' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_42' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_43' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_44' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_45' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_46' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_47' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_48' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_49' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_50' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_51' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_52' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_53' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_54' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_55' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_56' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_57' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_58' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_59' does not depend on any axioms
'GFGCF.SymbolicSeparation.Catalogue.rate_60' does not depend on any axioms
```
