# Historical Collatz and ternary arithmetic certificate audit — 2026-12-26

Research: Ilakkuvaselvi Manoharan ([ORCID 0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416)). Original research, derivation, drafting and Lean formalization were AI-assisted (including OpenAI Codex, as disclosed in the original research PRs). This consolidation records historical evidence rather than new theorem claims.

## Evidence and scope

- 12 owner-authored LemmaPilot research PRs: #17 and #20–30.
- 16 exact distinct source blobs, all matched byte-for-byte to immutable public LemmaLib source and to the existing research PR branch source.
- 13 historical axiom reports, all matched byte-for-byte to immutable public LemmaLib reports; 57 named declaration records, including five reports of no axioms. The other reported axiom sets are subsets of `propext`, `Classical.choice`, `Quot.sound`.
- Eight declarations in two reports (#21 and #23) have an original matching source SHA-256 and reported exit status 0. The remaining 49 do not have an original source digest in their respective reports. Some include a reported successful exit status, and others are historical axiom output only. In #25, two supporting modules have no separately named declaration records in the paired reports; their historical compilation is described by the original report.
- SHA-256 and Git blob identifiers here were recomputed from the archived text and checked against the immutable source/blob identifiers. This is **not a new Lean run**, nor a replay of the current LeftToSolve target checker. A historical report is evidence of its stated checks and not a proof of an unprinted declaration. An exact public source match alone is not a checker verdict.
- Original reports use Lean 4.33.1 (where stated). See individual report links for the exact environment, options, Mathlib revision and command as recorded; dates, dependencies and execution outcomes not stated in a report are not inferred.
- All source and report URLs point to already-public immutable content. The index adds sanitized provenance and avoids duplicating unchanged Lean files. No raw CI logs or confidential materials are included.

## Indexes

- [Source-Index.tsv](Source-Index.tsv) — exact sources, source digests, revision provenance and existing research PRs.
- [Declaration-Manifest.tsv](Declaration-Manifest.tsv) — one row per named historical axiom report result, with exact public report URL, report digest and evidence grade.

## Mathematical limitations

- LemmaPilot #17: Finite distinct-odd-state correction bound; an orbit meeting the sufficient descent conditions is not established universally.
- LemmaPilot #20: Abstract stopped transport equivalence; requires persistent hitting and full-support mass assumptions.
- LemmaPilot #21: Finite accelerated affine-prefix inequality and survivor thresholds; no universal contracting prefix proved.
- LemmaPilot #22: Fixed-horizon descent obstruction; not a global orbit theorem.
- LemmaPilot #23: Halving blocks and finite descent equivalences; universal descent remains open.
- LemmaPilot #24: Cofinal growth/ratio conditions and noninjectivity implications; conditions remain to be established universally.
- LemmaPilot #25: Finite parity-prefix bounds and residue-27 exception-count estimates; finite small-orbit check below 500; two bundled dependencies compiled historically but not independent printed declarations in these reports.
- LemmaPilot #26: Abstract finite exhaustion equivalence; no global exhaustion theorem.
- LemmaPilot #27: Abstract harmonic/forced-step sufficient criterion; not an unconditional Collatz descent proof.
- LemmaPilot #28: Finite window arithmetic and conditional descent/hitting consequences; global window coverage not proved.
- LemmaPilot #29: Repeated affine-residue factor congruence certificates; no exclusion of all aperiodic survivors.
- LemmaPilot #30: Separate ternary E/E/E/D map finite arithmetic; not ordinary Collatz.

The research PR URLs are links to existing research-only PRs (including owner-fork PRs), not official accepted proofs of registered targets. No duplicate submissions are made by this archive. Collatz, the unrestricted ternary cycle-entry hypotheses, and the Yang–Mills mass-gap problem remain open. The audit does not certify universal claims from the papers.
