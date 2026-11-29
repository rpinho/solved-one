# Erdős #137, powerful products of consecutive integers

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-137-powerful-product/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-137-powerful-product path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Can the product of at least three consecutive positive integers be powerful? An integer is powerful if every prime divisor has exponent at least two. [Erdős #137](https://www.erdosproblems.com/137) · [Edition dated 20 January 2026](https://www.erdosproblems.com/history/137)

<!-- current:start -->
Current best: **No powerful product known for at least three terms** · Open (Erdős and Selfridge). [Checked fixture](best/certificate.json)
<!-- current:end -->

Erdős and Selfridge proposed the problem. Their theorem rules out perfect powers, a more restrictive property. The forum gives an abc-conditional finiteness argument. My fixture uses 48, 49 and 50. The prime 3 has exponent one. [Discussion](https://www.erdosproblems.com/forum/discuss/137)

Submit one UTF-8 JSON file. Give `start` between 1 and $10^{60}$ and `factorizations` containing 3 to 250 lists, one for each successive integer, in order. Each inner list has distinct `[prime,exponent]` pairs with primes at most one billion and exponents from 1 to 500. The factorization of 1 is empty. The checker verifies primality by trial division, reconstructs each integer, and adds the exponents. The total pair limit is 1,500.
