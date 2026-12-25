#!/usr/bin/env bash
set -euo pipefail
repo_root=$(cd "$(dirname "$0")/.." && pwd)
sync=$(mktemp)
python3 - "$repo_root/.github/workflows/sync-private-backup.yml" "$sync" <<'PYSCRIPT'
from pathlib import Path
import sys
text=Path(sys.argv[1]).read_text()
body=text.split("        run: |\n",1)[1]
lines=body.splitlines()
# omit the GitHub Actions credential preflight; local tests use file-backed remotes
assert "BACKUP_TOKEN" in lines[0]
Path(sys.argv[2]).write_text("\n".join(x[10:] if x else "" for x in lines[1:])+"\n")
PYSCRIPT
temp=$(mktemp -d)
trap 'rm -rf "$temp"; rm -f "$sync"' EXIT
git init -q --bare "$temp/source.git"
git init -q --bare "$temp/backup.git"
git init -q -b main "$temp/work"
cd "$temp/work"
git config user.name "Backup Test"
git config user.email backup-test@example.invalid
git remote add origin "$temp/source.git"
echo original > original.txt
git add original.txt
git commit -qm 'initial'
first=$(git rev-parse HEAD)
git push -q origin main
git branch research/test
git push -q origin research/test
git tag -a signed-shape -m "annotated tag"
tag_oid=$(git rev-parse signed-shape)
git push -q origin signed-shape
export SOURCE_URL="$temp/source.git" BACKUP_URL="$temp/backup.git"
export EVENT_NAME=push EVENT_REF=refs/heads/main EVENT_BEFORE=0000000000000000000000000000000000000000 EVENT_AFTER="$first"
bash "$sync" >/dev/null
snapshot() {
  local hash
  hash=$(printf '%s' "$1" | sha256sum | cut -d' ' -f1)
  git --git-dir="$temp/backup.git" rev-parse "refs/tags/backup-snapshots/v1/$hash/$2"
}
[[ $(snapshot refs/heads/main "$first") == "$first" ]]
[[ $(snapshot refs/tags/signed-shape "$tag_oid") == "$tag_oid" ]]
[[ $(git --git-dir="$temp/backup.git" rev-parse refs/heads/main) == "$first" ]]
git rm -q original.txt
echo new > new.txt
git add new.txt
git commit -qm 'delete previous file in source'
second=$(git rev-parse HEAD)
git push -q origin main
export EVENT_BEFORE="$first" EVENT_AFTER="$second"
bash "$sync" >/dev/null
# File removed in newest source view retained by immutable first snapshot.
[[ $(git --git-dir="$temp/backup.git" show "$first:original.txt") == original ]]
[[ $(snapshot refs/heads/main "$second") == "$second" ]]
[[ $(git --git-dir="$temp/backup.git" rev-parse refs/heads/main) == "$second" ]]
git push -q origin :research/test
export EVENT_REF=refs/heads/research/test EVENT_BEFORE="$first" EVENT_AFTER=0000000000000000000000000000000000000000
bash "$sync" >/dev/null
[[ $(git --git-dir="$temp/backup.git" rev-parse refs/heads/research/test) == "$first" ]]
# Divergent main tip and reused annotated tag never overwrite their former backup refs.
git checkout -q --detach "$first"
echo diverged > diverged.txt
git add diverged.txt
git commit -qm 'divergent source'
third=$(git rev-parse HEAD)
git push -q --force origin HEAD:main
git tag -fa signed-shape -m "different annotated tag"
new_tag=$(git rev-parse signed-shape)
git push -q --force origin signed-shape
export EVENT_REF=refs/heads/main EVENT_BEFORE="$second" EVENT_AFTER="$third"
bash "$sync" >/dev/null
[[ $(snapshot refs/heads/main "$third") == "$third" ]]
[[ $(snapshot refs/tags/signed-shape "$new_tag") == "$new_tag" ]]
[[ $(git --git-dir="$temp/backup.git" rev-parse refs/heads/main) == "$second" ]]
[[ $(git --git-dir="$temp/backup.git" rev-parse refs/tags/signed-shape) == "$tag_oid" ]]
before=$(git --git-dir="$temp/backup.git" show-ref | sort)
bash "$sync" >/dev/null
after=$(git --git-dir="$temp/backup.git" show-ref | sort)
[[ "$before" == "$after" ]]
echo 'PASS: initialization, annotated tags, fast-forward update, deleted file retention, branch deletion retention, force-push preservation, retag preservation, idempotent replay.'
