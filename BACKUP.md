# Private append-only backup

Source: [ilak-conjectures](https://github.com/ilakkmanoharan/ilak-conjectures). Destination: [Ilak-conjectures-backup](https://github.com/ilakkmanoharan/Ilak-conjectures-backup) (private).

The [GitHub Actions workflow](.github/workflows/sync-private-backup.yml) captures every observed source branch/tag tip, including the before and after commit/object identifiers from push events. Immutable snapshot tags take the form `backup-snapshots/v1/<SHA256(source ref)>/<Git object ID>`. A snapshot stores the exact Git object, its history and its tree; an earlier file version remains recoverable even when the current source branch removes that path. Mirror branches advance only by fast-forward; deleted/reused branch names, divergent tips, moved tags and reserved tag names never cause deletion/force updates in the backup. In a divergence, the new source tip is captured in its immutable snapshot and the convenient mirror ref is intentionally left untouched.

- New source branches based on main inherit the push workflow. Add the identical workflow to existing active research branches to make their pushes trigger immediately; scheduled reconciliation on main runs every six hours and captures currently visible refs even if a push does not trigger Actions (e.g. automation using the source repository's GITHUB_TOKEN).
- Source repository secret: `ILAK_CONJECTURES_BACKUP_TOKEN` — a fine-grained HTTPS credential scoped solely to the private backup, with Contents and Workflows read/write (Metadata read). No raw credential belongs in any file, URL or log. Rotate before expiry.
- The workflow verifies all expected immutable snapshot refs by object ID; an inaccessible push-event object fails the job explicitly. A missed, overwritten transient ref that GitHub never triggers a workflow for cannot be guaranteed recoverable by scheduled catch-up.
- No `git push --mirror`, force pushes, deletion refspecs, or remote pruning. A direct human action with write access could still delete refs; this is an append-only **sync policy**, not a hardware/administrator-enforced WORM store.
- This copies Git objects and history, not GitHub issues, PR conversations, release assets, LFS storage, or submodule repositories. Extend the backup separately if these become requirements.
- The workflow only runs in the exact source repository; copied workflow jobs in the private backup itself are skipped.

## Verification

Run `bash scripts/test-backup-sync.sh` with Git, Bash and Python 3 installed. The test extracts the exact Bash body from the workflow, executes it with temporary local bare repositories, and independently checks first copy, annotated tags, fast-forward, source-file and branch deletion retention, divergent force push, tag reuse, and identical replay. No network or token is used by the regression test. For the live backup verify a green workflow run on the source [Actions page](https://github.com/ilakkmanoharan/ilak-conjectures/actions/workflows/sync-private-backup.yml) and compare the destination Git object IDs against the source; do not treat the local tests alone as a successful remote backup.

## Recovery

The workflow logs the exact source ref and each snapshot tag. To recover a version, clone the private backup, inspect the intended immutable ref and check out the relevant commit or copy the needed file. Keep all historical snapshot refs; avoid destructive resets, tag deletion, history rewriting, or pruning.
