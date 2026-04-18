def test_key_value(
    field_code,
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
    ef_factory,
):
    test_output = ef_factory.create_key_value_pair(
        field_code,
        fd_factory.create_string(value, [source_bbox_coordinates], confidence),
        fd_factory.create_string(value.upper(), [source_table_coordinates], confidence),
    )
    test_data = test_output.data
    test_key = test_data.key
    test_value = test_data.value

    assert field_code == test_output.field_code

    assert value == test_key.value
    assert confidence == test_key.confidence
    assert [source_bbox_coordinates] == test_key.source_bbox_coordinates

    assert value.upper() == test_value.value
    assert confidence == test_value.confidence
    assert [source_table_coordinates] == test_value.source_table_coordinates
