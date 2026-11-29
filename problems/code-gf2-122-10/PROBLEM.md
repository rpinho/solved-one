# Linear code over GF(2), length 122 and dimension 10

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/code-gf2-122-10/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate code-gf2-122-10 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a length-122, dimension-10 linear code over GF(2) with larger minimum Hamming distance.

<!-- current:start -->
Current best: **56** · Magma BKLC contributors (CodeTables, Markus Grassl). [Source](https://www.codetables.de/BKLC/BKLC.php?q=2&n=122&k=10). The incumbent certificate is withheld.
<!-- current:end -->

Submit a JSON generator matrix in generator and its exact minimum Hamming distance in distance. Use residues from zero to 1. The verifier enumerates nonzero scalar orbits and also detects deficient rank.

CodeTables publishes a lower bound of 56 and an upper bound of 57. Credit follows the source when it identifies a constructor. The CodeTables project is maintained by Markus Grassl.

[Published source](https://www.codetables.de/BKLC/BKLC.php?q=2&n=122&k=10)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Relations between the parameters of the Best Linear Code](https://lefttosolve.com/p/mo-233553).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
