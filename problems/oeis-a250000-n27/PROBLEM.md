# Peaceable armies of queens · N = 27

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a250000-n27/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a250000-n27 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place equal numbers of white and black queens on an N by N chessboard. No queen may attack a queen of the other colour along a row, column or diagonal. Maximize the size of each army. Here N = 27.

<!-- current:start -->
Current best: **106** · Dmitry Kamenetsky. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 106, a published lower bound credited to Dmitry Kamenetsky. The [dated source archive](best/source.txt) pins [A250000 #382 Nov 26 2026 19:28:28](https://oeis.org/A250000/internal). [Witness or bound table](https://oeis.org/A250000/a250000_3.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"armies":[[[row,column],...],[[row,column],...]]} with zero-based coordinates and one list per colour.
A submission must strictly improve the current best score.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A308632: Largest aggressor for the maximum number of peaceable coexisting queens as given in A250000.](https://lefttosolve.com/p/oeis-a308632).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
