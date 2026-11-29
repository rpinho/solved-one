# Ramsey lower bound R(4,14)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/ramsey-lower-4-14/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate ramsey-lower-4-14 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find the largest complete graph with a two-colouring of its edges that avoids a blue K_4 and a red K_14. A witness on v vertices gives R(4,14) ≥ v+1.

<!-- current:start -->
Current best: **148** · Ansh Nagda, Prabhakar Raghavan and Abhradeep Thakurta. [Source](https://github.com/daniel-munro/leaps-in-bounds/blob/c563a3eaae9e1b26f07db508a6b2f9857cc3872f/certificates/ramsey/ramsey-4-14-lower-148.yml). The incumbent certificate is withheld.
<!-- current:end -->

Supply JSON with vertices and red_rows_hex, one lowercase hexadecimal integer per row with vertex j in bit j, numbered from zero. For a circulant graph, use red_distances instead, listing its distances from 1 through floor(vertices/2). Blue is the complement.

Leaps in Bounds source attribution: google-research-2026b. Witness archived there by daniel-munro. The graph6 edges are blue in this submission format.

[Published source](https://github.com/daniel-munro/leaps-in-bounds/blob/c563a3eaae9e1b26f07db508a6b2f9857cc3872f/certificates/ramsey/ramsey-4-14-lower-148.yml)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [What is the complexity of determining Ramsey Number?](https://lefttosolve.com/p/mo-204254).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
