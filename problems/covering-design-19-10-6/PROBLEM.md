# Covering design C(19,10,6)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/covering-design-19-10-6/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate covering-design-19-10-6 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a covering of the point set `1..19` that uses fewer blocks than the current best. Each block must
contain exactly 10 distinct points. Every 6-element subset of the point set
must be contained in at least one block. The score is the number of blocks.

<!-- current:start -->
Current best: **229** · Chanhun Jeong. [Certificate](best/certificate.json)
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON array of blocks, each a JSON array of 10 integers in
`1..19`. Point and block order are arbitrary. Repeated blocks count toward
the score. The verifier enumerates the 6-subsets of each block and checks
that their union has size `binom(19,6)`.

## Source

Covering designs from the La Jolla Covering Repository (Daniel Gordon, https://ljcr.dmgordon.org), CC BY 4.0

The [La Jolla v1.2.1 archive](https://doi.org/10.5281/zenodo.24119701) credits **Jan de Heer and Steve Muir** for the earlier 230-block design.

The published design is by **Chanhun Jeong**. His 229-block construction is available under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The certificate encodes the source's block list as JSON. [Commit-pinned construction](https://github.com/keyolk/covering-designs/blob/b42aad566c3f1ceb726fc65b26fd153deb51d5eb/covers/C_19_10_6_229.txt). [Archived source row](best/jeong-2026-11-28.json).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Combinatorial covering designs](https://lefttosolve.com/p/opg-covering-designs).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
