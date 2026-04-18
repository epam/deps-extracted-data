import pytest


def test_string_bbox(value, confidence, source_bbox_coordinates, fd_factory):
    test_output = fd_factory.create_string(value, [source_bbox_coordinates], confidence)

    assert value == test_output.value
    assert confidence == test_output.confidence
    assert [source_bbox_coordinates] == test_output.source_bbox_coordinates


def test_string_table(value, confidence, source_table_coordinates, fd_factory):
    test_output = fd_factory.create_string(value, [source_table_coordinates], confidence)

    assert value == test_output.value
    assert confidence == test_output.confidence
    assert [source_table_coordinates] == test_output.source_table_coordinates


def test_string_text(value, confidence, source_text_coordinates, fd_factory):
    test_output = fd_factory.create_string(value, [source_text_coordinates], confidence)

    assert value == test_output.value
    assert confidence == test_output.confidence
    assert [source_text_coordinates] == test_output.source_text_coordinates


def test_string_wrong(value, confidence, fd_factory):
    with pytest.raises(RuntimeError):
        fd_factory.create_string(value, [], confidence)

    with pytest.raises(RuntimeError):
        fd_factory.create_string(value, 1, confidence)

    with pytest.raises(RuntimeError):
        fd_factory.create_string(value, [1], confidence)


def test_checkbox_bbox(checkbox_value, confidence, source_bbox_coordinates, fd_factory):
    test_output = fd_factory.create_checkbox(checkbox_value, [source_bbox_coordinates], confidence)

    assert checkbox_value == test_output.value
    assert confidence == test_output.confidence
    assert [source_bbox_coordinates] == test_output.source_bbox_coordinates


def test_checkbox_table(checkbox_value, confidence, source_table_coordinates, fd_factory):
    test_output = fd_factory.create_checkbox(checkbox_value, [source_table_coordinates], confidence)

    assert checkbox_value == test_output.value
    assert confidence == test_output.confidence
    assert [source_table_coordinates] == test_output.source_table_coordinates


def test_checkbox_text(checkbox_value, confidence, source_text_coordinates, fd_factory):
    test_output = fd_factory.create_checkbox(checkbox_value, [source_text_coordinates], confidence)

    assert checkbox_value == test_output.value
    assert confidence == test_output.confidence
    assert [source_text_coordinates] == test_output.source_text_coordinates


def test_checkbox_wrong(checkbox_value, confidence, fd_factory):
    with pytest.raises(RuntimeError):
        fd_factory.create_checkbox(checkbox_value, [], confidence)

    with pytest.raises(RuntimeError):
        fd_factory.create_checkbox(checkbox_value, 1, confidence)

    with pytest.raises(RuntimeError):
        fd_factory.create_checkbox(checkbox_value, [1], confidence)


def test_string_without_coordinates(value, confidence, fd_factory):
    test_output = fd_factory.create_string(
        value=value,
        confidence=confidence,
    )

    assert value == test_output.value
    assert confidence == test_output.confidence

    assert test_output.source_bbox_coordinates is None
    assert test_output.source_text_coordinates is None
    assert test_output.source_table_coordinates is None


def test_checkbox_without_coordinates(checkbox_value, confidence, fd_factory):
    test_output = fd_factory.create_checkbox(
        value=checkbox_value,
        confidence=confidence,
    )

    assert checkbox_value == test_output.value
    assert confidence == test_output.confidence
    assert test_output.source_bbox_coordinates is None
    assert test_output.source_text_coordinates is None
    assert test_output.source_table_coordinates is None
