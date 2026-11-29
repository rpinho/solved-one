# Linear code over GF(4), length 33 and dimension 6

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/code-gf4-33-6/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate code-gf4-33-6 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a length-33, dimension-6 linear code over GF(4) with larger minimum Hamming distance.

<!-- current:start -->
Current best: **20** · Magma BKLC contributors (CodeTables, Markus Grassl). [Source](https://www.codetables.de/BKLC/BKLC.php?q=4&n=33&k=6). The incumbent certificate is withheld.
<!-- current:end -->

Submit a JSON generator matrix in generator and its exact minimum Hamming distance in distance. Use 0, 1, 2, 3 for 0, 1, w, w+1 with w²=w+1. The verifier enumerates nonzero scalar orbits and also detects deficient rank.

CodeTables publishes a lower bound of 20 and an upper bound of 21. Credit follows the source when it identifies a constructor. The CodeTables project is maintained by Markus Grassl.

[Published source](https://www.codetables.de/BKLC/BKLC.php?q=4&n=33&k=6)
