# OEIS A270594(ii), omitted integers

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a270594-ii-omissions/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a270594-ii-omissions path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find the next positive integer that cannot be written as 4 pen(x)² + T(y) + hep(z) with integer x,y,z. Here pen(x)=x(3x+1)/2, T(y)=y(y+1)/2 and hep(z)=z(5z+3)/2.

<!-- current:start -->
Current best: **First omission 1,782,381** · @rpinho. [Certificate](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun conjectured the form was universal. @rpinho's AI agents found its least missing value and checked the adjacent represented values.

Submit `holes`, the increasing list of all omitted positive integers up to its last entry, at most 5,000,000. Integer bitsets certify coverage and absence simultaneously. A longer correct prefix of omissions improves the record.

[OEIS A270594(ii), checked 27 November 2026](https://oeis.org/A270594) · [Pinned packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/oeis/A270594-ii)

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).
