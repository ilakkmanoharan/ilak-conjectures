# Historical Collatz, ternary and Hilbert certificate audit — 2026-12-26 (part 2)

Research: Ilakkuvaselvi Manoharan ([ORCID 0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416)). AI assistance is recorded contemporaneously in original research materials, including OpenAI GPT-6/Codex for the residue-27 work; the linked records retain those disclosures. This is an evidence consolidation, not a newly checked theorem or authorship claim.

## Exact sources and original evidence

- 11 source-bearing private research PRs (#5, #7–10, #12–15, #18–19), plus the corroborating #11 least-period note, were reviewed.
- All 18 source occurrences (17 distinct Git blobs) match the authorized, already-public immutable LemmaLib source, byte for byte. Source SHA-256 and Git object SHA-1 were recomputed. 17 occurrences also match current upstream research PR branch sources; the older #7 Hilbert version is in the existing public source archive.
- 112 version-specific, named historical declaration records (not 112 new mathematical theorems). Four are reported axiom-free. All other reported sets are subsets of `propext`, `Classical.choice`, `Quot.sound`.
- 48 records have original source SHA-256 digests matched to the exact source (#8: all 15 declarations in four files; #14: 33 declarations, reported successful exit). The original #14 report also names the historical checked commit `a8c389ed97a2b02fe78a71591c1b6931737e463c`; its source Git blob matches the current PR and the archived source. For the other 64 records, the named historical notes record the theorem and dependencies but lack an original source digest; those rows have a deliberately weaker evidence grade.
- #7 and #14 are different Hilbert source revisions with overlapping theorem names; these are separate revision records, not distinct mathematical discoveries. The `CollatzTailDensity.lean` occurrence in #19 shares the #15 blob and its three named records; the declarations are counted once here. The #11 note corroborates two of #5's records rather than adding new ones.
- The exact original public evidence notes are linked. For #5, #7, and #19, the manifest preserves a sanitized named result and the original private note's Git blob/revision instead of republishing the private note. The two #5 trace/least-period results are independently described in [this existing public research note](https://github.com/ilakkmanoharan/lemmalib/blob/f2592fed1455502fff098d3d7930ae06b438f858/left-to-solve/sources/upstream/251078/research/ternary-seven-cycle-least-period/README.md) with a December 10, 2026 check date. Other dates not explicitly recorded in a note are not inferred.
- Historical verification used Lean 4.33.1 as stated in the reports/notes; dependency pins and reproduction commands are recorded in those sources. No new Lean invocation or current official target-checker replay was performed in this audit. A public source match alone is not a verdict.

## Machine-readable indexes

- [Source-Index.tsv](Source-Index.tsv) — exact source revisions, source hashes and existing public PR receipts.
- [Declaration-Manifest.tsv](Declaration-Manifest.tsv) — named version-specific results and reported transitive axioms; join on source_id and evidence_id.
- [Evidence-Index.tsv](Evidence-Index.tsv) — pinned original report references and note blob identifiers.

## Official reduction use: finite residue-27 witnesses

The merged [LeftToSolve reduction #248096](https://github.com/lefttosolve2/open-math-agents/pull/248096), authored by ilakkmanoharan, records the contribution of #277443 (five finite cofactor classes) and the shortcut parity bridge of #251173 in its [immutable accepted reduction source](https://github.com/lefttosolve2/open-math-agents/blob/70637393d5f05497bfeecfeeb5ec08f880016097/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R3.lean). The source blob is `844d68c7fad2b1f0832d9a4e7f01cac238af07b4`, matching upstream main on this audit date. Its H2 excludes the five already-discharged classes 4, 5, 9, 11 and 13 modulo 16. The remaining H2 quantifies over all eligible residual cofactors, so neither the five-class witness nor the historical conditional density implication is an exact proof of that remaining leaf. H1 covers other residues. These are not claimed solved by the archived supporting lemmas.

## Limits and submission status

- #5/#8/#10/#13 concern arithmetic for the separately defined ternary map, not ordinary Collatz; exact cycles, finite prefixes, and conditional inequalities do not establish universal cycle entry. #241198 remains an open statement proposal.
- #7/#14 establish bounded or conditional Hilbert-map arithmetic, not exclusion of a single arbitrary infinite survivor. #242558 remains an open statement proposal.
- #9/#12/#15 establish repeating-factor arithmetic and tail criteria; the universal descent/density hypothesis and nontrivial-cycle exclusion remain open.
- #18 excludes an infinite arithmetic progression of three simultaneous four-block survivors with positive gap; a single survivor is not excluded. #19 establishes finite cofactor-class witnesses, not the full remaining residual hypothesis.
- Existing upstream research PRs in the index, including the three merged research-only PRs, are not official accepted proofs of the universal conjectures. Already-public source files are linked rather than duplicated. This archive is not a new LeftToSolve submission. No official submission is made for occupied, unregistered, conditional, or unverified targets. No confidential materials or raw logs are included.
