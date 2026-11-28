# Quartic plus cubic, square and generalized pentagonal number

The existence clause of part (i) asserts that every nonnegative integer is $x^4+x^3+y^2+z(3z-1)/2$ with nonnegative integers $x,y$ and an integer $z$. [OEIS A270533, revision #19 Mar 19 2016 00:10:05 UTC](https://oeis.org/history?seq=A270533) · [b-file dated 08 Feb 2018](https://oeis.org/A270533/b270533.txt)

<!-- current:start -->
Current best: **No counterexample below 100,000,001** · Ricardo Pinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 0 through 100,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 0 and 200,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.
