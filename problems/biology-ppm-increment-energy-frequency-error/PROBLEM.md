# Perfect phylogeny · frequency error defeating the increment-energy filter

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-ppm-increment-energy-frequency-error/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-ppm-increment-energy-frequency-error path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Make a different rooted tree pass a total squared-increment cutoff of 6/25, the reference tree's exact value on this example. Sum the squares of successive changes in clone abundance, with no initial-state term. Minimize the largest change in any observed cumulative frequency.

Figure 1 uses four artificial samples. Number the four mutations 0, 1, 2 and 3 in the order shown in the paper. The observed cumulative frequencies by mutation are `[1,1,1,1]`, `[.3,.6,.8,1]`, `[.2,.3,.4,.5]` and `[.1,.1,.1,0]`. Mutation 0 is the root. Each mutation's frequency equals the sum of its clone abundance and the abundances of all its descendants. The reference parent list is `[-1,0,1,0]`.

<!-- current:start -->
Current best: **maximum frequency change ≤ 316719/8000000** · @rpinho (AI-assisted staging). [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Marangola, Sheikholeslami and Bento supplied the example and identified its three compatible trees. I use their fixed observations and define the finite perturbation objective on this page. The starting value is the best witness in this package. I found no published value for the same perturbation objective. [Figure 1 and equation (1), v2](https://arxiv.org/html/2512.24930v2#S1) · [Frequency and feasibility equations](https://arxiv.org/html/2512.24930v2#S3)

The published friend analysis distinguishes squared increments from the version that also penalizes the initial state. My starting witness shrinks the paper's illustrated alternative towards its time mean by the fraction 894427/1000000. [Friend analysis](https://github.com/rpinho/math-certificates/blob/3539b91d83113480f49a4c4705ae0ce43395677d/friends/bento/j019-perfect-phylogeny-margin/REPORT.md)

## Submission

Submit one JSON object containing `parents` and `abundances`. Give the four integer parent indices with -1 at the root. Give four abundance rows in the same label order, each with four time samples. Use nonnegative integer or fraction strings with up to 80 digits per numerator or denominator. Every sample column must sum to one. The checker rebuilds the cumulative frequencies and scores the largest absolute cell difference from the four reference rows. Give a strictly smaller maximum change.
