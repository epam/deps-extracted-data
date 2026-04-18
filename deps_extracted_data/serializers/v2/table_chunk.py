from typing import Any, Optional

from pydantic import Field, field_validator

from ... import FieldType
from ..base import ConfiguredBaseSerializer, SerializedTableCell
from ..validators import check_unique_cell_table_coordinates

__all__ = ["SaveTableChunkRequest", "TableChunkResponse", "TableFieldChunkMeta", "TableFieldChunk"]


class SaveTableChunkRequest(ConfiguredBaseSerializer):
    cells: list[SerializedTableCell]
    start_position: int = Field(default=..., alias="startPosition")
    list_index: Optional[int] = Field(default=None, alias="listIndex")

    def to_dicts(self, document_id: int, field_code: str) -> list[dict[str, Any]]:
        field_type = FieldType.TABLE if self.list_index is None else FieldType.TABLE_LIST
        cell_dicts = []
        for order_number, cell in enumerate(self.cells):
            index = (
                f"{self.list_index}.cell.{self.start_position + order_number}"
                if self.list_index is not None
                else f"cell.{self.start_position + order_number}"
            )
            cell_dicts.append(cell.to_dict(document_id, field_code, index, field_type))
        return cell_dicts

    @field_validator("cells")
    def _check_unique_cell_table_coordinates(cls, cells):
        return check_unique_cell_table_coordinates(cells)


class TableFieldChunkMeta(ConfiguredBaseSerializer):
    rows_chunk: int = Field(..., alias="rowsChunk")
    chunks_total: int = Field(..., alias="chunksTotal")
    rows_total: int = Field(..., alias="rowsTotal")
    list_index: Optional[int] = Field(None, alias="listIndex")


class TableFieldChunk(ConfiguredBaseSerializer):
    cells: list[SerializedTableCell]


class TableChunkResponse(ConfiguredBaseSerializer):
    meta: TableFieldChunkMeta
    data: TableFieldChunk
