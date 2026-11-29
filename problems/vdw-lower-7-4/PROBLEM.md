# Van der Waerden lower bound W(7,4)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/vdw-lower-7-4/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate vdw-lower-7-4 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a longer interval from 1 through N with an 7-colouring that avoids monochromatic arithmetic progressions of length 4 and positive common difference. Such a colouring proves W(7,4) ≥ N+1.

<!-- current:start -->
Current best: **10845** · Luca Amaru (Synopsys). [Source](https://github.com/daniel-munro/leaps-in-bounds/blob/c563a3eaae9e1b26f07db508a6b2f9857cc3872f/certificates/van-der-waerden/van-der-waerden-7-4-lower-10845.yml). The incumbent certificate is withheld.
<!-- current:end -->

Supply JSON with colors, an ordered string with one symbol per position from 0123456. The first character is the colour of 1.

Published by Leaps in Bounds on 2026-11-24, crediting Luca Amaru and Synopsys.

[Published source](https://github.com/daniel-munro/leaps-in-bounds/blob/c563a3eaae9e1b26f07db508a6b2f9857cc3872f/certificates/van-der-waerden/van-der-waerden-7-4-lower-10845.yml)

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Values of the Van der Waerden numbers](https://lefttosolve.com/p/wp-values-of-the-van-der-waerden-numbers).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
