# Erdős #1183, f(23) upper bound

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-1183-f23/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-1183-f23 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Two-colour all subsets of a 23-element set. For each colouring take the size of its largest monochromatic family closed under union and intersection. The minimum of those sizes is f(23). The unconditional interval is [13,14]. Determine which endpoint is the value.

<!-- current:start -->
Current best: **f(23) ≤ 14** · @rpinho (exact upper certificate). [Certificate](best/certificate.json)
<!-- current:end -->

Deep Bhattacharjee and Ushashi Bhattacharya stated exact values through 20. The value 12 at n=20 and 13 at n=22 use the computer-assisted window lemma in Bhattacharjee, Mandal and Bhattacharya's manuscript. The independently replayed numerical upper bound is by @rpinho's AI agents. [BLLM values](https://github.com/creelie/eBLLM/blob/241326bbba4726afde74ae1858265878b2176c59/paper/bllm/paper/sections/sec10d_crossing.tex) · [BMB](https://github.com/anaxia-research/Erdos-1183/blob/2842ef3a58604a8f4b35271d5753c2bf9bdecd0b/paper/Erdos.tex)

Submit a JSON rank word, integer upper bound and two base64-encoded gzip proof trees as in the certificate. The trees must exhaust the weighted-poset representation of sublattices for their respective colours. A proof of the upper endpoint uses kind `lower`, with a list `families` of closed families of at least the upper endpoint's size, given as subset masks, and `resolutions`. Each family in order gives two initial clauses, first positive and then negative, with a variable of index 1+mask for each subset. An entry [a,b,pivot] resolves zero-based earlier clause indices a and b at the positive variable pivot. The last clause must be empty.

[Problem](https://www.erdosproblems.com/1183) · [Packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/erdos/1183)

## What CI checks

CI checks the submitted proof trees: they must exhaust the weighted-poset representation of sublattices, and each resolution step is replayed exactly. It does not check that this representation captures every closed family. That equivalence, and the window lemma behind the published endpoints, are premises from the cited manuscripts and are not refereed here.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 1183 — i](https://lefttosolve.com/p/Erdos1183.erdos_1183.parts.i).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
