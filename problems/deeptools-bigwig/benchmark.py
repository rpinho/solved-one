"""Two synthetic 40 Mb coverage tracks and the public mean-rebinning entry points."""
from functools import partial

import numpy as np
import pyBigWig
from deeptools import bigwigAverage, bigwigCompare


def make_track(path, seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    with pyBigWig.open(str(path), "w") as bw:
        bw.addHeader([("chrBench", 40_000_000)])
        for offset in range(0, 40_000_000, 1_000_000):
            start = np.arange(offset, offset + 1_000_000, 97)
            keep = rng.integers(10, size=start.size) != 0
            start = start[keep]
            end = np.minimum(start + 83, offset + 1_000_000)
            values = rng.integers(1, 129, size=start.size) / 16
            bw.addEntries(["chrBench"] * start.size, start.tolist(),
                          ends=end.tolist(), values=values.tolist())


def prepare(installed, work, seed):
    if not pyBigWig.numpy:
        raise RuntimeError("pyBigWig must support NumPy")
    first, second = work / "a.bw", work / "b.bw"
    first_seed, second_seed = np.random.SeedSequence(seed).spawn(2)
    make_track(first, first_seed)
    make_track(second, second_seed)
    common = ["--binSize", "50", "--numberOfProcessors", "1", "--outFileFormat", "bedgraph"]
    compare, average = work / "compare.bg", work / "average.bg"

    def call(comparison, averaging):
        # Reuse the file paths after clearing the previous sample.
        bigwigCompare.main(comparison)
        bigwigAverage.main(averaging)
        return {"bigwigCompare": compare, "bigwigAverage": average}

    def sample():
        compare.unlink(missing_ok=True)
        average.unlink(missing_ok=True)
        return partial(call,
                       ["-b1", str(first), "-b2", str(second), "--operation", "mean",
                        "-o", str(compare), *common],
                       ["--bigwigs", str(first), str(second), "-o", str(average), *common])

    return sample
