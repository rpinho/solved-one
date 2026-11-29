# Tao C6a, union-closed sets

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c6a-union-closed/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c6a-union-closed path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

In a finite union-closed family with nonempty union, how small can the largest fraction of sets containing any one element be? Improve the upper bound on that infimum.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/6a.md)

<!-- current:start -->
Current best: **C6a ≤ 1/2** · Folklore, matching Frankl’s conjecture. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

The full power set of a one-element set gives the table’s upper bound. The conjecture is attributed to Péter Frankl (the 1976 conjecture, cited in his 1995 survey). The pinned table lists lower-bound work by Gilmer, Alweiss–Huang–Sellke, Chase–Lovett, Pebody, Sawin, Cambie, Yu and Liu.

## Submission

Submit a JSON object with a `sets` array of distinct nonnegative bit masks on at most 200 elements. Use at most 2,500 sets. The checker recomputes union closure and all element frequencies. The largest frequency must be below the incumbent’s exact fraction.
