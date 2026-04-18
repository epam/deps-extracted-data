from typing import Any, Optional

from pydantic import Field

from ... import FieldType, Table
from .. import (
    ConfiguredBaseSerializer,
    SerializedSourceBboxCoordinates,
    SerializedSourceTableCoordinates,
    SerializedTableColumn,
    SerializedTableRow,
)

__all__ = ["SaveTableInfoRequest", "SerializedTableFieldInfo"]


class SerializedTableFieldInfo(ConfiguredBaseSerializer):
    id: str
    columns: list[SerializedTableColumn]
    rows: list[SerializedTableRow]
    source_bbox_coordinates: Optional[SerializedSourceBboxCoordinates] = Field(None, alias="sourceBboxCoordinates")
    source_table_coordinates: Optional[list[SerializedSourceTableCoordinates]] = Field(
        None,
        alias="sourceTableCoordinates",
    )
    alias: Optional[str] = None

    @classmethod
    def from_model(cls, table: Table) -> "SerializedTableFieldInfo":
        source_bbox_coordinates = (
            SerializedSourceBboxCoordinates.from_model(table.source_bbox_coordinates)
            if table.source_bbox_coordinates
            else None
        )
        source_table_coordinates = (
            None
            if table.source_table_coordinates is None
            else [SerializedSourceTableCoordinates.from_model(stc) for stc in table.source_table_coordinates]
        )
        return cls(
            id=table.id(),
            columns=[SerializedTableColumn.from_model(col) for col in table.columns],
            rows=[SerializedTableRow.from_model(row) for row in table.rows],
            source_bbox_coordinates=source_bbox_coordinates,
            source_table_coordinates=source_table_coordinates,
        )

    def to_dict(self) -> dict[str, Any]:
        source_bbox_coordinates = (
            None if self.source_bbox_coordinates is None else self.source_bbox_coordinates.to_dict()
        )
        source_table_coordinates = (
            None if self.source_table_coordinates is None else [stc.to_dict() for stc in self.source_table_coordinates]
        )
        result = {
            "id": self.id,
            "columns": [col.x for col in self.columns],
            "rows": [row.y for row in self.rows],
            "source_bbox_coordinates": source_bbox_coordinates,
            "source_table_coordinates": source_table_coordinates,
        }
        if self.alias:
            result["alias"] = self.alias

        return result


class SaveTableInfoRequest(ConfiguredBaseSerializer):
    info: SerializedTableFieldInfo
    list_index: Optional[int] = Field(default=None, alias="listIndex")

    def to_dict(self, document_id: int, field_code: str) -> dict[str, Any]:
        info_dict = self.info.to_dict()

        return {
            "id": info_dict["id"],
            "document_id": document_id,
            "field_code": field_code,
            "index": f"{self.list_index}.table" if self.list_index is not None else "table",
            "field_type": FieldType.TABLE_LIST if self.list_index is not None else FieldType.TABLE,
            "value": None,
            "confidence": None,
            "meta": dict(
                filter(
                    lambda item: item[1] is not None,
                    [
                        ("columns", info_dict["columns"]),
                        ("rows", info_dict["rows"]),
                        ("alias", info_dict.get("alias")),
                    ],  # noqa: WPS221
                )
            ),
            "source_bbox_coordinates": info_dict["source_bbox_coordinates"],
            "source_table_coordinates": info_dict["source_table_coordinates"],
            "source_text_coordinates": None,
        }
