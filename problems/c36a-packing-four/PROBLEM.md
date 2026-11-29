# Tao C36a, sphere packing density in four dimensions

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c36a-packing-four/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c36a-packing-four path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the lower bound on the best density of equal-radius sphere packings in four dimensions. The D4 lattice provides the table’s construction.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/36a.md)

<!-- current:start -->
Current best: **C36a ≥ pi^2/16** · Classical D4 lattice, recorded by de Laat, de Oliveira Filho and Vallentin. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt a D4 basis and used its integer Gram matrix. The pinned table credits the center-density record to de Laat–de Oliveira Filho–Vallentin and includes upper bounds from Cohn–Elkies and subsequent work.

## Submission

Submit a positive definite rational four-by-four `gram` matrix, `shifts` (1 to 24 distinct four-vectors with basis coordinates in [0,1)), and positive `radius_squared`. A copy of the ball is placed at each shift in every period. The checker enumerates all lattice offsets that could overlap, then compares densities after squaring and cancelling pi^4. Ill-conditioned inputs whose derived offset search exceeds the stated budget are outside the format.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Densest sphere packings in dimensions other than 1, 2, 3, 8 and 24](https://lefttosolve.com/p/wp-sphere-packing).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
