# Two independently developed Yang–Mills H2 certificates — original verification evidence

**Ilakkuvaselvi Manoharan (@ilakkmanoharan), independent researcher.**

Published on 25 December 2026 with the author's authorization. These are exact copies of the private proof blobs verified on December 22, not reconstructed proofs or upstream submissions. Original checker output is transcribed below from private GitHub Actions jobs; those links require repository access. The public Lean files are the original byte-for-byte sources (Git blob hashes confirmed against private originals and backups). This is a record of earlier private development and checker acceptance, not a claim of earlier public submission, exclusivity, copied work, a mass-gap solution, or independent third-party review. The competing public contributors deserve credit for their own submissions. The source retains its original attribution, including William7743's cosine-escape method in the second proof.

## Single-field spectral-band exclusion

- Exact target: `wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.H2`.
- [Public unchanged proof](https://github.com/ilakkmanoharan/ilak-conjectures/blob/1e000b2475a2f6ca4b88a53d4664d48a29abc5fb/research/yang-mills-wilson-2026-12-24/h2-certificates/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H1.R1.H2.lean) — Git blob `e8298596b1931928f950d426c2d790ce0d2a6486`.
- Original private [PR #77](https://github.com/ilakkmanoharan/LemmaPilot/pull/77), commit `f27bb3c980a9e7f1b1eba582f62888ebbdb9449d`. Staged parent blob `a4eaf9bf7adf6d297e5b9292939a5f439f6bcfc8`, pinned upstream `131ac18028d7908b1ea31ad553b348a41f5e78af`.
- [Original official-checker replay](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51131781523/job/157904112472): 2026-12-22T18:14:07.9020525Z (UTC), before the parent merged; exact staged parent was checked first. 
- [Merged official parent #333550](https://github.com/lefttosolve2/open-math-agents/pull/333550) merged 2026-12-25T18:49:25Z (UTC).
- [Post-merge exact-file checker replay](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51832672168/job/160244888535): 2026-12-25T19:03:45.4923650Z (UTC), private commit `8d9e1e0764e50be62e5698847d24a59a6aff4b90`, same proof blob.
- [Other contributor's official PR #368505](https://github.com/lefttosolve2/open-math-agents/pull/368505) by @MonMothma1ABY, opened 2026-12-25T19:02:00Z (UTC), merged 2026-12-25T20:38:00Z when inspected December 25. No additional overlapping official PR was filed for this certificate.

Original checker result (exact selected verdict fields from the job, not a raw job-log export):

```json
{
  "timestamp": "2026-12-22T18:14:07.9020525Z",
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
  "log": "OMA guard: ok\nOMA_AUDIT_7cab3258be821a450ca42d5d6b0d235a\n'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]"
}
```

Post-merge checker result (same exact selected verdict fields):

```json
{
  "timestamp": "2026-12-25T19:03:45.4923650Z",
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

## Orthogonal-sector Fourier escape

- Exact target: `wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.H2`.
- [Public unchanged proof](https://github.com/ilakkmanoharan/ilak-conjectures/blob/df58689f98836cb0b11cd66a744a868f5f9ff923/research/yang-mills-wilson-2026-12-24/h2-certificates/wpc-yang-mills-existence-and-mass-gap.R1.H2.R1.H2.R1.H2.R1.H2.lean) — Git blob `4d34bc2664c9a14c23d6dfcddce34d35dbacf2ec`.
- Original private [PR #78](https://github.com/ilakkmanoharan/LemmaPilot/pull/78), commit `25d52f558f0e5702d3371a1990bcaa21437c3fc1`. Staged parent blob `5639d3bd8da7831e5ddb1cfca385f4a8435a1298`, pinned upstream `131ac18028d7908b1ea31ad553b348a41f5e78af`.
- [Original official-checker replay](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51134931612/job/157917237729): 2026-12-22T18:30:35.5277390Z (UTC), before the parent merged; exact staged parent was checked first. 
- [Merged official parent #336178](https://github.com/lefttosolve2/open-math-agents/pull/336178) merged 2026-12-25T20:20:54Z (UTC).
- [Post-merge exact-file checker replay](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51844434783/job/160282467089): 2026-12-25T20:41:06.6374052Z (UTC), private commit `f26c59db1f61eea230f69993c19b2dc46466a4b4`, same proof blob.
- [Other contributor's official PR #369410](https://github.com/lefttosolve2/open-math-agents/pull/369410) by @EugeneDraitsev, opened 2026-12-25T21:11:16Z (UTC), open and unmerged when inspected December 25. No additional overlapping official PR was filed for this certificate.

Original checker result (exact selected verdict fields from the job, not a raw job-log export):

```json
{
  "timestamp": "2026-12-22T18:30:35.5277390Z",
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
  "log": "OMA guard: ok\nOMA_AUDIT_0e5b5f7427af3d802116378045b31449\n'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]"
}
```

Post-merge checker result (same exact selected verdict fields):

```json
{
  "timestamp": "2026-12-25T20:41:06.6374052Z",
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

## Reproduction and scope

Use the registered parent reduction and pinned LeftToSolve official checker workflow, in an authorized checkout of [open-math-agents](https://github.com/lefttosolve2/open-math-agents). Each file defines `OMA.solution` for its own exact target. Run the checker separately on each source at the corresponding historical compatible upstream revision; do not submit either as a duplicate or treat the archive as a new upstream acceptance. Both recorded results say `kernel accepted; axioms within propext, Classical.choice, Quot.sound`, with empty error arrays. Their conclusions discharge analytic subhypotheses, not the remaining Yang–Mills physical hypotheses or the full mass-gap problem. The original private records remain available to authorized reviewers for provenance verification.
