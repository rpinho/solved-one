# Fourth power, cube, square and positive power of two

The existence clause of part (i) asserts that every integer $n\ge2$ is $x^4+y^3+z^2+2^k$ with nonnegative integers $x,y,z$ and positive integer $k$. [OEIS A280356, revision #26 Feb 20 2018 04:35:56 UTC](https://oeis.org/history?seq=A280356) · [b-file dated 08 Feb 2018](https://oeis.org/A280356/b280356.txt)

<!-- current:start -->
Current best: **No counterexample below 2,000,000,001** · Ricardo Pinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 2 through 2,000,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 2 and 2,200,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.
