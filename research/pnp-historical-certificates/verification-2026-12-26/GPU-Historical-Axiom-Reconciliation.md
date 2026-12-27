# GPU scheduling and SAT companion — exact historical source verification

Research: Ilakkuvaselvi Manoharan ([ORCID 0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416)); AI-assisted formalization and research as disclosed in the companion research record. This supplements the [December 26 historical provenance and scope](README.md).

**Verification completed:** 2026-12-27T03:41:35.2772498Z (December 26, 2026 CST). Lean 4.33.1, trust level zero. The replay compiled 26 exact source modules and matched all 188 named axiom reports to the pinned declaration inventory. All dependencies were within `propext`, `Classical.choice`, `Quot.sound`, or empty. All ten GPU companion source Git blobs agree with their pre-existing immutable public source and original research source. The ten companion modules contributed **48 named reports**; the other 140 reports are from the shared SAT foundations and are not counted as new independent results. The earlier December 26 replay compiled the source and emitted the same 188 reports but its aggregate harness rejected a name-normalization mismatch; a corrected harness checked per-file identities, command order, qualified names and approved axioms without changing Lean source. No private logs are reproduced here.

This is a declaration-specific verification receipt, not a proof of P versus NP, not a real GPU execution verification, and not an official LeftToSolve submission. The mathematical statements concern restricted solver, fixture, exhaustive expansion, and conditional cache models. The original source is already publicly archived; it is linked rather than duplicated.

## Immutable public source and exact Git blob

| Module | Source | Git blob |
|---|---|---|
| GpuHarness | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/GpuHarness.lean) | `e1228fc0e9daa9243aee808b18e8047715c26ab0` |
| CacheWork | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/CacheWork.lean) | `248fc5d3fb391d48bd949e050d20992845ab1b29` |
| ScanCache | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/ScanCache.lean) | `0c7a983d2027235be6ab0ce29164687f3992023d` |
| ScanRename | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/ScanRename.lean) | `8141ccdd68dd7fd8353ca4bf71430c9971dd59dd` |
| AsymmetricScan | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/AsymmetricScan.lean) | `e77382dcaaa3f25a0db13f1e26134b5776a70ba2` |
| RenamedCache | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/RenamedCache.lean) | `93bf66e20f28f008cc72178fc20e96f9f25b4121` |
| CoreReplacement | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/CoreReplacement.lean) | `18b461a696aa32d1cf753eae4d1b985ae48d6f81` |
| OddTseitinCore | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/OddTseitinCore.lean) | `e85416d495f0be3ddeeab818f9dac20b4398a92e` |
| TseitinForest | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/TseitinForest.lean) | `8efd4dbd1c769c548fdf0173ca217de8a66def11` |
| TseitinLoss | [Lean source](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/research/historical-certificates/lemmapilot-pr-3/research/pnp-gpu-harness/TseitinLoss.lean) | `6809479b9dd9eaeb578bc573f673b6acaaa21b3e` |

## Declaration-level sanitized evidence

| Module | Lean declaration | Reported axioms |
|---|---|---|
| GpuHarness | `GpuHarness.paddedUnsat` | Quot.sound, propext |
| GpuHarness | `GpuHarness.paddedClauseCount` | Quot.sound, propext |
| GpuHarness | `GpuHarness.leafCapacity` | propext |
| GpuHarness | `GpuHarness.oneRoundRequiresExponentialWorkers` | propext |
| GpuHarness | `GpuHarness.suppliedPolicyLeafCount` | propext |
| CacheWork | `GpuHarness.scheduledTotalWork` | Classical.choice, Quot.sound, propext |
| CacheWork | `GpuHarness.quadraticPoolPolynomial` | Classical.choice, Quot.sound, propext |
| ScanCache | `ScanCache.restrictRoot` | Quot.sound, propext |
| ScanCache | `ScanCache.noUnitOrEmpty` | Classical.choice, Quot.sound, propext |
| ScanCache | `ScanCache.reachesAnchor` | Quot.sound, propext |
| ScanCache | `ScanCache.connectedUnsat` | propext |
| ScanCache | `ScanCache.exponentialKeys` | Classical.choice, Quot.sound, propext |
| ScanCache | `ScanCache.noPolynomialKeyBound` | Classical.choice, Quot.sound, propext |
| ScanRename | `ScanRename.allCompleteRename` | Quot.sound, propext |
| AsymmetricScan | `AsymmetricScan.width` | Classical.choice, Quot.sound, propext |
| AsymmetricScan | `AsymmetricScan.leafTouchesGadget` | Quot.sound, propext |
| AsymmetricScan | `AsymmetricScan.tagDegree_injective` | Quot.sound, propext |
| AsymmetricScan | `AsymmetricScan.profilesDetermineState` | Quot.sound, propext |
| RenamedCache | `RenamedCache.preservesProfile` | Quot.sound, propext |
| RenamedCache | `RenamedCache.alignedStates` | Classical.choice, Quot.sound, propext |
| RenamedCache | `RenamedCache.exponentialRenamedKeys` | Classical.choice, Quot.sound, propext |
| RenamedCache | `RenamedCache.taggedRootClauseCount` | Quot.sound, propext |
| CoreReplacement | `CoreReplacement.joinedWidth` | Classical.choice, Quot.sound, propext |
| CoreReplacement | `CoreReplacement.coreConflict` | Classical.choice, Quot.sound, propext |
| CoreReplacement | `CoreReplacement.Requests.bound` | Classical.choice, Quot.sound, propext |
| CoreReplacement | `CoreReplacement.pigeonhole3Width` | Quot.sound, propext |
| CoreReplacement | `CoreReplacement.pigeonhole3Unsat` | Classical.choice, Quot.sound, propext |
| OddTseitinCore | `OddTseitinCore.oddUnsat` | Quot.sound, propext |
| OddTseitinCore | `OddTseitinCore.fixtureUnsat` | Quot.sound, propext |
| OddTseitinCore | `OddTseitinCore.fixtureWidth` | none |
| OddTseitinCore | `OddTseitinCore.fixtureCollision` | none |
| OddTseitinCore | `OddTseitinCore.contractedFiberBound` | Classical.choice, Quot.sound, propext |
| OddTseitinCore | `OddTseitinCore.cubicWidth` | Quot.sound, propext |
| TseitinForest | `TseitinForest.cutOrderIndependent` | Classical.choice, Quot.sound, propext |
| TseitinForest | `TseitinForest.spanningForest` | Classical.choice, Quot.sound, propext |
| TseitinForest | `TseitinForest.forestFiberBound` | Classical.choice, Quot.sound, propext |
| TseitinForest | `TseitinForest.rigidAlignmentCount` | Classical.choice, Quot.sound, propext |
| TseitinForest | `TseitinForest.fixedAlignmentCount` | Classical.choice, Quot.sound, propext |
| TseitinForest | `TseitinForest.Forest.components` | propext |
| TseitinForest | `TseitinForest.keysFromForestFibers` | Quot.sound, propext |
| TseitinLoss | `TseitinLoss.projectionComponents` | Classical.choice, Quot.sound, propext |
| TseitinLoss | `TseitinLoss.nullityBalance` | Quot.sound, propext |
| TseitinLoss | `TseitinLoss.contractionNullityBound` | Classical.choice, Quot.sound, propext |
| TseitinLoss | `TseitinLoss.detachedNullityBound` | Classical.choice, Quot.sound, propext |
| TseitinLoss | `TseitinLoss.keysFromContractionLoss` | Quot.sound, propext |
| TseitinLoss | `TseitinLoss.nullityViaBucketTrees` | Classical.choice, Quot.sound, propext |
| TseitinLoss | `TseitinLoss.rankMargin` | Quot.sound, propext |
| TseitinLoss | `TseitinLoss.keysFromRankMargin` | Quot.sound, propext |
