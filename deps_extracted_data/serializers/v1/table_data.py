from typing import Optional

from pydantic import Field

from deps_extracted_data.model.extracted_data import Table

from ..base import SerializedTableCell, SerializedTableColumn
from ..base import SerializedTableFieldData as BaseSerializedTableFieldData
from ..base import SerializedTableMeta, SerializedTableRow
from ..source_coordinates import (
    SerializedSourceBboxCoordinates,
    SerializedSourceTableCoordinates,
)
from .coordinates import SerializedCoordinates

__all__ = ["SerializedTableFieldData"]


class SerializedTableFieldData(BaseSerializedTableFieldData):
    source_id: Optional[str] = Field(
        None, alias="sourceId", description="Deprecated. Use sourceBboxCoordinates or sourceTableCoordinates."
    )
    coordinates: Optional[SerializedCoordinates] = Field(
        None, description="Deprecated. Use sourceBboxCoordinates or sourceTableCoordinates."
    )
    table_coordinates: Optional[list] = Field(
        default_factory=list,
        alias="tableCoordinates",
        description="Deprecated. Use sourceBboxCoordinates or sourceTableCoordinates.",
    )
    set_index: Optional[int] = Field(None, alias="setIndex")

    @classmethod
    def from_model(cls, table: Table) -> "SerializedTableFieldData":
        coordinates = {}
        if table.source_bbox_coordinates:
            coordinates["source_bbox_coordinates"] = SerializedSourceBboxCoordinates.from_model(
                table.source_bbox_coordinates,
            )
            if coordinates["source_bbox_coordinates"].bboxes:
                coordinates.update(
                    {"coordinates": SerializedCoordinates(**coordinates["source_bbox_coordinates"].bboxes[0].dict())}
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
