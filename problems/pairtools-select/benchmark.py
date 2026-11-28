"""Filter synthetic mapped Hi-C pairs while dropping optional metadata."""
import sys
from unittest.mock import patch

from pairtools.cli.select import select_py


def prepare(installed, work):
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
            pos2 = pos1 + (2000 if index % 29 == 0 else 20)
            pair_type = "UU" if index % 3 else "UR"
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
