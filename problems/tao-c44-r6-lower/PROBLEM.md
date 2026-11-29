# Tao C44, degree-6 relevant variables

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c44-r6-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c44-r6-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Among Boolean functions of real multilinear degree at most 6, find one that depends on more than 94 variables. The candidate upper bound from the small-degree classification packet is 107.

<!-- current:start -->
Current best: **R6 ≥ 94** · Chiarelli, Hatami and Saks (bound); @rpinho (explicit replay). [Certificate](best/certificate.json)
<!-- current:end -->

Chiarelli, Hatami and Saks, and independently Shinkar and Tal, gave the family with 3·2^(d−1)−2 variables. @rpinho's packet supplies an explicit independently checked polynomial at this degree.

Submit a positive integer `denominator` and `terms` as distinct pairs [monomial bitmask, signed integer coefficient]. Use sign variables x_i in {−1,1}. The verifier checks support degree, squares the polynomial modulo x_i²=1 and checks that its square is exactly one. The number of relevant variables is the number of distinct variables occurring with nonzero coefficient.

[Definition and lower-bound credits](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/44a.md) · [Pinned exact lower witness](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/c44/small-degree-classification/round11/frozen_lower) · [Small-degree upper proposal](https://github.com/teorth/optimizationproblems/pull/294)
