"""Filter scored peptide-spectrum matches at two FDR cutoffs."""
import numpy as np
from pyteomics import auxiliary


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    matches = np.empty(11000, dtype=[("score", "i4"), ("decoy", "?"), ("id", "i8")])
    matches["id"] = np.arange(matches.size)
    matches["score"] = rng.integers(1, 500, size=matches.size)
    decoy = rng.random(matches.size) < 0.32
    matches["score"][decoy] //= 3
    matches["decoy"] = decoy

    def sample():
        def call():
            outputs = {}
            for cutoff in (0.02, 0.10):
                retained = auxiliary.filter(
                    matches, key="score", is_decoy="decoy", reverse=True,
                    correction=2, fdr=cutoff, remove_decoy=True, full_output=True,
                )
                outputs[f"retained-{cutoff}"] = tuple(retained[name] for name in retained.dtype.names)
            return outputs

        return call

    return sample
