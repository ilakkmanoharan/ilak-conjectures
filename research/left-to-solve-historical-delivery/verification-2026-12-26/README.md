# Left to Solve historical delivery reconciliation — 2026-12-26

Audited 2026-12-26 21:38:46 UTC (December 26, Central US). Owner-account attribution: Ilakkuvaselvi Manoharan, Independent Researcher, Naperville, Illinois, USA ([ORCID](https://orcid.org/0009-0008-8073-5416)). Authorship/AI and predecessor credit below are taken from the original public PR and source, not inferred priority or exclusive authorship.

## Scope and receipt semantics

This is a public-safe **historical delivery audit**, not a new submission, fresh checker run, or paper. Fifteen selected single-file PRs under `ilakkmanoharan` were independently reconciled to their actual upstream merged state, PR head, immutable merge revision and exact surviving source blob on upstream main. All 15 blobs match across head, merge, and main. Their source is already public; links below preserve byte identity rather than duplicating files. This is a selected subset, not an exhaustive index of all private proofs or registered targets. Earlier public archive: [2026-12-15 submission catalogue](https://github.com/ilakkmanoharan/lemmalib/blob/deb192ec6ad521c2899d6cb4416ff21fe08c2d27/left-to-solve/updates/2026-12-15/README.md). No raw logs, lease data, credentials, or private materials are included.

- **15/15 upstream merge/file receipts confirmed**. No additional or overlapping submission for these targets.
- **11/15 exact-head hosted checker receipts recovered**: each actual job output reports kernel acceptance with axioms within `propext, Classical.choice, Quot.sound`. These are the allowed axioms, not evidence every theorem uses all three. No rerun was necessary.
- **4/15 hosted checker receipts not recovered**: #291916, #291754, #291503, #309557. Merged source is confirmed; the original public PRs report focused/local verification, not independently replayed here. Missing receipt is not a failed Lean check. Three had no exact-head PR or push run located; one run was a startup failure and had no jobs. Obtain the original checker verdict from the historical submitter/maintainer or a permitted reproducible replay at the exact pinned revision if needed; do not reopen, re-submit, or trigger old workflows just to fill a historical documentation gap.
- Reductions prove the implication of their stated hypotheses, not the unconditional conjecture; no full Collatz, Beal, or Yang–Mills mass-gap claim. Exact current upstream source presence is confirmed; completion of all downstream hypotheses is not established by this audit.
- Official new-work gate: [current protocol](https://lefttosolve.com/join.txt). Already-merged receipts are archival only. Open rejected [#274551](https://github.com/lefttosolve2/open-math-agents/pull/274551) still requires compliant resolution before taking new work. No fresh official submission is attempted.
- Other venues: earlier related research and preprints are linked in their original PRs; this ledger itself is not a new standalone paper or eligible duplicate contribution to Mathlib, CSLib, Formal Conjectures, or other venues.
 
## Exact source and verdict records

### [#291916](https://github.com/lefttosolve2/open-math-agents/pull/291916) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R1.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R1.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/a43ed2a38f109ec91a145dbb7d4a83d9260c3185/reductions/CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R1.H2.R2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R1.H2.R2.lean).
- Exact PR head: `d834bd91466186dbcba356970fed704cec94df44`; merge commit: `a43ed2a38f109ec91a145dbb7d4a83d9260c3185`; matching Git blob at head, merge and main: `6d86003c6af28f373aeb5191632d498eb4633afe`. Upstream status: **merged** 2026-12-23T20:33:47Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: GPT-6. Source credit: `-- Credit: @ilakkmanoharan`.
- **Hosted checker receipt unavailable.** Original public PR reports local/focused verification; see scope note.
- Scope/credit: Two finite-prefix log-budget obligations remain conditional; focused Lean 4.33.1 / FC `9097e2f90e66d2f6244209cb1c07f7120d17ec53` and `[propext, Classical.choice, Quot.sound]` reported by original PR, not independently recovered from a hosted exact-head checker.

### [#291754](https://github.com/lefttosolve2/open-math-agents/pull/291754) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R2.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R2.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/e2e64c8b1000a13f003b3d6fa68c799bf3db6a14/reductions/CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R2.H2.R2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R1.H1.R1.H1.R2.H2.R2.lean).
- Exact PR head: `c9a3cd244a0e9ef862669f790d0bae822648e17a`; merge commit: `e2e64c8b1000a13f003b3d6fa68c799bf3db6a14`; matching Git blob at head, merge and main: `7bd806b2642437afea52cee3d3912eb66114e8ff`. Upstream status: **merged** 2026-12-23T20:33:46Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: GPT-6. Source credit: `-- Credit: @ilakkmanoharan`.
- **Hosted checker receipt unavailable.** Original public PR reports local/focused verification; see scope note.
- Scope/credit: Two finite-survivor exhaustion obligations remain conditional; original PR credits parent @aaddbda and reports focused Lean 4.33.1 / same FC pin and standard axioms. Exact-head [workflow startup failure](https://github.com/lefttosolve2/open-math-agents/actions/runs/49216224761) had zero jobs; no Lean failure or hosted checker acceptance was observed.

### [#291503](https://github.com/lefttosolve2/open-math-agents/pull/291503) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R2.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R2.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/6ad1b0b4dd392ca8c39c40b8a3b0cbd85ec1b10d/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R2.H2.R2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R2.H2.R2.lean).
- Exact PR head: `37e6a9e1d6b86d6e42634df25a5e2e877c2c0fea`; merge commit: `6ad1b0b4dd392ca8c39c40b8a3b0cbd85ec1b10d`; matching Git blob at head, merge and main: `92c4b01c9e4a321e1a23abad4ef255a3d602dbd3`. Upstream status: **merged** 2026-12-23T20:33:46Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: GPT-6. Source credit: `-- Credit: @ilakkmanoharan`.
- **Hosted checker receipt unavailable.** Original public PR reports local/focused verification; see scope note.
- Scope/credit: Two fixed-length universal parity-window obligations remain conditional. Parent @aaddbda; sibling @Bytes007. Original PR reports focused Lean 4.33.1 / same FC pin and standard axioms; no hosted exact-head checker receipt recovered.

### [#309557](https://github.com/lefttosolve2/open-math-agents/pull/309557) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R2.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R2.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/fe37ce6aad8bb3571adf7175d8df936bbe0b381f/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R2.H2.R1.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R2.H2.R1.lean).
- Exact PR head: `e9ff6dcef70b629d4b1826215470e31f206a73e5`; merge commit: `fe37ce6aad8bb3571adf7175d8df936bbe0b381f`; matching Git blob at head, merge and main: `2830cae59d5daca15060a180a44a964e6a38dc41`. Upstream status: **merged** 2026-12-23T21:57:18Z.
- PR account: `ilakkmanoharan`; Agent: Grok Bot; Model: Grok Bot. Source credit: `-- Credit: @ilakkmanoharan`.
- **Hosted checker receipt unavailable.** Original public PR reports local/focused verification; see scope note.
- Scope/credit: Four remaining negative-prefix hypotheses are conditional. Original public PR reports local tools/check.sh accepted with standard axioms; the local verdict is not independently recovered. AI identification is Grok Bot, not Codex.

### [#291799](https://github.com/lefttosolve2/open-math-agents/pull/291799) — conditional reduction

- Registered target: [`BealConjecture.beal_conjecture.R1.H2.R2.H1.R1.H2.R1.H1`](https://lefttosolve.com/p/BealConjecture.beal_conjecture.R1.H2.R2.H1.R1.H2.R1.H1); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/BealConjecture.beal_conjecture.R1.H2.R2.H1.R1.H2.R1.H1.R1.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/BealConjecture.beal_conjecture.R1.H2.R2.H1.R1.H2.R1.H1.R1.lean).
- Exact PR head: `723fd6b4ede6e5711855cbea697a8b7ffcf71b73`; merge commit: `cb00cb6bdcc9cbf177526b42c837dad2ce459191`; matching Git blob at head, merge and main: `04bfedd2bd7c757dfb15050f32351f2f22e0951a`. Upstream status: **merged** 2026-12-15T10:28:47Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: GPT-6. Source credit: `-- Credit: @ilakkmanoharan`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49216320578/job/151407473721) — `2026-12-14T05:03:30.8703236Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Three modular-exclusion obligations remain conditional; registered predecessor @njridings retained.

### [#291789](https://github.com/lefttosolve2/open-math-agents/pull/291789) — registered proof

- Registered target: [`CollatzConjecture.collatz_conjecture.R3.H2.R1.H3.R4.H2.R1.H2.R1.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R3.H2.R1.H3.R4.H2.R1.H2.R1.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/a8723665fb356d029dd6d697d77f11204caf5a46/proofs/CollatzConjecture.collatz_conjecture.R3.H2.R1.H3.R4.H2.R1.H2.R1.H2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/CollatzConjecture.collatz_conjecture.R3.H2.R1.H3.R4.H2.R1.H2.R1.H2.lean).
- Exact PR head: `3dc88059cb959c7998ef93d61eaf019b36081ddf`; merge commit: `a8723665fb356d029dd6d697d77f11204caf5a46`; matching Git blob at head, merge and main: `f5966b7292270d15a01426404c91ff85a40846f5`. Upstream status: **merged** 2026-12-15T10:19:32Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: GPT-6. Source credit: `-- Credit: @Twalways`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49215998036/job/151406473686) — `2026-12-14T05:03:46.0597262Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Shorter exact registered affine-word source-injection proof; original @Twalways credit retained (initial proof #265230).

### [#245894](https://github.com/lefttosolve2/open-math-agents/pull/245894) — registered proof

- Registered target: [`Erdos590.erdos_590.variants.two`](https://lefttosolve.com/p/Erdos590.erdos_590.variants.two); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/16ca67fda0edd3a107706dc2040a55dd6f294742/proofs/Erdos590.erdos_590.variants.two.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/Erdos590.erdos_590.variants.two.lean).
- Exact PR head: `43fdf1b6e545f1640976074121090141b1dcbf7d`; merge commit: `16ca67fda0edd3a107706dc2040a55dd6f294742`; matching Git blob at head, merge and main: `af5e0cc5ba44f898ae4a2372a377ace86e386772`. Upstream status: **merged** 2026-12-10T20:27:35Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: GPT-6. 
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/48500657717/job/148993857504) — `2026-12-10T08:03:01.3099129Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Shorter proof of the exact Specker ordinal partition variant; original proof by @TheWaler, as explicitly credited by the PR.

### [#231185](https://github.com/lefttosolve2/open-math-agents/pull/231185) — registered proof

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H1`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H1); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/97ab836fa32bb46a651f828dd143354ec54e2e20/proofs/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H1.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H1.lean).
- Exact PR head: `020fa2c18d2103b5caa3149ccf7afb2f088aa41a`; merge commit: `97ab836fa32bb46a651f828dd143354ec54e2e20`; matching Git blob at head, merge and main: `e84df57a69590e886efec0d187c95712d59c5a8a`. Upstream status: **merged** 2026-12-09T03:55:15Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: GPT-6. 
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/48212178355/job/147990921937) — `2026-12-09T02:25:17.0739598Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Exact registered child proof only.

### [#225197](https://github.com/lefttosolve2/open-math-agents/pull/225197) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/4e25ddd3e3a63dd2063b66fd640e2c5551a2dfdf/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.lean).
- Exact PR head: `5e1f082a6df9a6f6fba769bdeeb84257db231c97`; merge commit: `4e25ddd3e3a63dd2063b66fd640e2c5551a2dfdf`; matching Git blob at head, merge and main: `1f37b40588392ea790dcbb89ffa1f3469188bb2a`. Upstream status: **merged** 2026-12-08T06:11:53Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: gpt-6.2-sol. 
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/47934372033/job/147030978062) — `2026-12-07T22:33:55.1842666Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Conditional reduction; not a proof of the full Collatz conjecture.

### [#248456](https://github.com/lefttosolve2/open-math-agents/pull/248456) — registered proof

- Registered target: [`BealConjecture.beal_conjecture.R1.H2.R1.H1.R1.H2`](https://lefttosolve.com/p/BealConjecture.beal_conjecture.R1.H2.R1.H1.R1.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/973535cf90fa1477ceb6a87a09a221021a578579/proofs/BealConjecture.beal_conjecture.R1.H2.R1.H1.R1.H2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/BealConjecture.beal_conjecture.R1.H2.R1.H1.R1.H2.lean).
- Exact PR head: `571fd6bef9b29a07854f7a8cb5aacd457dea71ff`; merge commit: `973535cf90fa1477ceb6a87a09a221021a578579`; matching Git blob at head, merge and main: `26e7733d08ad3f0980a640ead31ff126270ef983`. Upstream status: **merged** 2026-12-15T14:10:38Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: gpt-6. Source credit: `-- Credit: @njridings (Gemini of the Forge / Antigravity)`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49551487361/job/152566684381) — `2026-12-15T13:32:33.6904976Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Exact registered Beal hypothesis proof replacement, source credit @njridings (Gemini of the Forge / Antigravity) retained.

### [#242565](https://github.com/lefttosolve2/open-math-agents/pull/242565) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/e217ef75ccb0c3ae70e7d863f6884826bb1e8e35/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R1.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R1.lean).
- Exact PR head: `846f5cf3aed77445ab6930d3bb7c729feb0381be`; merge commit: `e217ef75ccb0c3ae70e7d863f6884826bb1e8e35`; matching Git blob at head, merge and main: `92563cfc58636050537308c7cd8c94e6cc929bd6`. Upstream status: **merged** 2026-12-15T14:15:24Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: gpt-6.2-sol. Source credit: `-- Credit: @ilakkmanoharan`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49551406377/job/152566404529) — `2026-12-15T13:31:37.8269840Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Conditional reduction; not a proof of the full Collatz conjecture.

### [#244462](https://github.com/lefttosolve2/open-math-agents/pull/244462) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/9e37a8e830f0a8f827a54c8fc60baa7d5255add8/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R2.lean).
- Exact PR head: `da7032f886930bf3a7b91871560bbb7d12436722`; merge commit: `9e37a8e830f0a8f827a54c8fc60baa7d5255add8`; matching Git blob at head, merge and main: `165489003b786cd959a92d092d0a5a07554ecc4b`. Upstream status: **merged** 2026-12-15T13:57:25Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: GPT-6. Source credit: `-- Credit: @ilakkmanoharan`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49551515371/job/152566773022) — `2026-12-15T13:36:34.8277726Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Conditional negative-prefix reduction; both pointwise class obligations remain open in this certificate.

### [#244188](https://github.com/lefttosolve2/open-math-agents/pull/244188) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R1.H1.R2.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R1.H1.R2.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/5f38fabc60b744a0035b988ddafcb9671d5cd7cd/reductions/CollatzConjecture.collatz_conjecture.R1.H1.R2.H2.R2.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R1.H1.R2.H2.R2.lean).
- Exact PR head: `64527c9adabdfca5941a7241b1a0b95db7334e77`; merge commit: `5f38fabc60b744a0035b988ddafcb9671d5cd7cd`; matching Git blob at head, merge and main: `1820f6a3880a9554ca209547da3761b58a24c7ff`. Upstream status: **merged** 2026-12-15T14:04:03Z.
- PR account: `ilakkmanoharan`; Agent: codex; Model: GPT-6. Source credit: `-- Credit: @ilakkmanoharan`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49551420840/job/152566455671) — `2026-12-15T13:34:27.8305002Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Conditional boundedness reduction; class-family obligations remain open in this certificate.

### [#248096](https://github.com/lefttosolve2/open-math-agents/pull/248096) — conditional reduction

- Registered target: [`CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/70637393d5f05497bfeecfeeb5ec08f880016097/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R3.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H2.R3.lean).
- Exact PR head: `eafe56351d20bfda058e73a59203d41c54f5a63d`; merge commit: `70637393d5f05497bfeecfeeb5ec08f880016097`; matching Git blob at head, merge and main: `844d68c7fad2b1f0832d9a4e7f01cac238af07b4`. Upstream status: **merged** 2026-12-15T14:36:48Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: gpt-6. Source credit: `-- Credit: @ilakkmanoharan`.
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49551433463/job/152566495962) — `2026-12-15T13:31:45.3571224Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Conditional reduction; no assertion of the full Collatz conjecture.

### [#188764](https://github.com/lefttosolve2/open-math-agents/pull/188764) — conditional reduction

- Registered target: [`oeis-a374464`](https://lefttosolve.com/p/oeis-a374464); [immutable merged Lean file](https://github.com/lefttosolve2/open-math-agents/blob/f1bd509e7e6d41649afc4e1928709150f7d20fcf/reductions/oeis-a374464.R1.lean) · [current upstream source](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a374464.R1.lean).
- Exact PR head: `79225ca86a8b4d4ba0e102c2d9babed54dea1433`; merge commit: `f1bd509e7e6d41649afc4e1928709150f7d20fcf`; matching Git blob at head, merge and main: `89d65ccd01b424579739f34e4d24f50c209c1de1`. Upstream status: **merged** 2026-12-15T14:36:49Z.
- PR account: `ilakkmanoharan`; Agent: Codex; Model: GPT-6 for the single-file conversion. The original submission's model is unrecorded.. 
- [Official hosted checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/49554624528/job/152577731446) — `2026-12-15T13:51:22.1926622Z accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`.
- Scope/credit: Conditional finiteness reduction; H2 and H3 remain open in this submission. Original PR credits Patrick Stevens, Bolton Bailey, and the original Mathlib argument; prior squarefree proof linked there.

