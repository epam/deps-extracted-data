from deps_extracted_data.serializers import SerializedBbox


def test_serialized_bbox(test_bbox):
    serialized_bbox = SerializedBbox.from_model(test_bbox)
    deserialized_bbox = SerializedBbox.to_model(serialized_bbox)

    assert deserialized_bbox == test_bbox
