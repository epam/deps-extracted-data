# type: ignore

from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck

from ...default_confidence import NULL_CONFIDENCE
from ..entity_id import EntityId
from ..source_coordinates import *
from .table_cell_coordinates import TableCellCoordinates

__all__ = ["TableCell"]


class TableCell:
    value = Guard[str](str, ImmutableCheck())
    confidence = Guard[float](float, ImmutableCheck())
    table_cell_coordinates = Guard[TableCellCoordinates](TableCellCoordinates, ImmutableCheck())
    source_bbox_coordinates = Guard[list[SourceBboxCoordinates]](list, ImmutableCheck())
    source_table_coordinates = Guard[list[SourceTableCoordinates]](list, ImmutableCheck())
    source_text_coordinates = Guard[list[SourceTextCoordinates]](list, ImmutableCheck())
    id = Guard[EntityId](EntityId, ImmutableCheck())

    def __init__(
        self,
        value: str,
        table_cell_coordinates: TableCellCoordinates,
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> None:
        self.value = value
        self.table_cell_coordinates = table_cell_coordinates
        self.confidence = confidence
        self.id = id_ or EntityId()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.value == other.value
            and self.confidence == other.confidence
            and self.table_cell_coordinates == other.table_cell_coordinates
            and self.source_bbox_coordinates == other.source_bbox_coordinates
            and self.source_table_coordinates == other.source_table_coordinates
            and self.source_text_coordinates == other.source_text_coordinates
            and self.id == other.id
        )

    @classmethod
    def with_bbox_coordinates(
        cls,
        value: str,
        table_cell_coordinates: TableCellCoordinates,
        coordinates: list[SourceBboxCoordinates],
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> "TableCell":
        fd = cls(value, table_cell_coordinates, confidence, id_)
        fd.source_bbox_coordinates = coordinates
        return fd

    @classmethod
    def with_table_coordinates(
        cls,
        value: str,
        table_cell_coordinates: TableCellCoordinates,
        coordinates: list[SourceTableCoordinates],
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> "TableCell":
        fd = cls(value, table_cell_coordinates, confidence, id_)
        fd.source_table_coordinates = coordinates
        return fd

    @classmethod
    def with_text_coordinates(
        cls,
        value: str,
        table_cell_coordinates: TableCellCoordinates,
        coordinates: list[SourceTextCoordinates],
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> "TableCell":
        fd = cls(value, table_cell_coordinates, confidence, id_)
        fd.source_text_coordinates = coordinates
        return fd
