# Perfect phylogeny · minimum identifying sample panel

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-ppm-identifying-samples/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-ppm-identifying-samples path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find the smallest subset of 16 samples that determines an eight-clone tree. Each column within a sample is a cumulative mutation count. Every clone inherits its ancestors' mutations. All trees have root 0. A rooted tree fits a sample if each mutation's count is at least the sum of its direct children's counts. That condition is equivalent to nonnegative clone counts, and the implied counts sum to the root's total. A selection identifies the reference if the reference is its only fitting rooted labeled tree.

The reference parent list is `[-1, 0, 0, 1, 1, 2, 2, 6]`. The input below has one sample per line, labeled 0 to 15 in order, and mutations in index order.

```text
87 38 34 16 4 5 11 2
84 36 37 14 12 7 17 9
62 23 33 8 12 3 19 9
71 28 39 1 17 10 16 6
92 34 57 11 9 10 29 17
71 18 47 7 7 4 29 10
86 36 40 9 13 9 15 14
78 22 38 11 2 10 23 4
81 28 37 18 7 10 25 17
88 27 49 2 10 16 21 7
67 24 36 5 2 9 9 8
95 28 53 2 17 9 31 18
70 20 40 6 12 15 22 8
61 26 30 17 3 7 6 4
93 48 40 15 14 6 28 17
100 38 44 5 14 10 26 16
```

<!-- current:start -->
Current best: **minimum ≤ 4 samples** · @rpinho (AI-assisted staging). [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Marangola, Sheikholeslami and Bento describe the ancestry-graph and sum-condition framework and cite Pradhan, El-Kebir and colleagues for bounding the number of compatible trees. I use an artificial panel of integer counts built from the displayed tree and fixed pseudorandom positive abundances. The starting witness comes from greedy set cover over exact exclusion patterns of the 262,143 alternatives. I found no published result for this panel. [Model and degeneracy, v2](https://arxiv.org/html/2512.24930v2#S3.SS2)

## Submission

Submit `{"samples": [0, 1, ...]}` with the actual list of distinct sample indices. The verifier checks whether another tree fits every selected sample. A smaller identifying panel improves the record.

You can also settle the minimum at the incumbent sample count with a `lower_bound` list in the same JSON file. Each of at most 256 entries contains a distinct alternative `parents` tree and a positive rational `weight` string of at most 60 digits per numerator or denominator. Across these trees, each sample may exclude at most one unit of total weight. If the total weight exceeds one less than the panel size, fewer samples cannot exclude every alternative. The first valid proof at the current count qualifies as a settlement.
