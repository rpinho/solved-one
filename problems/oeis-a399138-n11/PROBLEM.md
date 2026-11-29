# No three in line in a cubic grid · N = 11

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a399138-n11/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a399138-n11 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Maximize the number of points in an N by N by N cubic grid such that no three of them lie on a straight line. Here N = 11.

<!-- current:start -->
Current best: **164** · Aleksei Kudriashov. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 164, a published lower bound credited to Aleksei Kudriashov. The [dated source archive](best/source.txt) pins [A399138 #43 Nov 18 2026 15:58:05](https://oeis.org/A399138/internal). [Witness or bound table](https://oeis.org/A399138/a399138_1.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"points":[[x,y,z],...]} with distinct integer coordinates from 0 through N−1.
A submission must strictly improve the current best score.
