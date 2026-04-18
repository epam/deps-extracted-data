from deps_extracted_data.guards import Guard, ImmutableCheck

from .generic_bbox import Bbox
from .source_id import SourceId

__all__ = ["SourceBboxCoordinates"]


class SourceBboxCoordinates:
    source_id = Guard[SourceId](SourceId, ImmutableCheck())
    bboxes = Guard[list[Bbox]](list, ImmutableCheck())

    def __init__(self, value: str, bboxes: list[Bbox]) -> None:
        self.source_id = SourceId(value)
        self.bboxes = bboxes

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, SourceBboxCoordinates)
            and self.source_id == other.source_id
            and self.bboxes == other.bboxes
        )
