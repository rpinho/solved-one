# Spherical code · 117 points on the unit sphere in R^6

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-spherical-code-d6-n117/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-spherical-code-d6-n117 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 117 points on the unit sphere in R^6 and maximize their minimum mutual angle. Equivalently, minimize the largest cosine over distinct pairs.

<!-- current:start -->
Current best: **max cosine ≤ 0.596421582866** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

[Dated source pin](best/source-2026-11-28.json).

Henry Cohn's upload server lists a certified maximum cosine of 0.596421582866 for this code. [Table row](https://spherical-codes.mit.edu/code/6/117) · [Archive citation](https://dspace.mit.edu/handle/1721.1/153543)

Coordinates by Benjamin Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE). The certificate converts the published decimals to integer coordinates. [Meadows coordinate file](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/spherical-codes/6-117.txt). Raw coordinate SHA-256 `eeda31ff4eb3d3401d8c147ee4c1c01d7b0720b25ba1f08433ea09b29f049a69`.

## Submission

Submit `directions`, a JSON array of 117 nonzero 6-dimensional integer vectors with coordinates of absolute value at most 10³⁶. Each vector represents its exact normalization to unit length. The checker compares signed squared cosines using integer cross multiplication and rounds the maximum up to 12 decimal places. The new certified upper bound must be strictly smaller.
