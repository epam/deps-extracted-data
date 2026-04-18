from typing import Any

from deps_extracted_data import Bbox, SourceBboxCoordinates
from deps_extracted_data.serializers.v2 import SerializedTableFieldInfo


def test_serialized_table_data(extracted_table):
    info = SerializedTableFieldInfo.from_model(extracted_table.data)

    assert info.id == extracted_table.data.id()
    assert [row.y for row in info.rows] == [row.y for row in extracted_table.data.rows]
    assert [col.x for col in info.columns] == [col.x for col in extracted_table.data.columns]
    assert info.source_table_coordinates is None
    assert info.source_bbox_coordinates.dict() == _source_bbox_coordinates_dict(
        extracted_table.data.source_bbox_coordinates
    )


def _source_bbox_coordinates_dict(coordinates: SourceBboxCoordinates) -> dict[str, Any]:
    return {
        "source_id": coordinates.source_id.value,
        "bboxes": [_bbox_dict(bbox) for bbox in coordinates.bboxes],
    }


def _bbox_dict(bbox: Bbox) -> dict[str, Any]:
    return {
        "y": bbox.y,
        "x": bbox.x,
        "w": bbox.w,
        "h": bbox.h,
    }
