# Banerjee–Smoot Conjecture 6.1, part 2

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/banerjee-smoot-conj61-part-2/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate banerjee-smoot-conj61-part-2 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Let p_a(n) be the coefficient of q^n in the product over positive m of (1+q^m)^a/(1−q^m)^5. For alpha ≥ 1 let delta in [0,11^alpha) satisfy 24 delta ≡ 5−a mod 11^alpha. For the admissible a, Conjecture 6.1 predicted that p_a(11^alpha n+delta) is divisible by 11^ceil(alpha/2) for every n ≥ 0. Improve the counterexample by decreasing alpha, then |a|, then n.

<!-- current:start -->
Current best: **Counterexample at alpha=3, a=40, n=0** · @AmirMakir. [Certificate](best/certificate.json)
<!-- current:end -->

@AmirMakir first gave this exact counterexample. @rpinho's AI agents reproduced it with two recurrences and a Lean proof. The packet's finite minimality scan used a from −50 through 100 and n from 0 through 5. [Earlier proof](https://github.com/AmirMakir/broken-conjectures/commit/234e28fc050dc60282f18f3a185e669d4f7cd335)

Submit integer `a`, `alpha`, `progression_index` and the claimed nonzero least residue. The verifier derives delta, checks admissibility and computes the Euler logarithmic-derivative recurrence with exact integer division. The checked range is |a| ≤ 200, n ≤ 9, alpha ≤ 3 and series index ≤ 8000. The score encodes alpha, |a| and n in that order.

[Banerjee and Smoot v1](https://arxiv.org/abs/2611.09681v1) · [Packet and referee recurrence](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/conjectures/2611-09681-conj61)
