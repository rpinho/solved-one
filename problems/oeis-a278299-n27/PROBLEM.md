# Polyominoes with every colour contact · N = 27

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a278299-n27/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a278299-n27 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Minimize the number of unit tiles in an edge-connected polyomino coloured with N colours so that every unordered pair of distinct colours shares a tile edge somewhere. Here N = 27.

<!-- current:start -->
Current best: **195** · Dmitry Kamenetsky. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 195, a published upper bound credited to Dmitry Kamenetsky. The [dated source archive](best/source.txt) pins [A278299 #87 Oct 24 2026 12:31:19](https://oeis.org/A278299/internal). [Witness or bound table](https://oeis.org/A278299/a278299.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"cells":[[row,column,colour],...]} with integer locations and colours from 0 through N−1. Tiles of the same colour may touch.
A submission must strictly improve the current best score.
