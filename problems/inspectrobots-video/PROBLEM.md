# Speed up Inspect Robots video reports

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/inspectrobots-video/<github-handle>-<n>.patch`.
2. From the repository root, run `tools/run_ci_local.sh candidate inspectrobots-video path/to/entry.patch` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Speed up reports that embed actual video from stored camera frames. Submit one `.patch` file here, in Solved One, against the [pinned upstream commit](https://github.com/robocurve/inspect-robots/tree/772019598e42ccc7921a043dee3a2ea2692020ea). Edit only `src/inspect_robots/_html.py`. Upstream pull requests do not enter this challenge. Name the file `submissions/inspectrobots-video/<github-handle>-<n>.patch`.

<!-- current:start -->
Current best: **1.114× speedup over the pin** · @rpinho (recorded on Ubuntu 24.04). [Patch](best/rpinho-622.patch)
<!-- current:end -->

I submitted the current patch in [robocurve/inspect-robots #622](https://github.com/robocurve/inspect-robots/pull/622). The [patch source](https://github.com/robocurve/inspect-robots/commit/45bf1507aef8ac8a7f0a52cd64b1e94cdca91d09) was first proposed on 2026-11-17. Credit to the inspect-robots contributors who wrote and maintained the pinned implementation. The source patch retains the upstream [license](LICENSE).

The benchmark renders 40 completed trials. It encodes a 180-frame RGB stream per trial with the pinned FFmpeg wheel and requires a video element for each trial. See [the workload](benchmark.py).

CI checks one warm-up and times 11 shuffled blocks. Each block uses the same seeded workload for every version and starts a fresh process for each sample. The complete UTF-8 report, including the 40 embedded MP4 payloads, must match the pin byte for byte. CI also runs pinned upstream tests. The incumbent must take more than 1.05 times as long as the submission in at least 10 of 11 timed blocks. The displayed score is the median of the paired pin-to-submission ratios.

## What CI checks

CI measures the stated workload against the pinned implementation and the incumbent on the same runner. Its equivalence checks cover the workload outputs and the named test cases. Behavior on other inputs remains outside this benchmark.
