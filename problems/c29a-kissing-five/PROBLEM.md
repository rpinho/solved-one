# Tao C29a, kissing number in dimension five

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c29a-kissing-five/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c29a-kissing-five path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

How many congruent unit balls can touch a central unit ball in five dimensions without overlapping interiors? Improve the lower bound by giving the centers’ directions.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/29a.md)

<!-- current:start -->
Current best: **C29a ≥ 40** · Korkine and Zolotareff. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the forty roots of the D5 lattice from the pinned table’s Korkine–Zolotareff construction. The ten-point coordinate cross-polytope is the elementary predecessor. The table credits Coxeter, Odlyzko–Sloane, Bachoc–Vallentin and Mittelmann–Vallentin for upper bounds.

## Submission

Submit `points`, an array of at most 100 distinct five-dimensional integer or rational vectors. All must have the same positive squared norm. Their pairwise dot products must be at most half that norm. A common rescaling gives the kissing configuration.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Kissing number problem for dimensions other than 1, 2, 3, 4, 8 and 24](https://lefttosolve.com/p/wp-kissing-number-problem-for-dimensions-other-than-1-2-3-4-8-and-24).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
