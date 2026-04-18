def test_table(
    field_code,
    value,
    confidence,
    float_coordinates,
    source_bbox_coordinates,
    ef_factory,
    test_table_cell_coordinates,
):
    x, y, _, _ = float_coordinates

    test_output = ef_factory.create_table(
        field_code,
        [x],
        [y],
        [(value, confidence, test_table_cell_coordinates, [source_bbox_coordinates], None)],
        source_bbox_coordinates,
    )
    test_data = test_output.data

    assert field_code == test_output.field_code

    assert x == test_data.columns[0].x
    assert y == test_data.rows[0].y
    assert value == test_data.cells[0].value
    assert confidence == test_data.cells[0].confidence
    assert test_table_cell_coordinates == test_data.cells[0].table_cell_coordinates
    assert [source_bbox_coordinates] == test_data.cells[0].source_bbox_coordinates
    assert source_bbox_coordinates == test_data.source_bbox_coordinates
