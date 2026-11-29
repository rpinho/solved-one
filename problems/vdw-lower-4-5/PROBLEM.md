# Van der Waerden lower bound W(4,5)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/vdw-lower-4-5/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate vdw-lower-4-5 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a longer interval from 1 through N with an 4-colouring that avoids monochromatic arithmetic progressions of length 5 and positive common difference. Such a colouring proves W(4,5) ≥ N+1.

<!-- current:start -->
Current best: **17706** · Roland J. E. Herwig, Marijn J. H. Heule, Peter M. van Lambalgen and H. van Maaren. [Source](https://github.com/daniel-munro/leaps-in-bounds/blob/c563a3eaae9e1b26f07db508a6b2f9857cc3872f/certificates/van-der-waerden/van-der-waerden-4-5-lower-17706.yml). The incumbent certificate is withheld.
<!-- current:end -->

Supply JSON with colors, an ordered string with one symbol per position from 0123. The first character is the colour of 1.

Leaps in Bounds archives a replay of the published colouring of John R. Rabung and Mark Lotts.

[Published source](https://github.com/daniel-munro/leaps-in-bounds/blob/c563a3eaae9e1b26f07db508a6b2f9857cc3872f/certificates/van-der-waerden/van-der-waerden-4-5-lower-17706.yml)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Values of the Van der Waerden numbers](https://lefttosolve.com/p/wp-values-of-the-van-der-waerden-numbers).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
