# Atminas–Liu–Xu packing edge-colouring threshold k₁

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/atminas-liu-xu-packing-edge-k1/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate atminas-liu-xu-packing-edge-k1 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Aistis Atminas, Xujun Liu, Zihui Xu pose this in §3, Problem 3.1. [Source paper](https://arxiv.org/html/2611.22254v2#S3.Thmthm1)

> What is the exact value of $k_{1}$ and $k_{2}$?

<!-- current:start -->
Current best: **15 ≤ k₁ ≤ 17** · Aistis Atminas, Xujun Liu and Zihui Xu. [Control fixture](best/certificate.json)
<!-- current:end -->

This page offers an exact certificate for the first requested value, $k_1$.
The paper's Theorem 1.1 proves $k_1\leq17$. A graph of maximum degree at most four that
cannot be partitioned into one matching and sixteen induced matchings proves $k_1=17$.

Submit UTF-8 JSON with integer `n` from 1 to 48 and an `edges` list of at most 72 pairs of
distinct vertices numbered from 0 through `n-1`. The verifier exhausts edge assignments to both
types of colour. It uses the Solved One Erdős #149 conflict-graph construction for the induced
matchings and uses shared endpoints for the ordinary matching. It allows unused colours.
Searches beyond one million edge-selection checks are refused.

The baseline is the ten-vertex blow-up of a five-cycle in Example 1.2. It can be coloured
with one matching and fifteen induced matchings. The second requested value, $k_2$, is a
separate subquestion of Problem 3.1.
