# Ramsey lower bound R(5,6)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/ramsey-lower-5-6/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate ramsey-lower-5-6 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find the largest complete graph with a two-colouring of its edges that avoids a blue K_5 and a red K_6. A witness on v vertices gives R(5,6) ≥ v+1.

<!-- current:start -->
Current best: **59** · Geoffrey Exoo. [Source](https://cs.indstate.edu/ge/RAMSEY/r5.6.58). The incumbent certificate is withheld.
<!-- current:end -->

Supply JSON with vertices and red_rows_hex, one lowercase hexadecimal integer per row with vertex j in bit j, numbered from zero. For a circulant graph, use red_distances instead, listing its distances from 1 through floor(vertices/2). Blue is the complement.

Incumbent from Exoo’s published Ramsey constructions and Table Ia of the dynamic survey. The published entries equal to one denote red edges in this certificate.

[Published source](https://cs.indstate.edu/ge/RAMSEY/r5.6.58)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [What is the complexity of determining Ramsey Number?](https://lefttosolve.com/p/mo-204254).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
