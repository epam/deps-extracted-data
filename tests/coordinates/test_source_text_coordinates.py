def test_source_text_coordinates(test_source_id, test_char_range, source_text_coordinates):
    assert test_source_id == source_text_coordinates.source_id.value
    assert [test_char_range] == source_text_coordinates.char_ranges
