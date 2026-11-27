"""Exact expectations for synthetic, piecewise-constant BigWig tracks."""
from fractions import Fraction

import pyBigWig
import pytest


@pytest.fixture(scope="module")
def track(tmp_path_factory):
    filename = tmp_path_factory.mktemp("bigwig") / "synthetic.bw"
    with pyBigWig.open(str(filename), "w") as out:
        out.addHeader([("chr1", 100_000), ("chr2", 10_000)], maxZooms=10)
        for start, end, value in ((0, 10_000, 2), (20_000, 25_000, 3),
                                  (25_000, 30_000, -3), (40_000, 50_000, 0),
                                  (60_000, 70_000, -2.5)):
            positions = list(range(start, end, 10))
            out.addEntries(["chr1"] * len(positions), positions,
                           ends=[p + 10 for p in positions], values=[float(value)] * len(positions))
        out.addEntries(["chr2"], [0], ends=[10], values=[1.0])
    return filename


@pytest.mark.parametrize(
    "start,end,bins,expected",
    [
        (0, 10000, 1, 20000),
        (50, 9950, 1, 19800),
        (0, 10000, 10, 2000),
        (20000, 30000, 1, 0),
        (40000, 50000, 1, 0),
        (60000, 70000, 1, -25000),
        (80000, 90000, 1, None),
    ],
)
def test_zoom_sum(track, start, end, bins, expected):
    with pyBigWig.open(str(track)) as signal:
        assert signal.header()["nLevels"] > 0
        exact = signal.stats("chr1", start, end, type="sum", nBins=bins, exact=True)
        zoom = signal.stats("chr1", start, end, type="sum", nBins=bins)
        assert exact == [expected] * bins
        assert len(zoom) == bins
        if expected is None or expected == 0:
            assert zoom == [expected] * bins
        else:
            assert all(value is not None and abs(Fraction(value) - expected) <= Fraction(1, 1000)
                       for value in zoom)
