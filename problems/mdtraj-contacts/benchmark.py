"""The default residue contact map of MDTraj's bundled 4BFQ structure."""
import mdtraj as md
import numpy as np


def prepare(installed, work, seed):
    pdb = installed / "mdtraj-tests" / "data" / "4BFQ.pdb"

    def sample():
        trajectory = md.load(pdb)
        rng = np.random.default_rng(seed)
        trajectory.xyz[:] += rng.normal(0, 0.001, size=trajectory.xyz.shape).astype(np.float32)

        def call():
            distances, pairs = md.compute_contacts(trajectory)
            return {"distances": (distances,), "residue_pairs": (pairs,)}

        return call

    return sample
