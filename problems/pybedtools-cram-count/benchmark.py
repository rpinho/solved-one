"""Count mapped and unmapped alignments in synthetic CRAM files."""
import json
from random import Random

from pybedtools import BedTool
import pysam


def prepare(installed, work, seed):
    header = pysam.AlignmentHeader.from_references(["chr1"], [200000])
    path = work / "reads.cram"
    small_path = work / "flagset.cram"
    flags = (0, 16, 4, 256, 512, 1024, 2048)
    rng = Random(seed)
    for destination, size in ((path, rng.randrange(88_000, 92_001)),
                              (small_path, rng.randrange(14, 25))):
        with pysam.AlignmentFile(destination, "wc", header=header, format_options=[b"no_ref=1"]) as stream:
            read = pysam.AlignedSegment(header)
            read.query_sequence = "ACGT" * 19
            for index in range(size):
                read.query_name = f"synthetic-{index}"
                read.flag = flags[index % len(flags)]
                read.reference_id = -1 if read.is_unmapped else 0
                read.reference_start = -1 if read.is_unmapped else index * 2
                read.mapping_quality = 0 if read.is_unmapped else 50
                read.cigarstring = None if read.is_unmapped else "76M"
                stream.write(read)
    bed_path = work / "intervals.bed"
    bed_path.write_text("chr1\t0\t5\nchr1\t11\t15\n")

    def sample():
        def call():
            return {
                name: json.dumps(BedTool(str(file)).count()).encode()
                for name, file in (("reads", path), ("flagset", small_path), ("bed", bed_path))
            }

        return call

    return sample
