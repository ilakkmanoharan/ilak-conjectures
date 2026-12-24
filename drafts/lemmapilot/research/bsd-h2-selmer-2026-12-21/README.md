# Strong BSD finite Sha torsion layers: research state

**Ilakkuvaselvi Manoharan** · Independent Researcher, Naperville, Illinois, USA · [ORCID 0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416)

The exact H2 of [Left to Solve reduction #274551](https://github.com/lefttosolve2/open-math-agents/pull/274551) is:

```lean
∀ (E : WeierstrassCurve.Affine ℚ) [E.IsElliptic] (n : ℕ), 0 < n →
  Finite {x : E.tateShafarevich // n • x = 0}
```

H2 remains unproved in Lean. Classically it follows from finiteness of the elliptic `n`-Selmer group and the Kummer exact sequence. The pinned Formal Conjectures source defines Sha through continuous cohomology but has no elliptic Selmer/Kummer bridge to that definition. The exact source for the focused conductor-32 conditional results is [Level32ShaFormalReduction.lean](Level32ShaFormalReduction.lean), copied from [research PR #273896 at commit 41a2175](https://github.com/lefttosolve2/open-math-agents/pull/273896).

## Verification, 2026-12-22

The existing BSD Codespace could not start (GitHub HTTP 402). The user explicitly authorized a local fallback. In an isolated Formal Conjectures checkout at pin `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, with Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` and Lean 4.33.1 (commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`), `lake env lean Level32ShaFormalReduction.lean` exited 0. The exact axiom reports were:

```text
'Level32Sha.ShaThreeTrivial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Level32Sha.shaThree_of_selmer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Level32Sha.shaThree_of_three_not_dvd_card' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The two theorems are **conditional**. `shaThree_of_selmer` assumes a Kummer range property and a trivial abstract Selmer group; `shaThree_of_three_not_dvd_card` assumes 3 does not divide the card of Sha for the fixed curve. Neither discharges those arithmetic inputs or proves H2.

The existing [checker pin audit PR #289820](https://github.com/lefttosolve2/open-math-agents/pull/289820) was also fixed and checked locally: [audit evidence](https://github.com/lefttosolve2/open-math-agents/pull/289820#issuecomment-7900476087). The repaired backport eliminates `sorryAx` from the exact R1 conditional reduction, while the current registered pin retains it.

## Version record

- This snapshot records the source of research PR #273896 at commit `41a21758ab48ea2d4417004034fc13ce6bdd7ff3`; that source is unchanged by this verification.
- Earlier verified three-division polynomial source remains in the same PR.
- Pending: remote Codespace rerun when access is restored, checker pin adoption, R1 merge, H2 formalization, and any eligible dedicated checker PR.
- AI assistance: OpenAI Codex helped inspect the formal gap, run the local Lean check, and prepare this record.
