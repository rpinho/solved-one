# Tao C20c, KLS inverse Cheeger constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c20c-kls/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c20c-kls path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the lower bound on the largest inverse Cheeger constant of an isotropic log-concave measure. A measure and a test halfspace witness a lower bound by dividing the smaller side’s probability by its outer boundary measure.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/20c.md)

<!-- current:start -->
Current best: **C20c ≥ sqrt(3)** · V. Patankar. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I used a uniform interval and its midpoint as in Patankar’s table construction. Exact whitening changes its halfwidth from one to sqrt(3). The table credits the classical Gaussian bound sqrt(pi/2) and the general upper-bound work listed in the pinned source.

## Submission

Submit `vertices` of a full-dimensional rational convex hull in 1 to 4 dimensions (at most 24 points), a nonzero `normal`, and an `offset` that cuts off positive volume on both sides. The checker uses the uniform measure on the hull and whitens it by its covariance. It integrates the cut and its boundary through the hull’s rational simplices and compares squared bounds.
