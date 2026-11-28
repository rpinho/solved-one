"""Read explicit integer contact pixels with the stored-index query path."""
import cooler
import numpy as np
import pandas as pd


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    per_chrom = 600_000
    chroms = ["chr1", "chr2", "chr3"]
    size = per_chrom * len(chroms)
    starts = np.tile(np.arange(per_chrom, dtype=np.int64) * 1000, len(chroms))
    bins = pd.DataFrame({
        "chrom": np.repeat(chroms, per_chrom), "start": starts, "end": starts + 1000,
    })
    i = np.unique(rng.integers(0, size, size=200_000))
    j = np.minimum(i + rng.integers(0, 31, size=i.size), size - 1)
    pixels = pd.DataFrame({
        "bin1_id": i, "bin2_id": j, "count": rng.integers(1, 20, size=i.size, dtype=np.int32),
    })
    path = work / "sparse.cool"
    cooler.create_cooler(str(path), bins=bins, pixels=pixels, ordered=True)
    starts = rng.integers(0, size - 160, size=80)
    select = cooler.Cooler(str(path)).matrix(balance=False, as_pixels=True, ignore_index=False)

    def sample():
        def call():
            columns = []
            for start in starts:
                frame = select[start:start + 100, start + 5:start + 125]
                columns.append(frame.index.to_numpy())
                columns.extend(frame[name].to_numpy() for name in ("bin1_id", "bin2_id", "count"))
            return {"stored-pixels": columns}

        return call

    return sample
