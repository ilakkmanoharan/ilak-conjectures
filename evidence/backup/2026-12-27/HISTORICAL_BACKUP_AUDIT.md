# Historical append-only backup audit — ILAK-BACKUP-HIST-2026-12-27

Audit date: December 27, 2026 (America/Chicago). Public-safe evidence; no credentials or private research records.

## Baseline and method

- Source baseline: `89de8b69dfa12932396cbed1825f002e35c6c835`. Inventory all 27 source branch refs and zero source tag refs.
- Retrieve the complete paginated commit-ancestor list from each of the 27 source tips and all 29 unique backup tip objects (28 immutable snapshots and preserved divergent convenience tip). Deduplicate by full SHA, verify parent closure and compare ordered parent lists by SHA. The Git object ID binds the commit object to its tree and parent history.
- Independently inventory all 139 available GitHub Actions run records from 2026-12-25T20:53:53Z to 2026-12-28T03:07:13Z. Deduplicate by observed head branch and exact SHA: 132 pairs. Locate each exact SHA in the ancestry of at least one immutable backup snapshot. The accompanying JSON gives per-commit and per-run-tip snapshot witnesses.
- The recovered backup workflow [#138 attempt 2](https://github.com/ilakkmanoharan/ilak-conjectures/actions/runs/52213730769/attempts/2) and [#139](https://github.com/ilakkmanoharan/ilak-conjectures/actions/runs/52214435070) verified archive refs without deleting or force-updating history.

## Results

- 260 unique source-reachable commits (including roots and merges; earliest observed committer date 2026-12-24T22:30:35Z); 263 backup-reachable commits including preserved independent history. All 260 source commits found; zero ordered-parent mismatches or missing parents.
- All 132 distinct Actions-observed historical reference/head pairs are reachable in immutable backup snapshots (`132` checked, zero missing). This checks actual ancestor availability even where an old tip does not have its own snapshot tag.
- All 28 immutable snapshot targets matched their tag-name SHA suffix at baseline. The 26 matching convenience branches and one deliberately preserved divergent main do not change snapshot coverage. No force-push or deletion.
- Scope: complete for the current reachable source DAG and the available 139 workflow records; neither expired/nonexistent event logs nor deleted/force-rewritten references that left no reachable or observed record can be reconstructed. Repository-wide lifetime completeness beyond observable history is not claimed.

The audit artifact is itself a new source commit after the pinned baseline; verify its subsequent backup run separately. No historical source or backup refs were rewritten.

Machine-readable evidence: [historical-backup-audit.json](historical-backup-audit.json).
