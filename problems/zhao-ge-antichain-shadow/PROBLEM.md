# Zhao–Ge antichain shadow

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/zhao-ge-antichain-shadow/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate zhao-ge-antichain-shadow path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Take a nonempty antichain of subsets of an n-element set. Suppose every member has size at least d+1 and the VC dimension is at most d, where d is positive. The family should have at most as many members as its d-shadow (the d-element subsets contained in some member). Equality should hold exactly for full families of r-subsets of an (r+d)-element set, with r>d. [arXiv:2611.24505v1](https://arxiv.org/abs/2611.24505v1)

<!-- current:start -->
Current best: **No counterexample through ground-set size 7** · @rpinho (round-2 sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Xiaochen Zhao and Gennian Ge state this as Conjecture 1, extending a result for uniform families and a conjecture of Péter Frankl. The round-2 sweep used labeled antichain enumeration through order 6 and exact traces and batches at order 7. I replay one of the paper's equality cases with d=2 and r=3.

Submit one UTF-8 JSON file. Use integers `n` from 2 to 256 and `d` from 1 to n minus one, plus `family` containing at most 2,500 positive subset masks. Bit i represents element i, starting at zero. The checker tests incomparability and the size conditions. It checks that no (d+1)-set realizes every possible intersection with the family, then builds the shadow and checks both directions of the equality clause. A finite work cap applies.
