def test_key_value(
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_key = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_value = fd_factory.create_string(value, [source_table_coordinates], confidence)

    test_output = fd_factory.create_key_value_pair(test_key, test_value)

    assert test_key == test_output.key
    assert test_value == test_output.value
