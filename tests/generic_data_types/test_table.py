def test_table(value, confidence, float_coordinates, source_bbox_coordinates, fd_factory, test_table_cell_coordinates):
    x, y, _, _ = float_coordinates

    test_output = fd_factory.create_table(
        [x],
        [y],
        [(value, confidence, test_table_cell_coordinates, [source_bbox_coordinates], None)],
        source_bbox_coordinates,
    )

    assert x == test_output.columns[0].x
    assert y == test_output.rows[0].y
    assert value == test_output.cells[0].value
    assert confidence == test_output.cells[0].confidence
    assert [source_bbox_coordinates] == test_output.cells[0].source_bbox_coordinates
    assert source_bbox_coordinates == test_output.source_bbox_coordinates
