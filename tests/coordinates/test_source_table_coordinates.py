def test_source_table_coordinates(test_source_id, test_cell_range, source_table_coordinates):
    assert test_source_id == source_table_coordinates.source_id.value
    assert [test_cell_range] == source_table_coordinates.cell_ranges
