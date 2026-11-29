# Regular tetrahedron cylinder covering

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tetrahedron-cylinder-cover/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tetrahedron-cylinder-cover path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Cover a regular tetrahedron using finitely many cylinders of the form B + Ru. Minimise the sum of the Euclidean areas of their planar bases perpendicular to the axes, divided by the least area of an orthogonal projection of the tetrahedron.

<!-- current:start -->
Current best: **Normalized area < 0.499613830783714149** · @rpinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

The angular family and an initial strict improvement on one half are due to the OpenAI problem 100 authors. @rpinho's packet uses finite tilt and LP duals to certify a larger saving.

Submit the `cover` angular triangle family as in the baseline and `dual_codes`, a base64/zlib byte stream. For each lexicographically least rotation representative (j,k), a byte indexes a four-element subset of the ten LP row indices in lexicographic order. The checker verifies all first-crossing angular pair duals using integer determinants and bounds the sum of normalized base areas with integer square roots. This format allows at most 2,048 wedges in each of the two families.

[OpenAI problem 100](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/100.md) · [Geometric proof and raw certificate](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/tetrahedron-cover)

## What CI checks

CI checks the exact angular-pair dual inequalities and computes an upper bound on the total perpendicular base area divided by the minimum projection area. The geometric reduction from tetrahedron coverage to these angular pairs is the one in the linked proof.
