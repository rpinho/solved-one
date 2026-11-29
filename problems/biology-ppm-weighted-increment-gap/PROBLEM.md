# Perfect phylogeny · six-clone weighted increment gap

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-ppm-weighted-increment-gap/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-ppm-weighted-increment-gap path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Choose six weights to maximize the smallest squared-increment score gap between any wrong rooted lineage tree and the known reference tree. All trees use root 0. Use the fixed artificial increment panel below. Each weight must be at least 1/20 and the weights must sum to one.

The reference parent list is `[-1,0,1,0,3,1]`. Its increment matrix below is clone-major, with entries in hundredths of an abundance unit. This is an absolute-abundance panel with no unit-sum constraint on increments. Using a fixed reference root, compute the cumulative mutation-frequency increments by adding each clone's row to the rows of its ancestors. For a candidate tree, subtract its direct children's cumulative rows from each cumulative row to obtain the candidate clone increments. The score for a tree is the sum of squared increments, with each clone's row weighted by its submitted weight. The target is the minimum candidate score minus the reference score over the 1,295 wrong trees. The comparator set includes every wrong tree without any additional nonnegative-abundance filter.

```text
10  1  0  0  1 -1
 1 10 -1  0  1  0
 0  2 10  1 -1  1
 1  0 -1 10  1  0
-1 -1  0  1 10 -1
 0  1  1 -1  0 10
```

<!-- current:start -->
Current best: **worst squared-increment gap ≥ 91/30000** · @rpinho (AI-assisted staging). [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Marangola, Sheikholeslami and Bento define the squared-increment score. The public friend analysis covers arbitrary same-root trees with isotropic limiting covariance and credits Loh and Bühlmann for the population-score strictness. I use the same ancestry calculation on a finite synthetic panel with off-diagonal covariance and baseline equal weights. I found no published optimum for this panel. [Paper, §V-C, v2](https://arxiv.org/html/2512.24930v2#S5.SS3) · [Friend audit and prior credit](https://github.com/rpinho/math-certificates/blob/3539b91d83113480f49a4c4705ae0ce43395677d/friends/bento/j019-perfect-phylogeny-margin/REPORT.md)

## Submission

Submit `{"weights": ["1/6", "1/6", "1/6", "1/6", "1/6", "1/6"]}` with your own six rational strings, in clone order and with up to 80 digits per numerator or denominator. The verifier checks the constraints, enumerates all rooted competitors and computes the exact worst gap. The smallest gap must be strictly larger than the incumbent's.
