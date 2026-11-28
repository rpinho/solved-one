# Rosenfeld square-free words from lists

For any sequence of n lists of three symbols each, do at least as many compatible square-free words exist as there are ternary square-free words of length n? A word is square-free if it contains no nonempty consecutive block immediately repeated. A compatible word uses the i-th list at its i-th position. [arXiv:2611.26768v1](https://arxiv.org/abs/2611.26768v1)

<!-- current:start -->
Current best: **No deficit through length 7 on a four-symbol alphabet** · Matthieu Rosenfeld and Ricardo Pinho (paper and candidate sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Matthieu Rosenfeld poses this in the open problems section and proves a weaker uniform exponential growth bound. The earlier probe exhausted 5,461 list sequences up to four symbols through length seven with the first list fixed, plus 619 wider samples. The fixture uses identical lists at length 10.

Submit one UTF-8 JSON file. Give `lists` with 1 to 24 lists, each containing three distinct integer symbols from zero to one billion. The exact enumeration checks every possible appended symbol and compares the resulting count with the identical-list count. The checker has a finite work cap.
