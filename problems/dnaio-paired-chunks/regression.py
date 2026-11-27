"""Byte comparisons on synthetic paired FASTA and FASTQ records."""
from io import BytesIO

from dnaio import FileFormatError, read_paired_chunks
import pytest


class ShortReads(BytesIO):
    def readinto(self, buffer):
        return super().readinto(memoryview(buffer)[:3])


def chunks(left, right, size, reader=BytesIO):
    return [tuple(map(bytes, pair)) for pair in read_paired_chunks(reader(left), reader(right), size)]


def test_full_second_buffer():
    left, right = b">b\nC\n", b">b\nGGG\n"
    with pytest.raises((ValueError, FileFormatError)):
        chunks(left, right, 6)


def test_exact_fit_fasta():
    first, second = b">b\nCC\n", b">b\nGG\n"
    assert chunks(first, second, 6) == [(b"", b""), (first, second)]


def test_unterminated_valid_fastq():
    first, second = b"@q\nCT\n+\n%&", b"@q\nGG\n+\n%%"
    assert chunks(first, second, 24) == [(first, second)]


def test_short_reads():
    first, second = b"@q/1\nCA\n+\n%%\n", b"@q/2\nTG\n+\n%%\n"
    assert chunks(first, second, 24, ShortReads) == [(first, second)]


def test_mixed_formats():
    with pytest.raises(FileFormatError):
        chunks(b"@q\nC\n+\n%\n", b">q\nC\n>r\nG\n", 16)


def test_truncated_tail():
    complete = b"@q\nC\n+\n%\n"
    with pytest.raises(FileFormatError):
        chunks(complete, complete + b"@", 32)


def test_nonempty_fasta_keeps_empty_pair():
    fasta = b">b\nC\n"
    assert chunks(fasta, fasta, 32) == [(b"", b""), (fasta, fasta)]
