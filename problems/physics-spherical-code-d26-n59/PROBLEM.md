# Spherical code · 59 points on the unit sphere in R^26

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-spherical-code-d26-n59/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-spherical-code-d26-n59 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 59 points on the unit sphere in R^26 and maximize their minimum mutual angle. Equivalently, minimize the largest cosine over distinct pairs.

<!-- current:start -->
Current best: **max cosine ≤ 0.046102308738** · Ilmari Vahteristo. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Henry Cohn's table credits Ilmari Vahteristo at cosine 0.046102308738. [Table row](https://spherical-codes.org/code/26/59) · [Cohn's dataset](https://hdl.handle.net/1721.1/153543).

The integer directions encode the decimals of Vahteristo's member `combined/59x26.txt` under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Vahteristo's archive](https://doi.org/10.5281/zenodo.23270586) · [Paper](https://arxiv.org/abs/2610.19988) · [Dated source pin](best/source-2026-11-28.json).

## Submission

Submit `directions`, a JSON array of 59 nonzero 26-dimensional integer vectors with coordinates of absolute value at most 10³⁶. Each direction represents its exact normalization to unit length. The checker compares cosines by signed integer cross multiplication and rounds the maximum up to 12 decimal places. An improvement must have a smaller certified upper bound.
