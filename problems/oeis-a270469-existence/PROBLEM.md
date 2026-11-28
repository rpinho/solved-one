# Cube, pronic and signed octagonal term

The existence clause of part (i) asserts that every positive integer is $x^3+y(y+1)+z(3z+2)$ with nonnegative integers $x,y$ and a nonzero integer $z$. [OEIS A270469, revision #11 Mar 17 2016 19:05:38 UTC](https://oeis.org/history?seq=A270469) · [b-file dated 08 Feb 2018](https://oeis.org/A270469/b270469.txt)

<!-- current:start -->
Current best: **No counterexample below 100,000,001** · Ricardo Pinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 1 through 100,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 1 and 130,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.
