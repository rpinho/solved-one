"""The same BAM pathname can refer to a new set of alignments."""
import pysam
from pybedtools import BedTool


def test_replaced_alignment_file(tmp_path):
    path = tmp_path / "alignments.bam"
    header = pysam.AlignmentHeader.from_references(["chr1"], [100])
    for flags in ([4, 4], [0, 4, 16], [4]):
        with pysam.AlignmentFile(str(path), "wb", header=header) as stream:
            for index, flag in enumerate(flags):
                read = pysam.AlignedSegment(header)
                read.query_name = f"read-{index}"
                read.flag = flag
                read.query_sequence = "AC"
                if not read.is_unmapped:
                    read.reference_id = 0
                    read.reference_start = index
                    read.cigarstring = "2M"
                stream.write(read)
        assert BedTool(str(path)).count() == len(flags)
