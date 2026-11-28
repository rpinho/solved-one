# Speed up deepTools BigWig rebinning

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/deeptools-bigwig/<github-handle>-<n>.patch`.
2. From the repository root, run `tools/run_ci_local.sh candidate deeptools-bigwig path/to/entry.patch` with your file.
3. Open a PR with that one file.
<!-- how-to-submit:end -->

Speed up the bin means used by `bigwigCompare` and `bigwigAverage`. Submit one `.patch` against [deepTools at c678938e18](https://github.com/deeptools/deepTools/tree/c678938e18dfaa801484a78b8328da7e6a4b3006). Edit only `pydeeptools/deeptools/writeBedGraph_bam_and_bw.py`.

<!-- current:start -->
Current best: **3.137× speedup over the pin** · @rpinho (recorded on Ubuntu 24.04). [Patch](best/rpinho-1507.patch)
<!-- current:end -->

I submitted the starting patch in [deepTools #1507](https://github.com/deeptools/deepTools/pull/1507). Credit to the deepTools developers and maintainers. The patch retains the project's [MIT license](LICENSE).

[The workload](benchmark.py) generates two 40,000,000-base BigWig tracks with gaps from seeds 1507 and 1508. It runs both tools with 50-base bins and one worker. `bigwigCompare` uses `--operation mean`. `bigwigAverage` averages the same tracks.

CI warms up each version once and times both commands together five times. It takes the median. Both bedGraph files must match the pin byte for byte. CI runs upstream's comparison and averaging tests, plus the partial-bin and missing-data cases from the PR. The patch must improve on the current best speedup by more than 5% in the same CI run.

## What CI checks

CI measures the stated workload against the pinned implementation and the incumbent on the same runner. Its equivalence checks cover the workload outputs and the named test cases. Behavior on other inputs remains outside this benchmark.
