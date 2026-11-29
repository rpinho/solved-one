# Grid subsets avoiding axis-parallel squares · N = 30

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a227133-n30/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a227133-n30 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Maximize the number of points in an N by N grid such that no four form an axis-parallel square. Here N = 30.

<!-- current:start -->
Current best: **435** · Peter Karpov. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 435, a published lower bound credited to Peter Karpov. The [dated source archive](best/source.txt) pins [A227133 #148 Sep 18 2026 15:16:54](https://oeis.org/A227133/internal). [Witness or bound table](https://oeis.org/A227133/a227133_4.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"points":[[x,y],...]} with distinct integer coordinates from 0 through N−1.
A submission must strictly improve the current best score.
