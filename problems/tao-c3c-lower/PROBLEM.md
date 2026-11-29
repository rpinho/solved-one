# Tao C3c, four-slope sum-difference exponent

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c3c-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c3c-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a larger lower bound for the four-slope exponent. It is the least exponent that bounds the number of x−y values of a finite set of real pairs by the maximum number of values of x, y, x+y and x+2y raised to that exponent.

<!-- current:start -->
Current best: **C3c ≥ 1.67489421130711622876434373706** · Manvir Jaswal. [Certificate](best/certificate.json)
<!-- current:end -->

Jaswal's two-law certificate is the baseline. The preceding table bounds are credited to Yongxi Lin, Mosaic Intelligence, Sebastian Griego, T. Astor, the AlphaEvolve authors and Marius Lemm as listed on the definition page. Carlos Toledo independently replayed Jaswal's certificate. The checker adapts the exact pushforward method used in the earlier C3c attempts.

Submit a positive integer digit `base`, a list of positive multiplicities `counts` and `laws` with integer coordinate pairs and positive rational `weights` as numerator/denominator pairs. The checker verifies that the balancing prevents carries, forms the exact pushforwards, and bounds each entropy by outward-rounded rational log series. The score is the lower endpoint of the entropy ratio rounded down to 48 decimal places.

[Definition and history](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/3c.md) · [Jaswal's versioned certificate](https://doi.org/10.5281/zenodo.23289305) · [Submission](https://github.com/teorth/optimizationproblems/pull/221)

Certificate data licence: [CC-BY-4.0 (Jaswal)](https://doi.org/10.5281/zenodo.23289305).

## What CI checks

CI checks the carry-free encoding, the five pushforward distributions and the certified entropy ratio. The link to the cardinality exponent uses the entropy-to-cardinality transfer cited on the definition page.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Arithmetic Kakeya conjecture (Katz–Tao)](https://lefttosolve.com/p/aist-arithmetic-kakeya-conjecture).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
