# Prime-complete rulers · N = 15

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a096221-n15/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a096221-n15 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Minimize the number of adjacent gaps in a ruler that uses each of the first N primes once as a gap, with any number of unit gaps. Its marks must realize every integer distance from 1 through the ruler's total length. Here N = 15.

<!-- current:start -->
Current best: **45** · Dmitry Kamenetsky. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 45, a published upper bound credited to Dmitry Kamenetsky. The [dated source archive](best/source.txt) pins [A096221 #10 Mar 11 2018 03:47:13](https://oeis.org/A096221/internal). [Witness or bound table](https://oeis.org/A096221/a096221.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"gaps":[...]} with the gaps in order as positive integers.
A submission must strictly improve the current best score.
