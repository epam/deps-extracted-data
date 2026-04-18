def test_cell_coordinates(test_cell_coordinates, test_cell_range):
    assert test_cell_coordinates == test_cell_range.begin
    assert test_cell_coordinates == test_cell_range.end
