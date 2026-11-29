# Tao C18a, Marton’s polynomial Freiman–Ruzsa exponent

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c18a-polynomial-freiman-ruzsa/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c18a-polynomial-freiman-ruzsa path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For A in a finite vector space over F₂ with |A+A|≤K|A|, cover A by cosets of a subspace of order at most |A|. Improve the lower bound on the exponent in the worst-case number K^(C18a+o(1)) of cosets as K grows.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/18a.md)

<!-- current:start -->
Current best: **C18a ≥ 1.46601** · Ben Green and Terence Tao. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt Green–Tao’s Hamming-ball construction at the printed asymptotically optimized radius fraction 0.0939288. By Lemma 2.15, the covering count for the ball is attained by a coordinate subspace of the maximum allowed dimension. The basis-vector example gave exponent one. The table credits Gowers–Green–Manners–Tao and Liao for upper bounds. [Green–Tao, arXiv v1](https://arxiv.org/abs/math/0703668v1)

## Submission

Submit a rational `radius_fraction` strictly between zero and one half. In dimension n take the Hamming ball of radius floor(radius_fraction·n). Its sumset doubles that radius, and the minimum cover projects to a ball in the remaining coordinates. The checker recomputes the ratio of the exponential rates of covering and doubling using rigorous rational entropy bounds.

## What CI checks

CI checks the entropy-rate calculation for the Hamming-ball family. The implication for the coset-covering exponent uses the ball-doubling and coset-projection argument in the cited Green–Tao construction.
