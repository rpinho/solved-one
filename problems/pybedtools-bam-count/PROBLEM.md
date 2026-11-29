# Speed up PyBedTools BAM counts

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/pybedtools-bam-count/<github-handle>-<n>.patch`.
2. From the repository root, run `tools/run_ci_local.sh candidate pybedtools-bam-count path/to/entry.patch` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Speed up `BedTool.count()` on BAM files. Submit one `.patch` file here, in Solved One, against the [pinned upstream commit](https://github.com/daler/pybedtools/tree/efb8534c11ca6b45a6cd173ff3b3d1bf754e34a1). Edit only `pybedtools/bedtool.py`. Upstream pull requests do not enter this challenge. Name the file `submissions/pybedtools-bam-count/<github-handle>-<n>.patch`.

<!-- current:start -->
Current best: **29.630× speedup over the pin** · @rpinho (recorded on Ubuntu 24.04). [Patch](best/rpinho-438.patch)
<!-- current:end -->

I submitted the current patch in [daler/pybedtools #438](https://github.com/daler/pybedtools/pull/438). The [patch source](https://github.com/daler/pybedtools/commit/a9d53c732c765df873e1bbba38363c9cec6460d6) was first proposed on 2026-11-18. Credit to [Ryan Dale, Brent Pedersen, Aaron Quinlan](https://github.com/arq5x/bedtools2#citation) and the PyBedTools contributors who wrote and maintained the pinned implementation. The source patch retains the upstream [license](LICENSE).

The benchmark counts 88,000 to 92,000 synthetic BAM alignments including unmapped, duplicate, secondary, QC-failed and supplementary records. It also counts a small BAM and a BED file. See [the workload](benchmark.py).

CI checks one warm-up and times 11 shuffled blocks. Each block uses the same seeded workload for every version and starts a fresh process for each sample. All three integer counts must match the pin. CI also runs pinned upstream tests. The incumbent must take more than 1.05 times as long as the submission in at least 10 of 11 timed blocks. The displayed score is the median of the paired pin-to-submission ratios.

## What CI checks

CI measures the stated workload against the pinned implementation and the incumbent on the same runner. Its equivalence checks cover the workload outputs and the named test cases. Behavior on other inputs remains outside this benchmark.
