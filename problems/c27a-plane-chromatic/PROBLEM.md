# Tao C27a, chromatic number of the plane

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c27a-plane-chromatic/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c27a-plane-chromatic path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Give an explicit finite unit-distance graph in the plane that requires more colours than the incumbent. The edges must join points at distance one.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/27a.md)

<!-- current:start -->
Current best: **C27a ≥ 5** · Aubrey de Grey, with Heule’s 529-vertex explicit finite witness. [Source](https://github.com/MarijnHeule/CNP-SAT/tree/bb414955a6ef5f49f7df2b245b1e778aa67c068a). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

I used Heule’s coordinates and edges and rebuilt the three symmetry-breaking unit clauses following Zhang’s public reproduction. The three pinned vertices form a unit triangle, so the colors can be renamed to realize the pins. The checker verifies the trimmed proof by unit propagation. The table credits Moser–Moser and the earlier classical constructions for lower bounds of three and four, de Grey for five, and Exoo–Ismailescu for an independent proof. OpenAI's 2026 Lean-formalized proof gives a lower bound of six for the whole plane. Tao-table PR #407 records an independent replay. Solved One scores explicit finite graph certificates against Heule's witness. [de Grey, arXiv v1](https://arxiv.org/abs/1804.02385v1) · [Heule data](https://github.com/MarijnHeule/CNP-SAT/tree/bb414955a6ef5f49f7df2b245b1e778aa67c068a) · [OpenAI preprint](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf) · [Open #407](https://github.com/teorth/optimizationproblems/pull/407)

## Submission

Submit `radicands` (distinct small primes), a positive common `denominator`, two coordinates per entry in `vertices`, and zero-based `edges`. A coordinate lists coefficients on square roots of products of the radicands in bit-mask order. Give `colors` (the number ruled out), a symmetry-breaking `clique`, and `proof` as base85 of an XZ-compressed textual reverse-unit-propagation refutation with optional clause deletions. The checker reconstructs the coloring clauses, verifies each edge length, and tests the proof through the empty clause.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 508 — HadwigerNelsonProblem](https://lefttosolve.com/p/Erdos508.HadwigerNelsonProblem).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
