# Erdős #7, distinct odd covering systems

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-7-odd-cover/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-7-odd-cover path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find finitely many residue classes whose moduli are pairwise distinct odd integers greater than one and whose union covers every integer. [Erdős #7](https://www.erdosproblems.com/7) · [Edition dated 22 January 2026](https://www.erdosproblems.com/history/7)

<!-- current:start -->
Current best: **No odd distinct covering system known** · Open (Erdős and Selfridge). [Checked fixture](best/certificate.json)
<!-- current:end -->

Erdős and Selfridge asked the question, sometimes with Schinzel. Hough and Nielsen require an even modulus or a modulus divisible by 3. Balister, Bollobás, Morris, Sahasrabudhe and Tiba ruled out the odd squarefree case. Later forum posts report additional exclusions for small prime support and small least common multiples. My fixture uses three odd moduli and leaves gaps. [Discussion and partial results](https://www.erdosproblems.com/forum/discuss/7)

Submit one UTF-8 JSON file. Use `classes` with 1 to 5,000 pairs `[residue,modulus]`. Each modulus can be at most $10^{12}$. Write each residue in the range from zero to its modulus minus one. The checker splits into every residue modulo a prime and substitutes in every surviving congruence. It accepts only if the resulting branches prove complete coverage. Checks exceeding a million branch-by-class operations require a verifier update.
