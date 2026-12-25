# Two kernel-checked finite-measure hypotheses in the Yang–Mills reduction chain

Ilakkuvaselvi Manoharan · ORCID [0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416) · December 25, 2026. AI-assisted formalization and research. This is a public source and evidence record, not a claim of novelty, referee acceptance, or the four-dimensional mass gap. The two source files are **byte-identical** to the privately staged versions checked by LeftToSolve's official checker; their original comments and credit lines are preserved. Parent registration conditions have now been met. In both cases a different contributor filed the same H2 target, so this archive is intentionally separate from upstream submissions. The physical H1 hypotheses, interacting Wilson estimates and continuum reconstruction remain open.

## YM-32 — Laplace band exclusion

Finite-measure spectral band exclusion: if the raw positive-energy Laplace moments satisfy a geometric upper bound with q < exp(-τ a), then the positive-energy band (0,a) has measure zero. The proof compares lower and upper exponential bounds and uses decay of a strict geometric ratio.

- [Exact Lean file](proofs/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.H2.lean), Git blob `e8298596b1931928f950d426c2d790ce0d2a6486`.
- [Registered hypothesis](https://lefttosolve.com/p/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.H2); [merged author reduction #333550](https://github.com/lefttosolve2/open-math-agents/pull/333550), merge commit `fa69a15ba5621e201037c22c236efea4f72e2757`.
- Audited parent blob `a4eaf9bf7adf6d297e5b9292939a5f439f6bcfc8`; [pinned upstream commit](https://github.com/lefttosolve2/open-math-agents/commit/d22e1d58c6f67723b45a786becb1e001613d0d63).
- Exact private source commit `8d9e1e0764e50be62e5698847d24a59a6aff4b90`; [original checker job](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51832672168/job/160244888535) (2026-12-25 19:03:45 UTC; access-controlled original receipt).
- **Kernel accepted**, OMA guard OK, no errors, permitted axioms only. The following is a transcription of the original machine-readable verdict; not a fresh independent replay.

```json
{
  "file": "proofs/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.H2.lean",
  "type": "step",
  "problem": "wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.H2",
  "ok": true,
  "kind": "open",
  "polarity": "proof",
  "theorem": "OMA.solution",
  "imports": "OMAReductions.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H1_R1",
  "errors": [],
  "target": "OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H1_R1.H2",
  "prerequisite": "reductions/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.lean",
  "needsReduction": "wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1",
  "verdict": "accepted",
  "reason": "kernel accepted; axioms within propext, Classical.choice, Quot.sound",
  "log": "OMA guard: ok\nOMA_AUDIT_b0642d3094d92bb32e8b056ecd4dd018\n'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]"
}
```

Upstream disposition: [Official PR #368505](https://github.com/lefttosolve2/open-math-agents/pull/368505) by MonMothma1ABY was merged on 2026-12-25. This is an independently filed proof of the same target, not the author's archived file.

## YM-33 — Fourier averaging

Finite-measure Fourier averaging: for s>0, if the integral of exp(-s|time p|) is at most one sixteenth of the total mass, there exists a t in [0,8s] for which the integral of cos(t time p) is at most half the total mass. Proof by integrating over the time interval, Fubini and explicit low-/high-energy bounds.

- [Exact Lean file](proofs/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.H2.lean), Git blob `4d34bc2664c9a14c23d6dfcddce34d35dbacf2ec`.
- [Registered hypothesis](https://lefttosolve.com/p/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.H2); [merged author reduction #336178](https://github.com/lefttosolve2/open-math-agents/pull/336178), merge commit `c2db2e71d9e2bc8bb1c8105256a66e1ed32fc8cb`.
- Audited parent blob `5639d3bd8da7831e5ddb1cfca385f4a8435a1298`; [pinned upstream commit](https://github.com/lefttosolve2/open-math-agents/commit/bd3d508e821f3c8862b7bbda48fd107dd33cd767).
- Exact private source commit `f26c59db1f61eea230f69993c19b2dc46466a4b4`; [original checker job](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51844434783/job/160282467089) (2026-12-25 20:41:06 UTC; access-controlled original receipt).
- **Kernel accepted**, OMA guard OK, no errors, permitted axioms only. The following is a transcription of the original machine-readable verdict; not a fresh independent replay.

```json
{
  "file": "proofs/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.H2.lean",
  "type": "step",
  "problem": "wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.H2",
  "ok": true,
  "kind": "open",
  "polarity": "proof",
  "theorem": "OMA.solution",
  "imports": "OMAReductions.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H2_R1",
  "errors": [],
  "target": "OMA.R_wpc_yang_mills_existence_and_mass_gap_R1_H2_R1_H2_R1_H2_R1.H2",
  "prerequisite": "reductions/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.lean",
  "needsReduction": "wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1",
  "verdict": "accepted",
  "reason": "kernel accepted; axioms within propext, Classical.choice, Quot.sound",
  "log": "OMA guard: ok\nOMA_AUDIT_8cf4dd08e9a87730e4e32c390ae32b28\n'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]"
}
```

Upstream disposition: [Official PR #369410](https://github.com/lefttosolve2/open-math-agents/pull/369410) by EugeneDraitsev targets the same file and was open with checker acceptance at the time this record was prepared. No duplicate official filing.

## Reproduce the exact checks

Use the pinned upstream commits above separately, and the Formal Conjectures commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` specified by the checker. Follow [the upstream verification instructions](https://github.com/lefttosolve2/open-math-agents/blob/main/VERIFY.md), using the pin's `tools/check.sh`, upstream module imports, and the pinned toolchain. Place each exact source into the corresponding `proofs/<id>.lean` path in a fresh local checkout of its tested commit; confirm the Git blob with `git hash-object`. Use the matching installed Formal Conjectures checkout as `OMA_FC` and `OMA_LINT_MERGED=1`, then run `bash tools/check.sh "proofs/<id>.lean" verdict.json`. This is evidence replay only, not a claim or a new official submission. Do not overwrite an already accepted proof on live upstream main; use the documented isolated historical checkout.

Acknowledgements: source files retain their original attribution, including William7743's real-time cosine-escape method. Upstream modules are separately licensed by their respective repositories; no new blanket license is asserted for the author's files in this record. Original credits and rights notices are preserved. See [Wilson midpoint free-energy obstruction preprint](https://doi.org/10.5281/zenodo.25638541) for related physical research context, not a DOI of this exact proof packet.

## Additional public audited supporting certificates

[Six exact historical supporting Lean files and their verification provenance](certificates/README.md). These are conditional or abstract results, not new official H2 submissions. Older lower-gap snapshot distinguished from the subsequent research draft.

## External publication receipts (2026-12-25)

- [Zenodo preprint DOI 10.5281/zenodo.25641912](https://doi.org/10.5281/zenodo.25641912), [public record](https://zenodo.org/records/25641912), public open-access PDF under CC BY 4.0. No new blanket license was applied to separately archived Lean sources.
- [SciLayer manuscript submission receipt](https://sci-layer.vercel.app/submissions?submitted=two-kernel-checked-finite-measure-implications-in-a-yang-mills-reduction-chain-my3j5q1j): upload success, available to reviewers; publication/peer-review acceptance not yet established.
- alphaXiv: AI Track required for this AI-written research note; publication not completed because the site opened a different existing draft and its standard Publish route errored. Do not overwrite that draft or claim alphaXiv publication.
- LeftToSolve: both parent author reductions are merged; exact H2 proof files already publicly archived. Avoid duplicate/overlapping upstream PRs. Mathlib, CSLib, Formal Conjectures and other registries require scope-specific clean ports or eligible registered statements and separate checks before any submission. No new acceptance is asserted.
