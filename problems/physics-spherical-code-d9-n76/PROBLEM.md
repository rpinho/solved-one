# Spherical code · 76 points on the unit sphere in R^9

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-spherical-code-d9-n76/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-spherical-code-d9-n76 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 76 points on the unit sphere in R^9 and maximize their minimum mutual angle. Equivalently, minimize the largest cosine over distinct pairs.

<!-- current:start -->
Current best: **max cosine ≤ 0.329061910361** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Henry Cohn's upload server lists a certified maximum cosine of 0.329061910361 for this code. [Table row](https://spherical-codes.mit.edu/code/9/76) · [Archive citation](https://dspace.mit.edu/handle/1721.1/153543)

Coordinates by Benjamin Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE). The certificate converts the published decimals to integer coordinates. [Meadows coordinate file](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/spherical-codes/9-76.txt). Raw coordinate SHA-256 `ea58e211ce7bc90dd6c2ef4396d8b0882c54cc78481291e0f04f577d2dc816b4`.

## Submission

Submit `directions`, a JSON array of 76 nonzero 9-dimensional integer vectors with coordinates of absolute value at most 10³⁶. Each vector represents its exact normalization to unit length. The checker compares signed squared cosines using integer cross multiplication and rounds the maximum up to 12 decimal places. The new certified upper bound must be strictly smaller.
