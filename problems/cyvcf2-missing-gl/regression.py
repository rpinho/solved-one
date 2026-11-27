"""Compare equivalent synthetic GL-only and PL-only genotype likelihoods."""
from cyvcf2 import VCF
import pytest

MAX = (1 << 31) - 1


@pytest.fixture
def records(tmp_path):
    path = tmp_path / "likelihoods.vcf"
    lines = [
        "##fileformat=VCFv4.2",
        "##contig=<ID=chr1,length=500>",
        '##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">',
        '##FORMAT=<ID=GL,Number=G,Type=Float,Description="Log likelihoods">',
        '##FORMAT=<ID=PL,Number=G,Type=Integer,Description="Phred likelihoods">',
        "#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tmix\tempty\tpartial\thaploid",
        "chr1\t10\t.\tT\tG\t50\tPASS\t.\tGT:GL\t0/1:-6,0,-4\t./.:.\t0/0:0,.,-2\t1:-3,0",
        "chr1\t20\t.\tT\tG\t50\tPASS\t.\tGT:PL\t0/1:60,0,40\t./.:.\t0/0:0,.,20\t1:30,0",
    ]
    path.write_text("\n".join(lines) + "\n")
    with VCF(str(path)) as reader:
        yield list(reader)


@pytest.mark.parametrize("shape,expected", [
    ("homref", [60, MAX, 0, 30]),
    ("het", [0, MAX, MAX, 0]),
    ("homalt", [40, MAX, 20, MAX]),
])
def test_likelihoods(records, shape, expected):
    for record in reversed(records):
        result = getattr(record, "gt_phred_ll_" + shape)
        assert result.dtype.name == "int32"
        assert result.tolist() == expected
