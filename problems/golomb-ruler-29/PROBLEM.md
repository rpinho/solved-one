# Golomb ruler with 29 marks

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/golomb-ruler-29/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate golomb-ruler-29 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find an integer Golomb ruler with 29 marks and smaller span. All positive differences between pairs of marks must be distinct.

<!-- current:start -->
Current best: **623** · Tomas Rokicki and Gil Dogon. [Source](https://cube20.org/golomb/rulers-all-00.zip). The incumbent certificate is withheld.
<!-- current:end -->

Submit JSON with an array named marks of strictly increasing integers starting at zero. The last mark is the length.

The incumbent length comes from the authors' table. Optimality is open for this order. Leaps in Bounds credits the same published length to Atkinson and Hassenklover (1984).

[Published source](https://cube20.org/golomb/rulers-all-00.zip)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Golomb rulers with real marks: the real and integer optima agree up to ten marks](https://lefttosolve.com/p/arxiv-2611.22656).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
