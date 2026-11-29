# Rossi adjacent permutohedron ranks

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/rossi-permutohedron-hall/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate rossi-permutohedron-hall path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Arrange the partitions of an n-element set into ordered nonempty blocks by the number of blocks. Join adjacent ranks by splitting one block into two ordered nonempty blocks, or equivalently by merging consecutive blocks. Conjecture 1.2 says each pair of adjacent ranks has a matching saturating the smaller rank. [arXiv:2611.34537v1](https://arxiv.org/abs/2611.34537v1)

<!-- current:start -->
Current best: **No ordinary Hall deficit through order 32** · Giovanni Rossi and @rpinho (paper and round-2 sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Rossi proved the theorem outside a rank window and derived a compression by ordered block sizes. The round-2 sweep checked 307 rank pairs in integer flow, covering all orders through 32 together with the theorem. The sample uses all two-block orbits at order 3. Rossi's normalized matching counterexample is included as a control for the ordinary count.

Submit one UTF-8 JSON file. Give `n` from 2 to 256, `j` from 1 to n minus one, and a nonempty list `small_side_bar_masks` of at most 20,000 distinct integer masks. Bit i marks a cut after position i+1 in the block-size composition. The checker determines the smaller of ranks j and j+1 from exact rank sizes and uses rank j for a tie. Every selected mask represents all labelings of that block composition. The checker enumerates neighboring compositions by adding or removing one bar and uses multinomial counts for both unions. It accepts only if the neighbor union is strictly smaller. A finite work cap applies.
