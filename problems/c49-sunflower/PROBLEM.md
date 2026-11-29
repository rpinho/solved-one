# Tao C49, three-sunflower-free capacity

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c49-sunflower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c49-sunflower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

A family of distinct sets is three-sunflower-free if no three members have all three pairwise intersections equal. Let `f(n)` be the largest size of such a family on `n` points. Improve the lower bound on the limsup of `f(n)^(1/n)`. [Tao table definition and bounds](https://github.com/teorth/optimizationproblems/blob/main/constants/49a.md)

<!-- current:start -->
Current best: **C49 ≥ 1.567868436047630** · André Röhrig. [Source](https://github.com/AndreRoehrig/optimization-constants-certificates/blob/812a0aa62e5ca32d6c3d09efa98045dca0bc6489/notes/c49.md). The incumbent certificate is withheld.
<!-- current:end -->

The merged table row on 27 November 2026 was Robert F. Tilley Jr.’s 20 November bound of 1.567866388204975. Arhan Canli extended it to approximately 1.567867203055880727. Röhrig’s higher certificate is in open PR #392. Both predecessors replay locally. The packet also credits Dennis Koshta and Claude’s two-pendant block, Sylla’s pendants, Claude’s small base families, IRSI’s exact transfer count, and Deuber, Erdős, Gunderson, Kostochka and Meyer’s gluing lemma. The checker uses the Cartesian partition idea from @rpinho’s round-one packet and the two-level product representation in the Canli and Röhrig replays. [Tilley and Canli](https://github.com/teorth/optimizationproblems/pull/379) · [Röhrig](https://github.com/teorth/optimizationproblems/pull/392) · [Koshta](https://github.com/teorth/optimizationproblems/pull/260) · [@rpinho round one](https://github.com/rpinho/math-certificates/tree/main/c49/round1)

Submit a JSON object with `factors` and `products`. Each factor is a list of 10-bit integer masks. A product contains a left and a right half. Each half is a union of boxes of the form `[coreMask, firstFactorIndex, secondFactorIndex]`. A box uses seven core bits and two disjoint ten-bit coordinates. The low core bit of each half is its outer port. All six coordinates are disjoint. The format allows 40 factors, 128 masks per factor, 600 products and 128 boxes per half.

The checker tests containment and equal pairwise intersections coordinate by coordinate. In a Sperner family, an intersection-equal triple with a repeated set must be constant. This lets the checker handle repeated boxes and repeated product labels without expanding billions of sets. It recomputes the four port counts from the mask data and compares exact algebraic rates.

To iterate, pair opposite port memberships and erase the two glued points. A containment lifts to a strict containment on one side if the glued bits differ. With equal bits, both sides must agree. For an intersection-equal triple, one side has zero, one or three restored ones. That side still has equal pairwise intersections and must be constant. The opposite memberships force the other side to be constant too. This preserves the antichain and sunflower-free properties and makes the chain count injective. Each new block adds 52 points. With counts in order `N00,N01,N10,N11`, the transfer matrix has rows `(N01,N00)` and `(N11,N10)`. The lower bound is its Perron root raised to the power `1/52`. The displayed decimal is rounded down and acceptance uses the exact Perron root. [Gluing and transfer-count references](https://github.com/teorth/optimizationproblems/blob/main/constants/49a.md)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Sunflower conjecture](https://lefttosolve.com/p/wp-sunflower-conjecture).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
