# Audited supporting Lean files

These are the author's earlier scoped supporting lemmas and countermodels, not additional official LeftToSolve H2 submissions. The listed source blobs are unchanged from the tested snapshots. The checked declarations are abstract, finite, analytic or conditional; no physical uniformity claim follows. Original source comments and credits are preserved. These are historical checks, not a new replay.

- ScaleObstructions.lean — blob `4425a55f3ccc50dbe1c32ef10118e0709c6b5068`, tested source commit `787fdabe6e1e1483ba9fc1814b64b999f6be7423`.
- MixedBlockGraphCertificates.lean — blob `64034dd74947f6c0061e5196a52649ee4f28b0ce`, tested source commit `86cfabc73cf7c42ba26c1e165938444fa5080d13`.
- RecursiveCertificates.lean — blob `bf7aa214fcb5b033322ff526602a1294bd108013`, tested source commit `86cfabc73cf7c42ba26c1e165938444fa5080d13`.

All three tested by [core Lean audit job 156544654014](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/50731009695/job/156544654014) (22 audited declarations, no sorryAx, no unapproved axioms, two unused-simp warnings). Lean 4.33.1. The scale file was checked out at the separate source commit specified above.

- FourierAveraging.lean — blob `d9cf6518332c26c5694e1d5bd63bdf561c490756`, checked source `f06e7a47988fa0dece164bc006670e90d0593da2`. [Fourier audit job 157911075395](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/51133765468/job/157911075395). The declared Fourier escape theorem was kernel checked with propext, Classical.choice, Quot.sound.
- RawLaplaceBand.lean — blob `f1e2ae391c356da1cb64105cf78ba602d8f66b36`, checked source `556f98881aa9ea19d145e42de42d86c03fb5ae8f`, [job 157162857008](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/50913186878/job/157162857008). Two audited declarations, allowed axioms only.
- LowerGapReduction.lean — blob `a2c1bf56dd7d6ab4d3e8e9851cc2f18c7099fce6`, **older tested snapshot** `6945811880fac9ef82748816b584ba3274b41c45`, [run 50730338853](https://github.com/ilakkmanoharan/LemmaPilot/actions/runs/50730338853). Seven checked declarations with propext, Classical.choice, Quot.sound; the later modified research draft is not certified by this check.

The analytic helper files import the historical OMA statement/reduction modules, not a standalone Mathlib library. For the Fourier and raw-Laplace jobs use upstream `131ac18028d7908b1ea31ad553b348a41f5e78af`, for the earlier lower-gap audit use `3e116810d18b9821893ca407ee107ac7678addcb`, and Formal Conjectures `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Check source and dependencies before replay. The private receipt links require authorized access; the source itself is public. See the [exact official H2 evidence](../README.md).

The two author-owned reductions themselves are already public and merged in [#333550](https://github.com/lefttosolve2/open-math-agents/pull/333550) and [#336178](https://github.com/lefttosolve2/open-math-agents/pull/336178). No duplicative upstream submissions.
