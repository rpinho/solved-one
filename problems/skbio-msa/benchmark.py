"""Alignment column operations on a seeded synthetic alignment."""
import numpy as np
from skbio import Protein, TabularMSA


def prepare(installed, work, seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    symbols = np.frombuffer(b"ACDEFGHIKLMNPQRSTVWY----", dtype=np.uint8)
    rows = symbols[rng.integers(len(symbols), size=(1000, 200))]
    rows[:, 0] = ord("A")
    rows[::3, 1] = ord(".")

    def sample():
        msa = TabularMSA([Protein(row.tobytes()) for row in rows])

        def call():
            return {
                "gaps": (msa.gap_frequencies(axis="position"),),
                "relative_gaps": (msa.gap_frequencies(axis="position", relative=True),),
                "conservation_ignore": (msa.conservation(gap_mode="ignore"),),
                "conservation_include": (msa.conservation(gap_mode="include"),),
                "consensus": (msa.consensus().values,),
                "positions": [position.values for position in msa.iter_positions(ignore_metadata=True)],
            }

        return call

    return sample
