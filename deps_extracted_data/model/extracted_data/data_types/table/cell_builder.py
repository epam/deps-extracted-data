# type: ignore

from typing import Optional

from ...default_confidence import NULL_CONFIDENCE
from ..entity_id import EntityId
from ..source_coordinates import *
from .cell import *
from .table_cell_coordinates import TableCellCoordinates

__all__ = ["TableCellBuilder"]


class TableCellBuilder:
    def __init__(self, value: str) -> None:
        self._value = value

        self._confidence: float = NULL_CONFIDENCE
        self._table_cell_coordinates: TableCellCoordinates = None
        self._coordinates: Coordinates = None
        self._id: Optional[EntityId] = None

    @classmethod
    def with_value(cls, value: str) -> "TableCellBuilder":
        return cls(value)

    def with_confidence(self, confidence: float) -> "TableCellBuilder":
        self._confidence = confidence
        return self

    def with_id(self, id_: Optional[EntityId] = None) -> "TableCellBuilder":
        self._id = id_ or EntityId()
        return self

    def with_table_cell_coordinates(self, coordinates: CellCoordinates) -> "TableCellBuilder":
        self._table_cell_coordinates = coordinates
        return self

    def with_coordinates(self, coordinates: Coordinates) -> "TableCellBuilder":
        self._coordinates = coordinates
        return self

    def build(self) -> TableCell:
        if self._is_bbox_coordinates():
            return TableCell.with_bbox_coordinates(
                self._value, self._table_cell_coordinates, self._coordinates, self._confidence, self._id
            )
        elif self._is_table_coordinates():
            return TableCell.with_table_coordinates(
                self._value, self._table_cell_coordinates, self._coordinates, self._confidence, self._id
            )
        elif self._is_text_coordinates():
            return TableCell.with_text_coordinates(
                self._value, self._table_cell_coordinates, self._coordinates, self._confidence, self._id
            )
        else:
            raise RuntimeError("Wrong coordinates type.")  # noqa: WPS503

    def _is_bbox_coordinates(self) -> bool:
        return isinstance(self._coordinates, list) and isinstance(self._coordinates[0], SourceBboxCoordinates)

    def _is_table_coordinates(self) -> bool:
        return isinstance(self._coordinates, list) and isinstance(self._coordinates[0], SourceTableCoordinates)

    def _is_text_coordinates(self) -> bool:
        return isinstance(self._coordinates, list) and isinstance(self._coordinates[0], SourceTextCoordinates)
