def test_cell_coordinates(int_coordinates, test_cell_coordinates):
    column, row = int_coordinates

    assert row == test_cell_coordinates.row
    assert column == test_cell_coordinates.column
