# Tao C19a, i.i.d. Berry–Esseen constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c19a-berry-esseen/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c19a-berry-esseen path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For independent copies of a mean-zero, variance-one real random variable, let Δn be the Kolmogorov distance between the normalized sum and the standard normal. Improve the lower bound on the least universal constant C in Δn≤C·E|X|³/sqrt(n).

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/19a.md)

<!-- current:start -->
Current best: **C19a ≥ (sqrt(10)+3)/(6 sqrt(2 pi))** · Carl-Gustav Esseen. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the optimized Bernoulli limit from Esseen (1956). With z=1−2p, the asymptotic lattice contribution divided by the third absolute moment is (3+z)/(3 sqrt(2π)(1+z²)). The maximizing z in [0,1] is sqrt(10)−3. The pinned table documents Zolotarev’s sharpness conjecture and the claimed matching upper bound by Kołodziejek–Rodziewicz. [Pinned matching-bound preprint](https://github.com/rodziewiczk/berry-esseen-certificates/blob/1a607b6974514e50281eb802f6f3377d72140104/manuscript/arxiv-v1/main.pdf)

## Submission

Submit `atoms` as [integer,rational probability] pairs (2 to 20), a `sample_size` from 1 to 20, the unstandardized integer `sum` at which to test the distribution, and `side` equal to left or right. The standardized point must lie within six standard deviations. The checker computes the convolution and moments exactly and uses rational enclosures for the Gaussian CDF. The incumbent uses `bernoulli_skew` as [a,b] for a+b sqrt(10).
