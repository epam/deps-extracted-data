import pytest

from deps_extracted_data import SourceBboxCoordinates


def test_string_bbox(field_code, value, confidence, source_bbox_coordinates, ef_factory):
    test_output = ef_factory.create_string(field_code, value, [source_bbox_coordinates], confidence)
    test_data = test_output.data

    assert field_code == test_output.field_code
    assert value == test_data.value
    assert confidence == test_data.confidence
    assert [source_bbox_coordinates] == test_data.source_bbox_coordinates


def test_string_table(field_code, value, confidence, source_table_coordinates, ef_factory):
    test_output = ef_factory.create_string(field_code, value, [source_table_coordinates], confidence)
    test_data = test_output.data

    assert field_code == test_output.field_code
    assert value == test_data.value
    assert confidence == test_data.confidence
    assert [source_table_coordinates] == test_data.source_table_coordinates


def test_string_text(field_code, value, confidence, source_text_coordinates, ef_factory):
    test_output = ef_factory.create_string(field_code, value, [source_text_coordinates], confidence)
    test_data = test_output.data

    assert field_code == test_output.field_code
    assert value == test_data.value
    assert confidence == test_data.confidence
    assert [source_text_coordinates] == test_data.source_text_coordinates


def test_string_wrong(field_code, value, confidence, ef_factory):
    with pytest.raises(RuntimeError):
        ef_factory.create_string(field_code, value, [], confidence)

    with pytest.raises(RuntimeError):
        ef_factory.create_string(field_code, value, 1, confidence)

    with pytest.raises(RuntimeError):
        ef_factory.create_string(field_code, value, [1], confidence)


def test_checkbox_bbox(field_code, checkbox_value, confidence, source_bbox_coordinates, ef_factory):
    test_output = ef_factory.create_checkbox(field_code, checkbox_value, [source_bbox_coordinates], confidence)
    test_data = test_output.data

    assert field_code == test_output.field_code
    assert checkbox_value == test_data.value
    assert confidence == test_data.confidence
    assert [source_bbox_coordinates] == test_data.source_bbox_coordinates


def test_checkbox_table(field_code, checkbox_value, confidence, source_table_coordinates, ef_factory):
    test_output = ef_factory.create_checkbox(field_code, checkbox_value, [source_table_coordinates], confidence)
    test_data = test_output.data

    assert field_code == test_output.field_code
    assert checkbox_value == test_data.value
    assert confidence == test_data.confidence
    assert [source_table_coordinates] == test_data.source_table_coordinates


def test_checkbox_text(field_code, checkbox_value, confidence, source_text_coordinates, ef_factory):
    test_output = ef_factory.create_checkbox(field_code, checkbox_value, [source_text_coordinates], confidence)
    test_data = test_output.data

    assert field_code == test_output.field_code
    assert checkbox_value == test_data.value
    assert confidence == test_data.confidence
    assert [source_text_coordinates] == test_data.source_text_coordinates


def test_checkbox_wrong(field_code, checkbox_value, confidence, ef_factory):
    with pytest.raises(RuntimeError):
        ef_factory.create_checkbox(field_code, checkbox_value, [], confidence)

    with pytest.raises(RuntimeError):
        ef_factory.create_checkbox(field_code, checkbox_value, 1, confidence)

    with pytest.raises(RuntimeError):
        ef_factory.create_checkbox(field_code, checkbox_value, [1], confidence)


def test_merging(field_code, value, confidence, source_bbox_coordinates, ef_factory, extracted_string):
    test_output = ef_factory.create_string(field_code, value, [source_bbox_coordinates], confidence)
    test_data = test_output.data
    another_data = extracted_string.data
    test_data.merge(another_data)

    assert test_data.value == f"{value}\n{another_data.value}"
    assert test_data.source_bbox_coordinates == [source_bbox_coordinates, *another_data.source_bbox_coordinates]
    assert test_data.confidence == (confidence + another_data.confidence) / 2


def test_is_equal__valid_output(field_code, value, confidence, source_bbox_coordinates, ef_factory, extracted_string):
    field1 = ef_factory.create_string(field_code, value, [source_bbox_coordinates], confidence)

    equal_field = ef_factory.create_string(field_code, value, [source_bbox_coordinates], confidence)
    equal_field.data.__dict__["_id"] = field1.data.id
    assert field1 == equal_field

    field_with_other_code = ef_factory.create_string(f"other{field_code}", value, [source_bbox_coordinates], confidence)
    field_with_other_code.data.__dict__["_id"] = field1.data.id
    assert field1 != field_with_other_code

    field_with_other_value = ef_factory.create_string(
        field_code, f"other{value}", [source_bbox_coordinates], confidence
    )
    field_with_other_code.data.__dict__["_id"] = field1.data.id
    assert field1 != field_with_other_value

    field_with_other_coordinates = ef_factory.create_string(
        field_code,
        value,
        [SourceBboxCoordinates(f"other_{source_bbox_coordinates.source_id}", source_bbox_coordinates.bboxes)],
        confidence,
    )
    field_with_other_coordinates.data.__dict__["_id"] = field1.data.id
    assert field1 != field_with_other_coordinates

    field_with_other_confidence = ef_factory.create_string(
        field_code, value, [source_bbox_coordinates], min(confidence + 0.3, 1.0)
    )
    field_with_other_coordinates.data.__dict__["_id"] = field1.data.id
    assert field1 != field_with_other_confidence
