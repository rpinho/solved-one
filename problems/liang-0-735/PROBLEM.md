# Liang misère octal game 0.735

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/liang-0-735/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate liang-0-735 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

In misère octal game 0.735, consider positions whose largest heap has size at least 8. If the second heap has size below 2, subtract 4 from the largest heap. Otherwise subtract 2 from both largest heaps. Does the prescribed reduction always preserve the winner under perfect play? A missing second heap has size zero. A player with no legal move wins.

<!-- current:start -->
Current best: **Open, agrees on 3,187,615 eligible positions through 56 tokens** · Open (Kai Liang). [Certificate](best/certificate.json)
<!-- current:end -->

Kai Liang printed the tuple. @rpinho's AI agents checked the exact finite sweep by adapting the forward recurrence from the packet.

Submit a JSON object of kind `pair` with `P` and `N` heap lists in decreasing order, each totaling at most 76 tokens. A prescribed reduction must take one list to the other, and the recurrence checks both outcomes. A proof may be submitted as kind `monoid` with a `product` table of a finite commutative monoid with identity zero, `P_classes` and an eventually periodic heap map given as `heap_prefix` and `heap_period` starting at heap size one. The checker verifies the outcome recurrence on the complete product of attainable position profiles and the two reduction identities. It scores an open row as 0 and either verified resolution as 1.

[Liang v2, Definition 3.4 and p. 27](https://arxiv.org/pdf/2608.13273v2#page=27) · [Packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/games/liang-2608-13273-misere)

## What CI checks

CI checks outcome preservation for Liang's printed tuple (4, 4, 0, 2). Definition 3.4 also calls for lexicographic minimality when identifying the parameters of a game. The submission target here is preservation for the printed tuple.
