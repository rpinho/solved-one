"""Random dense Hi-C windows from a synthetic symmetric contact map."""
import cooler
import numpy as np
import pandas as pd


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    size = 1_500_000
    path = work / "genome.cool"
    bins = pd.DataFrame({"chrom": "chr1", "start": np.arange(size) * 1000})
    bins["end"] = bins["start"] + 1000
    diagonal = np.arange(size, dtype=np.int64)
    pixels = pd.DataFrame({
        "bin1_id": diagonal, "bin2_id": diagonal,
        "count": rng.integers(1, 100, size=size, dtype=np.int32),
    })
    second = pd.DataFrame({
        "bin1_id": diagonal[:-5], "bin2_id": diagonal[:-5] + 5,
        "count": rng.integers(1, 50, size=size - 5, dtype=np.int32),
    })
    pixels = pd.concat([pixels, second], ignore_index=True).sort_values(["bin1_id", "bin2_id"])
    cooler.create_cooler(str(path), bins=bins, pixels=pixels, ordered=True)
    windows = rng.integers(0, size - 80, size=64)
    select = cooler.Cooler(str(path)).matrix(balance=False)

    def sample():
        def call():
            matrices = []
            for start in windows:
                row = slice(start, start + 64)
                col = slice(start + 8, start + 72)
                matrices.extend((select[row, col], select[col, row]))
            return {"windows": matrices}

        return call

    return sample
