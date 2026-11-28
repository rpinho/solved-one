# Dataset attribution

Hao Zhang and Alex Kamenev, *3D Ising Spin Glass Solutions*, version 1.0.1, [Zenodo](https://doi.org/10.5281/zenodo.16547191), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The source members are `SpinGlassData/N_263_realization_1/J.npz` and `solution.npz`. The archive records the method as cyclic quantum annealing followed by digital cooling. [Paper](https://doi.org/10.1103/3bkn-v5rd).

The JSON adaptation preserves the sorted original spin IDs. It stores each released binary64 coupling exactly by multiplying its binary rational by the common integer `scale`. `certificate.json` stores the original spins in that same order. The global spin-flip and serialization controls adapt the archived spin assignment.
