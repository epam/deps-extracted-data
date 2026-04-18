# type: ignore

from typing import Optional

from deps_extracted_data.exceptions.base import IllegalArgument
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..entity_id import *
from ..source_coordinates import *
from .cell import *
from .column import *
from .meta import *
from .row import *

__all__ = ["Table"]


class Table:  # noqa: WPS338
    id = Guard[EntityId](EntityId, ImmutableCheck())
    columns = Guard[list[TableColumn]](list, ImmutableCheck())
    rows = Guard[list[TableRow]](list, ImmutableCheck())
    cells = Guard[list[TableCell]](list, ImmutableCheck())
    source_bbox_coordinates = Guard[SourceBboxCoordinates](SourceBboxCoordinates, ImmutableCheck())
    source_table_coordinates = Guard[list[SourceTableCoordinates]](list, ImmutableCheck())
    meta = Guard[TableMeta](TableMeta, ImmutableCheck())
    paginated_rows = Guard[list[list[TableRow]]](list, ImmutableCheck())

    def __init__(
        self,
        columns: list[TableColumn],
        rows: list[TableRow],
        cells: list[TableCell],
        meta: Optional[TableMeta] = None,
        paginated_rows: Optional[list[list[TableRow]]] = None,
        id_: Optional[EntityId] = None,
    ) -> None:
        self.id = id_ or EntityId()
        self.columns = columns
        self.rows = rows
        self.cells = cells

        if meta is not None:
            self.meta = meta
        if paginated_rows is not None:
            self.paginated_rows = paginated_rows

        self._validate_geometry()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.id == other.id
            and self.columns == other.columns
            and self.rows == other.rows
            and self.source_table_coordinates == other.source_table_coordinates
            and self._compare_cells(other)
        )

    def _validate_geometry(self) -> None:
        n_cols, n_rows = len(self.columns), len(self.rows)

        # 1. empty table
        if n_cols == 0 or n_rows == 0:
            raise IllegalArgument("Table must contain at least one column and one row")

        # 2. checking cell occurrence only once per coordinate
        seen_cells: set[tuple[int, int]] = set()
        for cell in self.cells:
            self._track_cell_grid(seen_cells, cell.table_cell_coordinates)

    @staticmethod
    def _track_cell_grid(seen: set[tuple[int, int]], coord: TableCoordinates) -> None:
        for row_idx in range(coord.row, coord.row + coord.row_span):
            for column_idx in range(coord.column, coord.column + coord.column_span):
                if (row_idx, column_idx) in seen:
                    raise IllegalArgument("Overlapping table cells detected")

                seen.add((row_idx, column_idx))

    @classmethod
    def with_bbox_coordinates(
        cls,
        columns: list[TableColumn],
        rows: list[TableRow],
        cells: list[TableCell],
        source_bbox_coordinates: SourceBboxCoordinates,
        meta: Optional[TableMeta] = None,
        paginated_rows: Optional[list[list[TableRow]]] = None,
        id_: Optional[EntityId] = None,
    ) -> "Table":
        td = cls(columns, rows, cells, meta, paginated_rows, id_)
        td.source_bbox_coordinates = source_bbox_coordinates

        return td

    @classmethod
    def with_table_coordinates(
        cls,
        columns: list[TableColumn],
        rows: list[TableRow],
        cells: list[TableCell],
        source_table_coordinates: list[SourceTableCoordinates],
        meta: Optional[TableMeta] = None,
        paginated_rows: Optional[list[list[TableRow]]] = None,
        id_: Optional[EntityId] = None,
    ) -> "Table":
        td = cls(columns, rows, cells, meta, paginated_rows, id_)
        td.source_table_coordinates = source_table_coordinates

        return td

    def has_same_type_with(self, other_data: "GenericData") -> bool:
        return isinstance(other_data, Table)

    def _compare_cells(self, other) -> bool:
        if not isinstance(other, Table):
            return False

        if len(self.cells) != len(other.cells):
            return False

        first_cells_list = sorted(
            self.cells,
            key=lambda cell: f"{cell.value}",
        )
        second_cells_list = sorted(
            other.cells,
            key=lambda cell: f"{cell.value}",
        )
        for first_cell, second_cell in zip(first_cells_list, second_cells_list):
            if first_cell != second_cell:
                return False
        return True
