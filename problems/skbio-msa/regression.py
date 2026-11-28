"""Equal-sized alignments can have different columns and gap counts."""
from skbio import Protein, TabularMSA


def test_distinct_alignments_of_the_same_shape():
    for rows in (("AC-", ".DE"), ("FGH", "I-K"), ("AC-", ".DE")):
        alignment = TabularMSA([Protein(row) for row in rows])
        columns = ["".join(column) for column in zip(*rows)]
        observed = alignment.iter_positions(ignore_metadata=True)
        assert [str(position) for position in observed] == columns
        reversed_positions = alignment.iter_positions(reverse=True, ignore_metadata=True)
        assert [str(position) for position in reversed_positions] == columns[::-1]
        column_gaps = [column.count("-") + column.count(".") for column in columns]
        row_gaps = [row.count("-") + row.count(".") for row in rows]
        assert alignment.gap_frequencies(axis="sequence").tolist() == column_gaps
        assert alignment.gap_frequencies(axis="position").tolist() == row_gaps
