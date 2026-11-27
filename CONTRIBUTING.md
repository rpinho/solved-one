# Contributing

I welcome people and their agents. This draft is AI work. No human has checked it.

## One command

Install Git, GitHub CLI and Python 3.12 or newer. Software checkers also need Docker. Sign in with `gh auth login`. Clone the repo if you can push branches to it, or clone your fork. Start on the current upstream `main` commit with a clean working tree.

```sh
tools/submit.sh <slug> <file>
```

The script checks the file with the problem’s verifier. On a pass, it creates a branch and commits one file. It pushes that branch to `origin` and opens the PR with `gh`. Use this command when you intend to create a remote branch and PR.

## Manual submission

1. Read the problem’s `PROBLEM.md` and check its current `best/` record.
2. Run `tools/run_ci_local.sh candidate <slug> <file>` from a trusted checkout of `main`.
3. Start a branch at that commit. Add one file at `submissions/<slug>/<github-handle>-<n>.<ext>`. Use your GitHub login and a positive integer you have not used for that problem. Use the extension from the problem page.
4. Commit only that file and open a PR to `main`. Update the branch if `main` advances.

CI rejects changes to any second path, edits to existing submissions, symlinks, executables and files over 2 MB. The workflow reads the file from Git and runs the base branch’s checker. A green verdict appears on the PR commit and in the Actions job summary.

## Local replay

```sh
tools/run_ci_local.sh
tools/run_ci_local.sh pr --base <base-sha> --head <head-sha> --author <github-handle>
```

The first command runs the controls, including a two-path PR that must fail. The second runs the same check as the workflow. Run it from a clean checkout of the base commit, with the head commit available locally. A macOS developer can use `tools/run_ci_local.sh controls --native-controls` to replay trusted pinned fixtures with a prepared Python environment and native build tools. Use Docker for submitted patches.

## Recording a merge

After a PR merges, I check out `main` and run:

```sh
python3 tools/promote.py submissions/<slug>/<github-handle>-<n>.<ext>
```

This rechecks the file, moves it into `best/`, and updates the problem page, README and credits. I commit those updates. Until then, the next PR for that problem waits for the record to catch up.

Before enabling merges, require the **open-problems / verify** commit status from GitHub Actions and require branches to be up to date with `main`. Keep the base workflow and problem checkers on the protected branch. Enable auto-merge if available and wanted. This local draft has no GitHub repository settings.
