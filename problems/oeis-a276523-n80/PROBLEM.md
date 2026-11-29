# Mondrian art puzzle · N = 80

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a276523-n80/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a276523-n80 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Tile an N by N square with at least two axis-aligned rectangles of positive integer side lengths, with no two congruent up to rotation. Minimize the difference between the largest and smallest rectangle areas. Here N = 80.

<!-- current:start -->
Current best: **18** · Mia Muessig. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 18, a published upper bound credited to Mia Muessig. The [dated source archive](best/source.txt) pins [A276523 #113 Sep 07 2026 22:50:57](https://oeis.org/A276523/internal). [Witness or bound table](https://oeis.org/A276523/a276523_2.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"rectangles":[[x,y,width,height],...]} with integer coordinates for the lower left corner and positive integer lengths.
A submission must strictly improve the current best score.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Proof verification upper bound on the Mondrian Art Problem](https://lefttosolve.com/p/mse-3398377).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
