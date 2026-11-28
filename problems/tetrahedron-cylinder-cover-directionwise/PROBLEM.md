# Tetrahedron directionwise cylinder covering

Cover a tetrahedron by finitely many cylinders with planar bases. Minimise the sum of the base areas, where each area is divided by the projected area of the tetrahedron perpendicular to that cylinder's axis. This is the directionwise version of the half-area question and is affine-invariant.

<!-- current:start -->
Current best: **Directionwise ratio ≤ 0.446722247312422250269020** · Ricardo Pinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

The OpenAI problem 100 papers established the two normalizations and showed how to construct angular covers below one half. Ricardo Pinho's finite LP certificate gives the directionwise cost carried here.

Submit the angular family and `dual_codes` as in the attached certificate. The checker verifies every angular-pair coverage dual and sums the directionwise normalized terms. In the right-angle tetrahedron coordinates of the packet each term is a ratio of a determinant and a sum of two maxima. The exact score is rounded upwards term by term to 24 decimal places.

[OpenAI problem 100](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/100.md) · [Prior explicit cover and directionwise formula](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/tetrahedron-cover)
