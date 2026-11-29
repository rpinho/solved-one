# Linear code over GF(3), length 34 and dimension 9

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/code-gf3-34-9/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate code-gf3-34-9 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a length-34, dimension-9 linear code over GF(3) with larger minimum Hamming distance.

<!-- current:start -->
Current best: **17** · Axel Kohnert and Johannes Zwanzger. [Source](https://www.codetables.de/BKLC/BKLC.php?q=3&n=34&k=9). The incumbent certificate is withheld.
<!-- current:end -->

Submit a JSON generator matrix in generator and its exact minimum Hamming distance in distance. Use residues from zero to 2. The verifier enumerates nonzero scalar orbits and also detects deficient rank.

CodeTables publishes a lower bound of 17 and an upper bound of 18. Credit follows the source when it identifies a constructor. The CodeTables project is maintained by Markus Grassl.

[Published source](https://www.codetables.de/BKLC/BKLC.php?q=3&n=34&k=9)
