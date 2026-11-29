# Tao C51a, Erdős maximum-term constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c51a-erdos-maximum-term/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c51a-erdos-maximum-term path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a transcendental entire function, compare the largest term of its power series at radius r to its maximum modulus on the same circle. Improve the lower bound on the supremum, over these functions, of the liminf of that ratio as r tends to infinity.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/51a.md)

<!-- current:start -->
Current best: **C51a ≥ 0.585078819674464320841** · André Röhrig. [Source](https://github.com/AndreRoehrig/optimization-constants-certificates/blob/ed6387399cf6de02eaa4cf10c43787633496619a/notes/maximum_term.md). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The source gives Röhrig’s parameters. The exact scale and angle enter He–Tang’s family. The check uses the cosine recurrence in the pinned table and independently encloses the Taylor coefficients, computes the tail allowance and tests the squared-modulus polynomial in Bernstein form. Prior lower bounds are credited to Erdős, Kövári, Clunie–Hayman, He–Tang and Nat Sothanaphan. [Röhrig’s note, v1.0.2](https://github.com/AndreRoehrig/optimization-constants-certificates/blob/ed6387399cf6de02eaa4cf10c43787633496619a/notes/maximum_term.md) · [He–Tang, arXiv](https://arxiv.org/abs/2602.12217v1) · [Erdős #513](https://www.erdosproblems.com/513)

The threshold uses the reciprocal of Röhrig’s published modulus cap, rounded down at the submission checker’s 21-place precision. [Modulus cap and reciprocal enclosure](https://github.com/AndreRoehrig/optimization-constants-certificates/blob/ed6387399cf6de02eaa4cf10c43787633496619a/notes/maximum_term.md#a-certificate-for-the-maximum-on-the-whole-circle)

## Submission

Submit exact rational `scale` and `angle`, a truncation index `terms` between 3 and 14, and a rational `cap` on the maximum modulus of the bilateral series. The checker derives the tail allowance and verifies the cap uniformly over the circle. The reciprocal of the cap is the certified lower bound.

## What CI checks

CI bounds the modulus of the submitted bilateral series using finite coefficients and a uniform tail bound. The conclusion for the liminf of the entire-function ratio uses He–Tang's construction in Theorem 2.8.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 513](https://lefttosolve.com/p/Erdos513.erdos_513).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
