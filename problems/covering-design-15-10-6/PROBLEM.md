# Covering design C(15,10,6)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/covering-design-15-10-6/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate covering-design-15-10-6 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a covering of the point set `1..15` that uses fewer blocks than the current best. Each block must
contain exactly 10 distinct points. Every 6-element subset of the point set
must be contained in at least one block. The score is the number of blocks.

<!-- current:start -->
Current best: **51** · Chaoying Dai, Ben Li and Michel Toulouse, reduced By Rade Belic. [Certificate](best/certificate.json)
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON array of blocks, each a JSON array of 10 integers in
`1..15`. Point and block order are arbitrary. Repeated blocks count toward
the score. The verifier enumerates the 6-subsets of each block and checks
that their union has size `binom(15,6)`.

## Source

Covering designs from the La Jolla Covering Repository (Daniel Gordon, https://ljcr.dmgordon.org), CC BY 4.0

The La Jolla Coverings Repository archive, maintained by Daniel M. Gordon, credits **Chaoying Dai, Ben Li and Michel Toulouse, reduced By Rade Belic**. [Version 1.2.1 source bounds and block lists](https://doi.org/10.5281/zenodo.24119701). The archived block list is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Certificate attribution](best/ATTRIBUTION.md).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Combinatorial covering designs](https://lefttosolve.com/p/opg-covering-designs).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
