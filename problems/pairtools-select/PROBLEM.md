# Speed up Pairtools streaming selection

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/pairtools-select/<github-handle>-<n>.patch`.
2. From the repository root, run `tools/run_ci_local.sh candidate pairtools-select path/to/entry.patch` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Speed up projected .pairs output when a condition discards most rows. Submit one `.patch` file here, in Solved One, against the [pinned upstream commit](https://github.com/open2c/pairtools/tree/677b90858a36305d5092a02ed314b319f0a7eb34). Edit only `pairtools/cli/select.py`, `pairtools/lib/select.py`. Upstream pull requests do not enter this challenge. Name the file `submissions/pairtools-select/<github-handle>-<n>.patch`.

<!-- current:start -->
Current best: **1.616× speedup over the pin** · @rpinho (recorded on Ubuntu 24.04). [Patch](best/rpinho-289.patch)
<!-- current:end -->

I submitted the current patch in [open2c/pairtools #289](https://github.com/open2c/pairtools/pull/289). The [patch source](https://github.com/open2c/pairtools/commit/e965b9f505a40457c319c639961e143663ac47b3) was first proposed on 2026-11-26. Credit to the pairtools contributors who wrote and maintained the pinned implementation. The source patch retains the upstream [license](LICENSE).

The benchmark selects long-range uniquely mapped pairs from 240,000 synthetic records with seed-dependent pair types and distances and removes two optional trailing columns. See [the workload](benchmark.py).

CI checks one warm-up and times 11 shuffled blocks. Each block uses the same seeded workload for every version and starts a fresh process for each sample. The full ordered result file, including the projected header, must match the pin byte for byte. CI also runs pinned upstream tests. The incumbent must take more than 1.05 times as long as the submission in at least 10 of 11 timed blocks. The displayed score is the median of the paired pin-to-submission ratios.

## What CI checks

CI measures the stated workload against the pinned implementation and the incumbent on the same runner. Its equivalence checks cover the workload outputs and the named test cases. Behavior on other inputs remains outside this benchmark.
