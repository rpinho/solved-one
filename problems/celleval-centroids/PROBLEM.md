# Speed up cell-eval clustering centroids

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/celleval-centroids/<github-handle>-<n>.patch`.
2. From the repository root, run `tools/run_ci_local.sh candidate celleval-centroids path/to/entry.patch` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Speed up the sparse group centroids built by `ClusteringAgreement` before fitting the two sets of clusters. Submit one `.patch` file here, in Solved One, against the [pinned upstream commit](https://github.com/ArcInstitute/cell-eval/tree/6928cf8bd7a706040ccfd13119e4085726dee64a). Edit only `src/cell_eval/metrics/_anndata.py`, `src/cell_eval/utils.py`. Upstream pull requests do not enter this challenge. Name the file `submissions/celleval-centroids/<github-handle>-<n>.patch`.

<!-- current:start -->
Current best: **29.365× speedup over the pin** · @rpinho (recorded on Ubuntu 24.04). [Patch](best/rpinho-250.patch)
<!-- current:end -->

I submitted the current patch in [ArcInstitute/cell-eval #250](https://github.com/ArcInstitute/cell-eval/pull/250). The [patch source](https://github.com/ArcInstitute/cell-eval/commit/509b6fbafa5490212fbd41bacdc3c04aae940bf5) was first proposed on 2026-11-17. Credit to the cell-eval contributors who wrote and maintained the pinned implementation. The source patch retains the upstream [license](LICENSE).

The benchmark uses 24,576 synthetic cells, 3,000 features and 192 guide groups, with CSR counts and a CSC alternative representation. See [the workload](benchmark.py).

CI checks one warm-up and times 11 shuffled blocks. Each block uses the same seeded workload for every version and starts a fresh process for each sample. Guide labels and the full ordered centroid arrays must match the pin. The arrays match in dtype, shape and bytes. CI also runs pinned upstream tests. The incumbent must take more than 1.05 times as long as the submission in at least 10 of 11 timed blocks. The displayed score is the median of the paired pin-to-submission ratios.

## What CI checks

CI measures the stated workload against the pinned implementation and the incumbent on the same runner. Its equivalence checks cover the workload outputs and the named test cases. Behavior on other inputs remains outside this benchmark.
