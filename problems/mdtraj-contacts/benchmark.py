"""The default residue contact map of MDTraj's bundled 4BFQ structure."""
import mdtraj as md


def prepare(installed, work):
    pdb = installed / "mdtraj-tests" / "data" / "4BFQ.pdb"

    def sample():
        trajectory = md.load(pdb)

        def call():
            distances, pairs = md.compute_contacts(trajectory)
            return {"distances": (distances,), "residue_pairs": (pairs,)}

        return call

    return sample
