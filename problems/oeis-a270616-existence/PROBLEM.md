# Positive square, squared triangular number and generalized pentagonal number

The existence clause asserts that every positive integer is $x^2+(y(y+1)/2)^2+z(3z+1)/2$ with a positive integer $x$, a nonnegative integer $y$, and an integer $z$. [OEIS A270616, revision #14 May 30 2026 16:40:45 UTC](https://oeis.org/history?seq=A270616) · [b-file dated 08 Feb 2018](https://oeis.org/A270616/b270616.txt)

<!-- current:start -->
Current best: **No counterexample below 100,000,001** · Ricardo Pinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 1 through 100,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 1 and 200,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.
