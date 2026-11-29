# Tao C25a, symmetric Mahler volume product

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c25a-mahler-volume/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c25a-mahler-volume path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a centrally symmetric convex body K with interior in dimension n, write K* for its polar about the origin after centering it. Improve the upper bound on the infimum over K and n of (n! volume(K) volume(K*))^(1/n).

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/25a.md)

<!-- current:start -->
Current best: **C25a ≤ 4** · Classical cube construction. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the square and used its polar diamond. The general cube gives the same value in every dimension. Prior lower bounds and the conjecture are credited in the pinned page to Mahler, Bourgain–Milman, Nazarov and Kuperberg.

## Submission

Submit `vertices` as 2 to 16 distinct rational points, paired by negation, in dimension 1 to 4. The hull must have interior. The checker enumerates the supporting facets of the hull, forms the polar from the normalized normals, and compares exact volume products. The polar may have at most 28 vertices.
