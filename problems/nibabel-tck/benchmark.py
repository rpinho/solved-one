"""Write a ragged, in-memory tractogram in the TCK format."""
import numpy as np
from nibabel.streamlines import TckFile, Tractogram


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    lengths = rng.integers(4, 43, size=35000)
    offsets = np.cumsum(lengths)[:-1]
    points = rng.normal(loc=0, scale=25, size=(int(lengths.sum()), 3)).astype("f4")
    streamlines = np.split(points, offsets)
    tractogram = Tractogram(streamlines, affine_to_rasmm=np.eye(4))
    # A nonidentity affine exercises the same file writer's conversion path.
    affine = np.eye(4)
    affine[:3, 3] = (3.5, -2, 0.25)
    small = Tractogram(streamlines[::100], affine_to_rasmm=affine)

    def sample():
        def call():
            large_file = work / "rasmm.tck"
            small_file = work / "transformed.tck"
            TckFile(tractogram).save(large_file)
            TckFile(small).save(small_file)
            return {"rasmm": large_file, "translated": small_file}

        return call

    return sample
