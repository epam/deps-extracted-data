from typing import Any, Optional

from pydantic import Field, field_validator, model_validator

from deps_extracted_data.model import (
    Table,
    TableCell,
    TableCellCoordinates,
    TableColumn,
    TableMeta,
    TableRow,
)
from deps_extracted_data.model.extracted_data.data_types.entity_id import EntityId

from ... import FieldType
from ..source_coordinates import (
    SerializedSourceBboxCoordinates,
    SerializedSourceTableCoordinates,
    SerializedSourceTextCoordinates,
)
from ..validators import check_unique_cell_table_coordinates
from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = [
    "SerializedTableRow",
    "SerializedTableColumn",
    "SerializedTableMeta",
    "SerializedTableMeta",
    "SerializedTableCell",
    "SerializedTableFieldData",
    "SerializedTableCellCoordinates",
]

NULL_CONFIDENCE: float = -1.0


class SerializedTableRow(ConfiguredBaseSerializer):
    y: float

    def to_model(self) -> TableRow:
        return TableRow(y=self.y)

    @classmethod
    def from_model(cls, row: TableRow) -> "SerializedTableRow":
        return cls(y=row.y)


class SerializedTableColumn(ConfiguredBaseSerializer):
    x: float

    def to_model(self) -> TableColumn:
        return TableColumn(x=self.x)

    @classmethod
    def from_model(cls, column: TableColumn) -> "SerializedTableColumn":
        return cls(x=column.x)


class SerializedTableMeta(ConfiguredBaseSerializer):
    chunks_total: int = Field(alias="chunksTotal")
    rows_total: int = Field(alias="rowsTotal")
    list_index: Optional[int] = Field(None, alias="listIndex")

    def to_model(self) -> TableMeta:
        return TableMeta(
            chunks_total=self.chunks_total,
            rows_total=self.rows_total,
            list_index=self.list_index,
        )

    @classmethod
    def from_model(cls, table_meta: TableMeta) -> "SerializedTableMeta":
        return cls(
            chunks_total=table_meta.chunks_total,
            rows_total=table_meta.rows_total,
            list_index=table_meta.list_index,
        )

    def to_dict(self) -> dict[str, Any]:
        meta_dict = {
            "chunks_total": self.chunks_total,
            "rows_total": self.rows_total,
        }
        if self.list_index is not None:
            meta_dict["list_index"] = self.list_index
        return meta_dict


class SerializedTableCellCoordinates(ConfiguredBaseSerializer):
    column: int
    row: int
    column_span: int = Field(1, alias="colspan")
    row_span: int = Field(1, alias="rowspan")

    def to_model(self) -> TableCellCoordinates:
        return TableCellCoordinates(
            column=self.column, row=self.row, column_span=self.column_span, row_span=self.row_span
        )

    @classmethod
    def from_model(cls, coordinates: TableCellCoordinates) -> "SerializedTableCellCoordinates":
        return SerializedTableCellCoordinates(
            column=coordinates.column,
            row=coordinates.row,
            column_span=coordinates.column_span,
            row_span=coordinates.row_span,
        )

    def to_dict(self) -> dict[str, Any]:
        return {"column": self.column, "row": self.row, "column_span": self.column_span, "row_span": self.row_span}


class SerializedTableCell(ConfiguredBaseSerializer):
    value: str
    confidence: Optional[float] = Field(NULL_CONFIDENCE, le=1.0)
    table_cell_coordinates: SerializedTableCellCoordinates = Field(..., alias="coordinates")
    source_bbox_coordinates: Optional[list[SerializedSourceBboxCoordinates]] = Field(
        None,
        alias="sourceBboxCoordinates",
    )
    source_table_coordinates: Optional[list[SerializedSourceTableCoordinates]] = Field(
        None,
        alias="sourceTableCoordinates",
    )
    source_text_coordinates: Optional[list[SerializedSourceTextCoordinates]] = Field(
        None,
        alias="sourceTextCoordinates",
    )
    id: Optional[str] = Field(None, alias="pk")

    @model_validator(mode="after")
    def check_coordinates(cls, model: "SerializedTableCell") -> "SerializedTableCell":  # noqa: N805
        if (  # noqa: WPS337
            len(
                [
                    val
                    for val in (  # noqa: WPS361
                        model.source_bbox_coordinates,
                        model.source_table_coordinates,
                        model.source_text_coordinates,
                    )
                    if val is not None
                ],
            )
            != 1
        ):
            raise ValueError("SourceCoordinates are missing or contain more than 1 type.")
        return model

    def to_model(self) -> TableCell:
        if self.source_bbox_coordinates:
            source_coordinates = [i.to_model() for i in self.source_bbox_coordinates]
            klass = TableCell.with_bbox_coordinates
        elif self.source_text_coordinates:
            source_coordinates = [i.to_model() for i in self.source_text_coordinates]
            klass = TableCell.with_text_coordinates
        else:
            source_coordinates = [i.to_model() for i in self.source_table_coordinates]
            klass = TableCell.with_table_coordinates

        return klass(
            value=self.value,
            table_cell_coordinates=self.table_cell_coordinates.to_model(),
            confidence=self.confidence if self.confidence else NULL_CONFIDENCE,
            coordinates=source_coordinates,
            id_=EntityId(self.id),
        )

    @classmethod
    def from_model(cls, table_cell: TableCell) -> "SerializedTableCell":
        source_coordinates = {}
        if table_cell.source_bbox_coordinates:
            source_coordinates["source_bbox_coordinates"] = [
                SerializedSourceBboxCoordinates.from_model(bbox_coord)
                for bbox_coord in table_cell.source_bbox_coordinates
            ]
        elif table_cell.source_table_coordinates:
            source_coordinates["source_table_coordinates"] = [
                SerializedSourceTableCoordinates.from_model(table_coord)
                for table_coord in table_cell.source_table_coordinates
            ]
        else:
            source_coordinates["source_text_coordinates"] = [
                SerializedSourceTextCoordinates.from_model(text_coord)
                for text_coord in table_cell.source_text_coordinates
            ]

        return SerializedTableCell(
            value=table_cell.value,
            confidence=table_cell.confidence,
            pk=table_cell.id(),
            table_cell_coordinates=SerializedTableCellCoordinates.from_model(table_cell.table_cell_coordinates),
            **source_coordinates,
        )

    def to_dict(self, document_id: int, field_code: str, index: str, field_type: FieldType) -> dict[str, Any]:
        source_bbox_coordinates = (
            [coordinate.to_dict() for coordinate in self.source_bbox_coordinates]
            if self.source_bbox_coordinates is not None
            else None
        )
        source_table_coordinates = (
            [coordinate.to_dict() for coordinate in self.source_table_coordinates]
            if self.source_table_coordinates is not None
            else None
        )
        source_text_coordinates = (
            [coordinate.to_dicts() for coordinate in self.source_text_coordinates]
            if self.source_text_coordinates is not None
            else None
        )
        return {
            "document_id": document_id,
            "field_code": field_code,
            "index": index,
            "value": self.value,
            "confidence": self.confidence,
            "meta": None,
            "field_type": field_type,
            "table_cell_coordinates": self.table_cell_coordinates.to_dict(),
            "source_bbox_coordinates": source_bbox_coordinates,
            "source_table_coordinates": source_table_coordinates,
            "source_text_coordinates": source_text_coordinates,
            "id": self.id,
        }

    def to_partial_update_dict(self) -> dict[str, Any]:
        return {
            "value": self.value,
            "confidence": self.confidence,
            "_id": self.id,
            "source_bbox_coordinates": (
                [coordinate.to_dict() for coordinate in self.source_bbox_coordinates]
                if self.source_bbox_coordinates is not None
                else None
            ),
        }


class SerializedTableFieldData(ConfiguredBaseSerializer):
    id: Optional[str] = Field(None)
    columns: list[SerializedTableColumn]
    rows: list[SerializedTableRow]
    cells: list[SerializedTableCell]
    source_bbox_coordinates: Optional[SerializedSourceBboxCoordinates] = Field(None, alias="sourceBboxCoordinates")
    source_table_coordinates: Optional[list[SerializedSourceTableCoordinates]] = Field(
        None,
        alias="sourceTableCoordinates",
    )
    meta: Optional[SerializedTableMeta] = None
    paginated_rows: Optional[list[list[SerializedTableRow]]] = Field(None, alias="paginatedRows")  # noqa: WPS234

    @field_validator("cells")
    def validate_unique_cell_table_coordinates(cls, cells):
        return check_unique_cell_table_coordinates(cells)

    @model_validator(mode="after")
    def check_coordinates(cls, model: "SerializedTableFieldData") -> "SerializedTableFieldData":  # noqa: N805
        if (  # noqa: WPS337
            len(
                [
                    val
                    for val in (  # noqa: WPS361
                        model.source_bbox_coordinates,
                        model.source_table_coordinates,
                    )
                    if val is not None
                ],
            )
            != 1
        ):
            raise ValueError("Coordinates are missing or contain more than 1 type.")
        return model

    def to_model(self) -> Table:
        paginated_rows = (
            [[row.to_model() for row in chunk_rows] for chunk_rows in self.paginated_rows]
            if self.paginated_rows is not None
            else None
        )
        if self.source_bbox_coordinates:
            coordinates = self.source_bbox_coordinates.to_model()
            return Table.with_bbox_coordinates(
                id_=EntityId(self.id),
                columns=[col.to_model() for col in self.columns],
                rows=[row.to_model() for row in self.rows],
                cells=[cell.to_model() for cell in self.cells],
                meta=self.meta.to_model() if self.meta else None,
                source_bbox_coordinates=coordinates,
                paginated_rows=paginated_rows,
            )

        coordinates = [i.to_model() for i in self.source_table_coordinates]
        return Table.with_table_coordinates(
            id_=EntityId(self.id),
            columns=[col.to_model() for col in self.columns],
            rows=[row.to_model() for row in self.rows],
            cells=[cell.to_model() for cell in self.cells],
            meta=self.meta.to_model() if self.meta else None,
            source_table_coordinates=coordinates,
            paginated_rows=paginated_rows,
        )

    @classmethod
    def from_model(cls, table: Table) -> "SerializedTableFieldData":
        coordinates = {}
        if table.source_bbox_coordinates:
            coordinates["source_bbox_coordinates"] = SerializedSourceBboxCoordinates.from_model(
                table.source_bbox_coordinates,
            )
        else:
            coordinates["source_table_coordinates"] = [
                SerializedSourceTableCoordinates.from_model(table_coord)
                for table_coord in table.source_table_coordinates
            ]
        return SerializedTableFieldData(
            id=table.id(),
            columns=[SerializedTableColumn.from_model(col) for col in table.columns],
            rows=[SerializedTableRow.from_model(row) for row in table.rows],
            cells=[SerializedTableCell.from_model(cell) for cell in table.cells],
            meta=SerializedTableMeta.from_model(table.meta) if table.meta else None,
            paginated_rows=[
                [SerializedTableRow.from_model(row) for row in chunk_rows] for chunk_rows in table.paginated_rows
            ]
            if table.paginated_rows
            else None,
            **coordinates,
        )
