# Tao C44, degree-seven relevant variables

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c44-r7-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c44-r7-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a Boolean function of real multilinear degree at most seven with more than 190 relevant variables. The pinned small-degree classification gives the candidate upper bound 227.

<!-- current:start -->
Current best: **R7 ≥ 190** · Chiarelli, Hatami and Saks; Shinkar and Tal independently. [Certificate](best/certificate.json)
<!-- current:end -->

The lower bound is the Chiarelli–Hatami–Saks family, also observed by Shinkar and Tal. The exact checker uses the sparse Fourier representation from the @rpinho small-degree packet and verifies the selector identities directly.

Submit a polynomial in sign variables, or an expression built by selectors as in the baseline. For disjoint nonconstant children P and Q the select operation with fresh variables x,y computes ((x+y)P+(x−y)Q)/2. It uses both selectors and all variables in the two children. The checker verifies polynomial leaves by exact Fourier squaring and each selector by disjoint support and its degree and relevance identities. A polynomial leaf has kind `poly`, positive `denominator` and signed `terms` as [bitmask, numerator] pairs.

[Published lower-bound family](https://arxiv.org/abs/1801.08564v3) · [Tao table](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/44a.md) · [Pinned upper-bound packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/c44/small-degree-classification)
