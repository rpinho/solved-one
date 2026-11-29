# Toroidal queen domination · N = 296

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a279402-n296/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a279402-n296 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Minimize the number of queens needed to occupy or attack every cell of an N by N toroidal chessboard. Rows, columns and both diagonals wrap modulo N. Here N = 296.

<!-- current:start -->
Current best: **148** · Christina M. Mynhardt. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 148, a published upper bound credited to Christina M. Mynhardt. The [dated source archive](best/source.txt) pins [A279402 #29 Jul 13 2026 14:36:51](https://oeis.org/A279402/internal). [Witness or bound table](https://doi.org/10.7151/dmgt.1193).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"points":[[row,column],...]} with distinct integer coordinates from 0 through N−1.
A submission must strictly improve the current best score.
