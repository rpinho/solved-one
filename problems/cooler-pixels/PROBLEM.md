# Speed up stored Cooler pixel queries

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/cooler-pixels/<github-handle>-<n>.patch`.
2. From the repository root, run `tools/run_ci_local.sh candidate cooler-pixels path/to/entry.patch` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Speed up `Cooler.matrix(as_pixels=True, ignore_index=False)` for stored pixels. Submit one `.patch` file here, in Solved One, against the [pinned upstream commit](https://github.com/open2c/cooler/tree/6a041d9c7a24e6589c156fe5b3054d433c4b3103). Edit only `src/cooler/api.py`, `src/cooler/core/_rangequery.py`. Upstream pull requests do not enter this challenge. Name the file `submissions/cooler-pixels/<github-handle>-<n>.patch`.

<!-- current:start -->
Current best: **23.118× speedup over the pin** · @rpinho (recorded on Ubuntu 24.04). [Patch](best/rpinho-547.patch)
<!-- current:end -->

I submitted the current patch in [open2c/cooler #547](https://github.com/open2c/cooler/pull/547). The [patch source](https://github.com/open2c/cooler/commit/9d027d5e14d9701c4a18658843d3471c3e985bab) was first proposed on 2026-11-18. Credit to [Nezar Abdennur, Leonid Mirny](https://github.com/open2c/cooler/blob/6a041d9c7a24e6589c156fe5b3054d433c4b3103/README.md) and the Cooler contributors who wrote and maintained the pinned implementation. The source patch retains the upstream [license](LICENSE).

The benchmark queries 80 windows from a synthetic sparse, three-chromosome file. The selected path returns only explicitly stored pixels. See [the workload](benchmark.py).

CI checks one warm-up and times 11 shuffled blocks. Each block uses the same seeded workload for every version and starts a fresh process for each sample. The four ordered arrays for each window, including the original row index, must match the pin in dtype, shape and bytes. CI also runs pinned upstream tests. The incumbent must take more than 1.05 times as long as the submission in at least 10 of 11 timed blocks. The displayed score is the median of the paired pin-to-submission ratios.

## What CI checks

CI measures the stated workload against the pinned implementation and the incumbent on the same runner. Its equivalence checks cover the workload outputs and the named test cases. Behavior on other inputs remains outside this benchmark.
