# Ramsey lower bound R(6,8)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/ramsey-lower-6-8/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate ramsey-lower-6-8 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find the largest complete graph with a two-colouring of its edges that avoids a blue K_6 and a red K_8. A witness on v vertices gives R(6,8) ≥ v+1.

<!-- current:start -->
Current best: **135** · Fritz Cremer (Codex-directed CPU search). [Certificate](best/certificate.json)
<!-- current:end -->

Supply JSON with vertices and red_rows_hex, one lowercase hexadecimal integer per row with vertex j in bit j, numbered from zero. For a circulant graph, use red_distances instead, listing its distances from 1 through floor(vertices/2). Blue is the complement.

Published in arXiv:2610.12122, with a CC BY 4.0 witness.

[Published source](https://github.com/fritzcremer/ramsey-lower-bounds/blob/9382a5eb8e6ec634873cea0850b133764e0eecbf/R6_8/n134-gpt-6.1-sol.g6)

[Author licence](https://github.com/fritzcremer/ramsey-lower-bounds/blob/9382a5eb8e6ec634873cea0850b133764e0eecbf/LICENSE). Converted to hexadecimal adjacency rows.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [What is the complexity of determining Ramsey Number?](https://lefttosolve.com/p/mo-204254).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
