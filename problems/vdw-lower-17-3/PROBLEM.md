# Van der Waerden lower bound W(17,3)

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/vdw-lower-17-3/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate vdw-lower-17-3 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a longer interval from 1 through N with an 17-colouring that avoids monochromatic arithmetic progressions of length 3 and positive common difference. Such a colouring proves W(17,3) ≥ N+1.

<!-- current:start -->
Current best: **3621** · Younes Mouhib. [Certificate](best/certificate.json)
<!-- current:end -->

Supply JSON with colors, an ordered string with one symbol per position from 0123456789abcdefg. The first character is the colour of 1.

Published in arXiv:2611.22205. The source letters have been converted to single ordered alphanumeric colour symbols.

[Published source](https://github.com/ysmouhib/hj-vdw-reproducibility/blob/13822604a0366274e486d4e139bbbb30015e3a83/certificates/vdw/W_17_3_N3620.json)

[Author licence](https://github.com/ysmouhib/hj-vdw-reproducibility/blob/13822604a0366274e486d4e139bbbb30015e3a83/LICENSE). Converted to the Solved One colour string.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Values of the Van der Waerden numbers](https://lefttosolve.com/p/wp-values-of-the-van-der-waerden-numbers).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
