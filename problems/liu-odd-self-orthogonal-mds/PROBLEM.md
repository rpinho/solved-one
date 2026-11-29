# Liu Conjecture 2, odd self-orthogonal MDS codes

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/liu-odd-self-orthogonal-mds/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate liu-odd-self-orthogonal-mds path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Shu Liu pose this in §1.2, Conjecture 2. [Source paper](https://arxiv.org/html/2611.30048v1#Thmconjecture2)

> For odd $q$, there do not exist any $[n,k]=[q+1,(q-1)/2]$ self-orthogonal MDS codes.

<!-- current:start -->
Current best: **No odd self-orthogonal MDS code at the stated parameters is known** · Shu Liu. [Control fixture](best/certificate.json)
<!-- current:end -->

Submit a UTF-8 JSON file containing `prime`, `modulus`, and `generator`.
The first is the odd characteristic $p$. The second is a monic polynomial written as its
coefficients in increasing degree. Its degree $e$ must be 1 or 2, with $q=p^e\leq17$.
Represent a field element by the integer whose base-$p$ digits are its polynomial coefficients
in increasing degree, with zero represented by 0 and one by 1. The generator has exactly
$(q-1)/2$ rows and $q+1$ columns.

The verifier checks that the quotient is a field, verifies the Euclidean Gram matrix is zero,
and checks that every maximal column minor is nonsingular. Together these checks give exact
dimension, self-orthogonality and the MDS condition. The small-field limits bound verification
cost. Any accepted matrix is a counterexample to Conjecture 2 in its stated domain.

Liu verifies nonexistence at $q=3,5$ and gives further evidence for codes contained in a
self-dual MDS code. The fixture is a self-orthogonal non-MDS matrix at $q=5$.
