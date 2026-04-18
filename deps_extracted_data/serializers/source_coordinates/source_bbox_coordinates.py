from typing import Any

from deps_extracted_data.model import SourceBboxCoordinates

from ..base.bbox import SerializedBbox
from .source_coordinates_model import SerializedSourceCoordinates

__all__ = ["SerializedSourceBboxCoordinates"]


class SerializedSourceBboxCoordinates(SerializedSourceCoordinates):
    bboxes: list[SerializedBbox]

    def to_model(self) -> SourceBboxCoordinates:
        return SourceBboxCoordinates(value=self.source_id, bboxes=[bbox.to_model() for bbox in self.bboxes])

    @classmethod
    def from_model(cls, bbox_coordinates: SourceBboxCoordinates) -> "SerializedSourceBboxCoordinates":
        return cls(
            source_id=bbox_coordinates.source_id.value,
            bboxes=[SerializedBbox.from_model(bbox) for bbox in bbox_coordinates.bboxes],
        )

    def to_dict(self) -> dict[str, Any]:
        return {"source_id": self.source_id, "bboxes": [bbox.to_dict() for bbox in self.bboxes]}
