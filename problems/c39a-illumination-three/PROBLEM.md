# Tao C39a, Hadwiger illumination number in three dimensions

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c39a-illumination-three/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c39a-illumination-three path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the lower bound on the largest number of directions needed to illuminate the boundary of a three-dimensional convex body. A direction illuminates a point when a small move along it enters the interior.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/39a.md)

<!-- current:start -->
Current best: **C39a ≥ 8** · Classical cube construction. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the cube. Opposing face normals make each pair of distinct vertices incompatible. The pinned Adler–Balko–Pikhurko table reference records this lower bound and credits Prymak and Papadoperakis for prior upper bounds.

## Submission

Submit bounded-polytope data using `planes` as [nx,ny,nz,b] for inequalities n·x≤b, with b positive. The checker may intersect with a box strictly containing the listed `vertices`. Give a claimed `colors` lower bound and `obstructions` with two to four vertex indices and positive `terms` [active plane index, multiplier]. The weighted normals must sum to zero. A direction cannot illuminate an entire obstructed subset. The checker exhausts partitions to show fewer directions cannot suffice.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Illumination (Levi–Hadwiger–Gohberg–Markus) conjecture](https://lefttosolve.com/p/wpc-illumination-conjecture).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
