from deps_extracted_data.serializers import (
    SerializedSourceBboxCoordinates,
    SerializedSourceTableCoordinates,
    SerializedSourceTextCoordinates,
)


def test_source_table_coordinates(source_table_coordinates):
    serialized_source_table_coordinates = SerializedSourceTableCoordinates.from_model(source_table_coordinates)
    deserialized_source_table_coordinates = serialized_source_table_coordinates.to_model()

    assert deserialized_source_table_coordinates == source_table_coordinates


def test_source_bbox_coordintes(source_bbox_coordinates):
    serialized_source_bbox_coordinates = SerializedSourceBboxCoordinates.from_model(source_bbox_coordinates)
    deserialized_source_bbox_coordinates = serialized_source_bbox_coordinates.to_model()

    assert deserialized_source_bbox_coordinates == source_bbox_coordinates


def test_source_text_coordinates(source_text_coordinates):
    serialized_source_text_coordinates = SerializedSourceTextCoordinates.from_model(source_text_coordinates)
    deserialized_source_text_coordintes = serialized_source_text_coordinates.to_model()

    assert source_text_coordinates == deserialized_source_text_coordintes
