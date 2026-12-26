# FractalDynamicsAtlas / FDA-C2-R phases IV and VI–XIII: consolidated exact-source certificate audit

Reconciled December 26, 2026 (CST). Research credited to Ilakkuvaselvi Manoharan (ORCID https://orcid.org/0009-0008-8073-5416). As the original LemmaPilot research PRs #83 and #85 disclose, ChatGPT GPT-6.2 assisted research, proof development, code and formalization. Independent review pending. This is historical evidence, not newly executed Lean, accepted research, or official LeftToSolve delivery.

## Scope and exact verdict

The [final owner-side CI job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51739187049/job/159945854261) on December 25 at 06:25 UTC ran `lake env lean FractalDynamicsAtlas.lean` using Lean 4.19.0 (commit 6caaee842e94, Release). The exact checkout was `d3ff3071bfa1f3afbcb49dabdcef2b1cd40922e2`; its PR head `6d78d2beff1c20dd9a5eaea3035672bf99d88a11` contains the same blob, and the current Atlas draft #38 head `b37098392b162cd414e7b510c3773a7ba59929c7` still contains it. The local copy [FractalDynamicsAtlas.lean](FractalDynamicsAtlas.lean) is the **unaltered checked cumulative file**, import Std only. All source hashes independently recomputed from UTF-8 bytes, including the Git SHA-1 blob and SHA-256.

- Exact final blob: `223a5b91e2880755f61392970a62cadf6a6fb8b1`, 54808 bytes.
- SHA-256: `5d1e21fcec4d947045de519ab2ba7c7615fe0ba0ac8addeff9f82854656ac951`.
- [Declaration manifest](Declaration-Manifest.tsv): 116 distinct final actual axiom reports, with original UTC timestamps and exact source/print lines. All 116 source print commands and reports match. 16 declarations use no axioms; 100 use only a subset of `propext`, `Classical.choice`, `Quot.sound`. No `sorryAx`, compiler-trust/native evaluator or custom axioms.
- 22 earlier foundational controls are included in the cumulative result; 94 record-growth research declarations correspond to the IV and VI–XIII modules (3 + 5 + 7 + 10 + 8 + 10 + 17 + 19 + 15). These counts are not separate newly proved theorems in this audit.
- Every earlier historical source is a byte-identical prefix of the final source apart from trailing whitespace. The 9 original CI jobs below each succeeded; their direct explicit Lean outputs match all unique source `#print axioms` commands and declaration names. Build-step duplicate reports were excluded. The first report in the manifest is the earliest of these 9 runs, not necessarily the earliest historical verification.
- Exact replay if a local Lean 4.19.0 installation is available: `lean +leanprover/lean4:v4.19.0 FractalDynamicsAtlas.lean` (or `lake env lean` in the canonical project's pinned environment). The canonical lake manifest contains no external packages. This archival copy has not been rerun independently.

## Historical CI/source reconciliation

| Phase | Reports (cumulative) | Exact checkout | Source Git blob / SHA-256 | Actual successful job |
|---|---:|---|---|---|
| 4 | 25 | `6d55262dbfcf86e0755a6b0e179fca99de3d18ae` | `7054f0c6a55a92148f4aa5579bac55d91312c369` / `2ac07b08e7a7083da1728af9ba45e0a5cb2635ad6f88b60569e4ec758b0a6c7a` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51705027046/job/159835277441) |
| 6 | 30 | `eb385443199927704793f817d0efdc1f46ffae70` | `c03320e747c4d76bb35f913b47ba2521452c499c` / `5972100e8e87eff4a863f0497097dd84abeabf6596c9bcc9f4be2b4d10f60163` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51714559968/job/159866369662) |
| 7 | 37 | `6aadc2b09cd2ce73fec137ee8a42c46d706c3ebb` | `e6ccc407e5f400a2841a6f139db7fb3ae07a8a5e` / `42c78f9c95aea9dc2ef6b7019197e7c18c5fe77c029a3352b48c4b63cd59b77d` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51716198736/job/159871731213) |
| 8 | 47 | `ad9346329c78c8c92e2c5e7f446a9c27ccfc7f31` | `7e59a50315d9dedb4adbef669040fa964599f44c` / `5085c51525d0a48d61c1a5ec2167275b6669fa4b3ebc8902903b96ca602d9f37` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51719171689/job/159881419785) |
| 9 | 55 | `22e32ac6672fc1bdabcbe872f65ffc1342fd18a6` | `35cb205f63d3ba73fa441491cfeb566b087a6a27` / `ffe58ff91b61e4f02db192549cf66c2eba18885aaec48d9c89e7d0f354da0d56` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51720962646/job/159887301547) |
| 10 | 65 | `fa8a49cb3aeac620ac803f3f6f2bc639fa2dda1c` | `509f4c3feb687a86b70530f3c064d9ed51910e31` / `8e51cca1aece5d2c042f5b02924a74e017bee70105b06566db81dd8db525f323` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51726343603/job/159904772710) |
| 11 | 82 | `09c026017a55c229eaf8cec149c32949576c449a` | `fe450b77b8d9894261e64f9bf7fcbd143dd175bf` / `cfcf9dcf6c427ef272da2dffdc034f62cf92a8d4ab5796e2e9523686c0a64fea` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51731452322/job/159921210336) |
| 12 | 101 | `1eaa3452ba4d78c963a0a3ab63d634628dff0ebf` | `c953dc05b33a0eb0c4e6193c3e3fe113e5ab097b` / `c40f06bdc676e7f84b60cd62baeeafb2e096ee3ec962d595f03b9188a903e3b4` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51734492765/job/159930872362) |
| 13 | 116 | `d3ff3071bfa1f3afbcb49dabdcef2b1cd40922e2` | `223a5b91e2880755f61392970a62cadf6a6fb8b1` / `5d1e21fcec4d947045de519ab2ba7c7615fe0ba0ac8addeff9f82854656ac951` | [job](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51739187049/job/159945854261) |

## Existing standalone public source evidence

The phase IV namespace body matches the public `IrregularInterfaces.lean` blob `7a4845124cb28a072d6ac6eea859a13fd10a328e` in [LemmaLib #26](https://github.com/ilakkmanoharan/lemmalib/pull/26) and [ilak-conjectures #9](https://github.com/ilakkmanoharan/ilak-conjectures/pull/9). The following eight module files have identical blob hashes in [LemmaPilot #85](https://github.com/ilakkmanoharan/LemmaPilot/pull/85), [LemmaLib #28](https://github.com/ilakkmanoharan/lemmalib/pull/28) and [ilak-conjectures #10](https://github.com/ilakkmanoharan/ilak-conjectures/pull/10). Each namespace body matched its canonical checked cumulative source character-for-character; this is not a claim that a standalone file was separately run in CI.

- Phase 6: `research/record-growth-sliding/SlidingInterfaces.lean`, blob `72d95a14064b91f9c2eebf1d8a109c3c70a67554`.
- Phase 7: `research/record-growth-sliding/phase7/SpectralInterfaces.lean`, blob `92e2b68623ee7bb0ef3ea95819f59a96172d22dd`.
- Phase 8: `research/record-growth-sliding/phase8/RegularityInterfaces.lean`, blob `577dd9bdc815d9b3bed5a6c560eb95ef5482266b`.
- Phase 9: `research/record-growth-sliding/phase9/LiftBudget.lean`, blob `3fc07d522902bee55bd5d6968c16a87f0c074312`.
- Phase 10: `research/record-growth-sliding/phase10/LiftPropagation.lean`, blob `714205886fafbe11ff8e64d334ab968a77fa97f3`.
- Phase 11: `research/record-growth-sliding/phase11/PrefixSplice.lean`, blob `8940a72622e9c5e659bc6436b65bdfb2e8aa6eb4`.
- Phase 12: `research/record-growth-sliding/phase12/LiftWeightSplice.lean`, blob `ad2d2e4ab5b381e00aadeab0a7cdf3f7cd9d73c8`.
- Phase 13: `research/record-growth-sliding/phase13/LexRankSplice.lean`, blob `af2d19efc98648c5f754e898b4b1b296ad91cafc`.

The checked cumulative file is made available in the existing owner-authorized public research branch alongside this manifest to allow exact reproducibility. Its contents consist of mathematical definitions, proofs, comments, and axiom-print commands; no private datasets, logs, tokens or unrelated material included. Existing paper editions and research PRs are preserved, no new DOI or duplicate venue submission.

## Mathematical limitations

These are restricted arithmetic and symbolic interfaces, finite controls and conditional rank lemmas. The large numerical searches, entropy/pressure arguments, exact depth-eleven coverage beyond the proven finite cases, universal pointwise splice completeness, Collatz divergence exclusion and unrestricted nontrivial-cycle exclusion are not established by these Lean certificates. No claim of proof of the Collatz conjecture. No exact registered official child target is established by this archival audit; no LeftToSolve submission or approval claimed. [Strong BSD PR #274551](https://github.com/lefttosolve2/open-math-agents/pull/274551) remains on hold at the still-pinned older dependency. No new official work undertaken.
