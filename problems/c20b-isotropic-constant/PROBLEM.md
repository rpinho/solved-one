# Tao C20b, isotropic constant of a log-concave measure

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c20b-isotropic-constant/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c20b-isotropic-constant path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a log-concave probability density in dimension n, take exp(−entropy/n) times det(covariance)^(1/(2n)). Improve the lower bound on the supremum over all dimensions and such densities.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/20b.md)

<!-- current:start -->
Current best: **C20b ≥ 1/e** · Classical. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

The table gives the classical simplex limit. For the table’s entropy definition, a one-dimensional exponential distribution already attains the same value. Its variance is 1/r² and entropy is 1−ln(r) for positive rate r. The pinned page describes both uniform bodies and general densities and credits Klartag and Lehec for finiteness.

## Submission

Submit `vertices` as an array of 2 to 24 distinct integer or rational points in dimension 1 to 4. Their full-dimensional convex hull defines a uniform log-concave distribution. The checker triangulates the hull and integrates the first and second moments exactly. It requires a certified strict improvement over the exponential seed, encoded by its positive `exponential_rate`.
