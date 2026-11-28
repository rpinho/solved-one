"""Partial bins and missing values from deepTools PR #1507 (MIT)."""
from pathlib import Path

import deeptools
from deeptools import bigwigCompare
import pyBigWig
import pytest


@pytest.mark.parametrize("use_numpy", [0, 1])
def test_partial_bins(tmp_path, monkeypatch, use_numpy):
    assert pyBigWig.numpy
    monkeypatch.setattr(pyBigWig, "numpy", use_numpy)
    fixtures = Path(deeptools.__file__).parent / "test" / "test_data"
    output = tmp_path / "compared.bg"
    args = [
        "-b1", str(fixtures / "testA_skipNAs.bw"),
        "-b2", str(fixtures / "testB_skipNAs.bw"),
        "--operation", "mean", "--binSize", "75", "--fixedStep",
        "--outFileFormat", "bedgraph", "-o", str(output),
    ]
    bigwigCompare.main(args)
    assert output.read_bytes() == b"3R\t0\t75\t0.166667\n3R\t75\t150\t0.833333\n3R\t150\t200\t1.5\n"
    bigwigCompare.main(args + ["--skipNAs"])
    assert output.read_bytes() == b"3R\t0\t75\tnan\n3R\t75\t150\tnan\n3R\t150\t200\t1.5\n"
