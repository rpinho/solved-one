# Four-point circles · N = 123

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a337747-n123/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a337747-n123 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place N distinct points in the Euclidean plane to maximize the number of distinct circles that contain exactly four of the points. Here N = 123.

<!-- current:start -->
Current best: **73810** · Zhao Hui Du. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 73810, a published lower bound credited to Zhao Hui Du. The [dated source archive](best/source.txt) pins [A337747 #77 Sep 05 2023 01:55:14](https://oeis.org/A337747/internal). [Witness or bound table](https://oeis.org/A008610/b008610.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"points":[[x,y],...]} with integers of at most 32 decimal digits or fraction strings up to 65 characters, or {"ellipse":{"modulus":m,"indices":[...]}} for points (2 cos(2πj/m), sin(2πj/m)), where each listed index j is distinct and between 0 and m−1. The latter format is checked symbolically via the circle equation, using the sum of four indices modulo m.
A submission must strictly improve the current best score.
