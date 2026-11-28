"""Score ranked peptide-spectrum matches with the finite-sample correction."""
import numpy as np
from pyteomics import auxiliary


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    matches = np.empty(10000, dtype=[("score", "f8"), ("decoy", "?"), ("id", "i8")])
    matches["id"] = np.arange(matches.size)
    matches["score"] = rng.normal(size=matches.size)
    decoy = rng.random(matches.size) < 0.3
    matches["score"][decoy] -= 2
    matches["decoy"] = decoy

    def sample():
        def call():
            return {
                f"formula-{formula}": (auxiliary.qvalues(
                    matches, key="score", is_decoy="decoy", reverse=True,
                    correction=2, formula=formula, remove_decoy=False,
                ),)
                for formula in (1, 2)
            }

        return call

    return sample
