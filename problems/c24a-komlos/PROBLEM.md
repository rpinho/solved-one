# Tao C24a, Komlós discrepancy constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c24a-komlos/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c24a-komlos path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the lower bound on the largest possible sign discrepancy of a square real matrix each of whose columns has Euclidean norm at most one.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/24a.md)

<!-- current:start -->
Current best: **C24a ≥ 1+sqrt(2)** · Dmitriy Kunisky. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt Kunisky’s complete binary-tree scheme. Give each branching node its own sign column and include a dummy column. For any signing, one leaf row follows the signs after fixing the dummy sign globally. Divide each column by its Euclidean norm. At depth k, the matching row has norm contribution 2^(−k/2) plus the sum of 2^(−j/2) over j=1,…,k, which tends to 1+sqrt(2). The order-one example is the elementary predecessor. [Kunisky, arXiv v1](https://arxiv.org/abs/2111.02974v1)

## Submission

Submit `matrix` with order up to 17 and integer or rational entries whose common denominator fits in 4,096 bits. The checker enumerates all signings up to global reversal. The incumbent uses `branches` (two opposite unit signs) and a unit `dummy` sign to specify the exact infinite family.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Optimal constant in the Komlós vector-balancing theorem](https://lefttosolve.com/p/aist-optimal-komlos-constant).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
