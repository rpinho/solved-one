# Tao C3b, Kakeya-type sum-difference exponent

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c3b-kakeya-sum-difference/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c3b-kakeya-sum-difference path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Take a finite collection of ordered pairs (x,y). Count the distinct values of x, y, x+y. How large can the log of the number of distinct x−y values be relative to the biggest of those input logs? Improve the lower bound on the least exponent that works for every collection.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/3b.md)

<!-- current:start -->
Current best: **C3b ≥ 1.77898884** · Mosaic Intelligence. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I repacked the thirteen-point Mosaic Intelligence law mirrored by Carlos Toledo. This adaptation of Mosaic Intelligence’s data is CC BY 4.0. The table credits the elementary log₂(3) example, Ruzsa’s construction, Marius Lemm and AlphaEvolve for prior lower bounds. [Pinned data](https://github.com/carlostoledo1891/cert-machine/blob/422b9526224ccd158a044bf0a6bfeae99e0c71c4/corpus/optimization-constants/mi2026/c3b_pr92/certificate_3b_13pt.json)

## Submission

Submit `laws`, up to eight distributions, each with positive integer `multiplicity` and an `atoms` array containing distinct [x,y,weight] triples. Coordinates are integers and weights are positive rationals summing to one per law. Independent digits in a sufficiently large base make the entropies add. The typical-set construction then lower-bounds the exponent by the entropy of x−y divided by the largest input entropy. The checker derives every marginal from the atoms and compares outward rational intervals.

Certificate data licence: [CC-BY-4.0 (Mosaic Intelligence)](https://doi.org/10.5281/zenodo.20794135).

## What CI checks

CI checks the pushforward distributions and the certified entropy ratio. The cardinality lower bound uses the typical-set transfer for independent repetitions of the laws, as in the entropy formulation cited above.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Arithmetic Kakeya conjecture (Katz–Tao)](https://lefttosolve.com/p/aist-arithmetic-kakeya-conjecture).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
