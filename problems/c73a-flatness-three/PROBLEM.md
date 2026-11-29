# Tao C73a, flatness constant in three dimensions

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c73a-flatness-three/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c73a-flatness-three path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

A full-dimensional convex body is hollow if its interior contains no integer lattice point. Its lattice width is the smallest range of a nonzero integer linear functional on the body. Improve the lower bound on the greatest such width in dimension three.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/73a.md)

<!-- current:start -->
Current best: **C73a ≥ 2+sqrt(2)** · Codenotti and Santos. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the tetrahedron in Theorem 5.1, put the translated face-centered cubic lattice into integer coordinates, and checked all relevant lattice points and directions. The pinned page credits the elementary width-one example and Averkov–Codenotti–Macchia–Santos for the explicit general upper bound. [Codenotti–Santos, arXiv v2](https://arxiv.org/abs/1812.00916v2)

## Submission

Submit `vertices`, 4 to 18 distinct three-dimensional points. Each coordinate is a rational or a pair [a,b] denoting a+b sqrt(2). The checker enumerates all lattice points in the coordinate box and all integer directions that could beat the coordinate widths. An invertible matrix of three vertex differences bounds the latter search.
