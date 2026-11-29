# Constant-GC reverse-complement DNA code · length 9, distance 7

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-dna-gc-rc-9-7/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-dna-gc-rc-9-7 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find as many distinct length-9 words over A, C, G and T as possible. Every word has exactly 4 symbols that are C or G. The Hamming distance counts positions with unequal symbols. Distinct words must have Hamming distance at least 7. For **every** pair of codewords `x, y`, including `x = y`, the Hamming distance from `x` to the reverse complement of `y` must also be at least 7. Reverse complement means reversing the word and exchanging A with T and C with G.

<!-- current:start -->
Current best: **8** · Philippe Gaborit and Oliver D. King. [Certificate](best/certificate.json)
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON array of uppercase codeword strings. The checker verifies every word and pair and counts the valid words. It accepts only a code with strictly more than the current best.

## Sources and credit

Oliver D. King defines the fixed-GC reverse-complement problem on pages 1–2. The Gaborit–King table credits their miscellaneous construction for size 8. [Linear constructions for DNA codes](https://doi.org/10.1016/j.tcs.2004.11.004). The [Gaborit–King table](https://rambutan.umassmed.edu/king/dnacodes.html) lists the fixed-weight lower bound. King's Theorem 7 and [Brouwer's unrestricted quaternary bounds](https://aeb.win.tue.nl/codes/quaternary-1.html) imply an upper bound of 9 for this row. [Problem definition and halving bound](https://doi.org/10.37236/1726) · [Data attribution](best/ATTRIBUTION.md).
