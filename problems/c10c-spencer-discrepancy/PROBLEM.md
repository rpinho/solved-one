# Tao C10c, Spencer discrepancy constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c10c-spencer-discrepancy/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c10c-spencer-discrepancy path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For each real square matrix of order n with entries in [-1,1], choose a sign for each column to minimize the largest absolute row sum. The supremum of this minimum divided by sqrt(n) is C10c. Improve its lower bound.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/10c.md)

<!-- current:start -->
Current best: **C10c ≥ 5/sqrt(8)** · Y. H. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

The eight rows are generated from the zero-syndrome binary Hamming code with the first bit fixed. Earlier listed lower bounds are the trivial order-one example, Bandeira’s order-two example, Sebastian Griego’s order-six certificate, Chuhan Xie’s order-nine certificate, and Youhua Li’s order-seventeen certificate. The pinned page identifies their full references.

## Submission

Submit `matrix`, a square array of order 1 to 16. Entries are integers or fraction strings such as `-3/7`. The common denominator is limited to 4,096 bits. The checker enumerates every signing up to global reversal and compares the squared normalized discrepancies exactly.
