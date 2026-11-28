"""Filter synthetic mapped Hi-C pairs while dropping optional metadata."""
from random import Random
import sys
from unittest.mock import patch

from pairtools.cli.select import select_py


def prepare(installed, work, seed):
    rng = Random(seed)
    long_stride, unpaired_stride = rng.randrange(23, 37), rng.randrange(3, 6)
    long_offset, unpaired_offset = rng.randrange(long_stride), rng.randrange(unpaired_stride)
    input_path = work / "reads.pairs"
    output_path = work / "selected.pairs"
    with input_path.open("w", encoding="ascii") as stream:
        stream.write(
            "## pairs format v1.0\n"
            "#chromsize: chr1 10000000\n"
            "#columns: readID chrom1 pos1 chrom2 pos2 strand1 strand2 pair_type mapq1 mapq2 tag1 tag2\n"
        )
        for index in range(240000):
            pos1 = index * 11 + 1
            pos2 = pos1 + (2000 if index % long_stride == long_offset else 20)
            pair_type = "UR" if index % unpaired_stride == unpaired_offset else "UU"
            stream.write(f"pair-{index}\tchr1\t{pos1}\tchr1\t{pos2}\t+\t-\t"
                         f"{pair_type}\t60\t42\tbucket-{index % 101}\tgroup-{index % 7}\n")

    def sample():
        def call():
            with patch.object(sys, "argv", ["pairtools", "select", "reads.pairs"]):
                select_py(
                    condition='pair_type == "UU" and pos2 - pos1 > 500',
                    pairs_path=str(input_path), output=str(output_path), output_rest=None,
                    chrom_subset=None, startup_code=None, type_cast=(), remove_columns="tag1,tag2",
                )
            return {"selected": output_path}

        return call

    return sample
