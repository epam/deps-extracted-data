# type: ignore

from typing import Any, Iterable, Optional, Union

from ...group import GroupMixin
from ..entity_id import *
from ..source_coordinates import *
from .cell import *
from .cell_builder import *
from .column import *
from .meta import *
from .row import *
from .table import *
from .table_cell_coordinates import *

__all__ = ["TableBuilder", "Content", "Confidence", "RawCell"]

Content = str
Confidence = float
RawCell = tuple[Content, Confidence, TableCellCoordinates, Coordinates, Union[EntityId, None]]


class TableBuilder(GroupMixin):
    def __init__(self, *, parent: Optional[Any] = None) -> None:
        self._parent = parent

        self._id = None
        self._columns: list[TableColumn] = None
        self._rows: list[TableRow] = None
        self._cells: list[TableCell] = None

        self._coordinates: TableCoordinates = None

        self._table_meta: TableMeta = None
        self._paginated_rows: list[list[TableRow]] = None

    def with_columns(self, raw_columns: Iterable[float]) -> "TableBuilder":
        self._columns = [TableColumn(x) for x in raw_columns]
        return self

    def with_rows(self, raw_rows: Iterable[float]) -> "TableBuilder":
        self._rows = [TableRow(y) for y in raw_rows]
        return self

    def with_cells(self, cells: Iterable[RawCell]) -> "TableBuilder":
        self._cells = [
            (
                TableCellBuilder.with_value(content)
                .with_confidence(confidence)
                .with_table_cell_coordinates(table_cell_coordinates)
                .with_coordinates(coordinates)
                .with_id(id_)
                .build()
            )
            for content, confidence, table_cell_coordinates, coordinates, id_ in cells
        ]
        return self

    def with_coordinates(self, coordinates: TableCoordinates) -> "TableBuilder":
        self._coordinates = coordinates
        return self

    def with_meta(self, meta: TableMeta) -> "TableBuilder":
        self._table_meta = meta
        return self

    def with_paginated_rows(self, paginated_rows: Optional[list[list[float]]]) -> "TableBuilder":
        if paginated_rows is not None:
            self._paginated_rows = [[TableRow(y) for y in raw_rows] for raw_rows in paginated_rows]
        return self

    def build(self) -> Table:
        if self._parent:
            self._add_table()
            self._add_group(self._id(), parent=self._parent)
            return self._parent.build()

        return self._build_table()

    def _with_id(self, id_: Optional[EntityId] = None) -> "TableBuilder":
        self._id = id_ or EntityId()
        return self

    def _add_table(self):
        pass

    def _build_table(self) -> Table:
        if self._id is None:
            self._id = EntityId()
        if isinstance(self._coordinates, SourceBboxCoordinates):
            return Table.with_bbox_coordinates(
                self._columns,
                self._rows,
                self._cells,
                self._coordinates,
                self._table_meta,
                self._paginated_rows,
                self._id,
            )
        elif isinstance(self._coordinates, list) and isinstance(self._coordinates[0], SourceTableCoordinates):
            return Table.with_table_coordinates(
                self._columns,
                self._rows,
                self._cells,
                self._coordinates,
                self._table_meta,
                self._paginated_rows,
                self._id,
            )
        else:
            raise RuntimeError("Wrong coordinates type.")  # noqa: WPS503
