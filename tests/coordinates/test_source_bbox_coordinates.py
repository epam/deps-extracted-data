def test_source_bbox_coordinates(test_source_id, test_bbox, source_bbox_coordinates):
    assert test_source_id == source_bbox_coordinates.source_id.value
    assert [test_bbox] == source_bbox_coordinates.bboxes
