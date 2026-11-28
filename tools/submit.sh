#!/usr/bin/env bash
# Verify a witness locally, then push one new submission branch and open its PR.
set -euo pipefail
if [[ $# -ne 2 ]]; then
    echo "Usage: tools/submit.sh <slug> <file>" >&2
    exit 2
fi
python="${PYTHON:-python3}"
slug="$1"
source_file="$("$python" -c 'from pathlib import Path; import sys; print(Path(sys.argv[1]).absolute())' "$2")"
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
if [[ -n "$(git status --porcelain)" ]]; then
    echo "Start from a clean checkout." >&2
    exit 1
fi

origin="$(git remote get-url origin)"
case "$origin" in
    https://github.com/*) remote_repo="${origin#https://github.com/}" ;;
    git@github.com:*) remote_repo="${origin#git@github.com:}" ;;
    ssh://git@github.com/*) remote_repo="${origin#ssh://git@github.com/}" ;;
    *) echo "Set origin to the GitHub repo or your GitHub fork." >&2; exit 1 ;;
esac
remote_repo="${remote_repo%.git}"
repos="$(gh repo view "$remote_repo" --json nameWithOwner,parent \
    --jq '[.nameWithOwner, (.parent.nameWithOwner // .nameWithOwner)] | @tsv')"
IFS=$'\t' read -r remote_repo target <<< "$repos"
login="$(gh api user --jq .login)"
[[ "$target" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]]
[[ "$login" =~ ^[A-Za-z0-9]([A-Za-z0-9-]{0,37}[A-Za-z0-9])?$ ]]
upstream_head="$(gh api "repos/$target/git/ref/heads/main" --jq .object.sha)"
if [[ "$(git rev-parse HEAD)" != "$upstream_head" ]]; then
    echo "Check out the current upstream main commit, then retry." >&2
    exit 1
fi

tools/run_ci_local.sh candidate "$slug" "$source_file"
serial="$(date -u +%s)"
branch="submission/$slug/$login-$serial"
extension="${source_file##*.}"
destination="submissions/$slug/$login-$serial.$extension"
git switch -c "$branch"
mkdir -p "submissions/$slug"
cp -- "$source_file" "$destination"
git add -- "$destination"
git commit -m "Submit $slug witness" -- "$destination"
git push -u origin "$branch"
printf -v body 'Submission: `%s`. Local verifier passed.' "$destination"
if [[ "$remote_repo" != "$target" ]]; then
    gh api --method POST "repos/$target/pulls" \
        -f base=main -f head="${remote_repo%%/*}:$branch" -f head_repo="${remote_repo#*/}" \
        -f title="Submit $slug witness" -f body="$body" --jq .html_url
else
    gh pr create --repo "$target" --base main --head "$branch" \
        --title "Submit $slug witness" --body "$body"
fi
