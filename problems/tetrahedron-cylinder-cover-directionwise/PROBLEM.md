# Tetrahedron directionwise cylinder covering

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tetrahedron-cylinder-cover-directionwise/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tetrahedron-cylinder-cover-directionwise path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Cover a tetrahedron by finitely many cylinders with planar bases. Minimise the sum of the base areas, where each area is divided by the projected area of the tetrahedron perpendicular to that cylinder's axis. This is the directionwise version of the half-area question and is affine-invariant.

<!-- current:start -->
Current best: **Directionwise ratio ≤ 0.446722247312422250269020** · @rpinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

The OpenAI problem 100 papers established the two normalizations and showed how to construct angular covers below one half. @rpinho's finite LP certificate gives the directionwise cost carried here.

Submit the angular family and `dual_codes` as in the attached certificate. The checker verifies every angular-pair coverage dual and sums the directionwise normalized terms. In the right-angle tetrahedron coordinates of the packet each term is a ratio of a determinant and a sum of two maxima. The exact score is rounded upwards term by term to 24 decimal places.

[OpenAI problem 100](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/100.md) · [Prior explicit cover and directionwise formula](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/tetrahedron-cover)

## What CI checks

CI checks the exact angular-pair dual inequalities and computes the sum with a separate projection denominator for each axis. The geometric reduction from tetrahedron coverage and its directionwise area formula are given in the linked proof.
