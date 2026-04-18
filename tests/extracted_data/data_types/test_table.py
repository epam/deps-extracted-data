import pytest

from deps_extracted_data import IllegalArgument, Table, TableColumn, TableRow


def test_ok(build_cols_rows, make_cell):
    cols, rows = build_cols_rows(3, 2)

    cells = [
        make_cell("A", 0, 0),
        make_cell("B", 1, 0),
        make_cell("C", 2, 0),
        make_cell("D", 0, 1),
        make_cell("E", 1, 1),
        make_cell("F", 2, 1),
    ]

    Table(columns=cols, rows=rows, cells=cells)


def test_overlap_detected(build_cols_rows, make_cell):
    cols, rows = build_cols_rows(2, 2)

    cell_a = make_cell("A", col=0, row=0, cs=2, rs=1)
    cell_b = make_cell("B", col=1, row=0)

    with pytest.raises(IllegalArgument):
        Table(columns=cols, rows=rows, cells=[cell_a, cell_b])
