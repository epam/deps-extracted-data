from typing import Any, Optional

from pydantic import Field

from deps_extracted_data.model import CellCoordinates, CellRange, SourceTableCoordinates

from ..base.configured_base_serializer import ConfiguredBaseSerializer
from .source_coordinates_model import SerializedSourceCoordinates

__all__ = [
    "SerializedCellCoordinates",
    "SerializedCellRange",
    "SerializedSourceTableCoordinates",
]


class SerializedCellCoordinates(ConfiguredBaseSerializer):
    column: int = Field(..., ge=0)
    row: int = Field(..., ge=0)

    def to_model(self) -> CellCoordinates:
        return CellCoordinates(column=self.column, row=self.row)

    @classmethod
    def from_model(cls, cell_coordinates: CellCoordinates) -> "SerializedCellCoordinates":
        return cls(column=cell_coordinates.column, row=cell_coordinates.row)

    def to_dict(self):
        return {"row": self.row, "column": self.column}


class SerializedCellRange(ConfiguredBaseSerializer):
    begin: SerializedCellCoordinates
    end: Optional[SerializedCellCoordinates] = Field(None)

    def to_model(self) -> CellRange:
        begin = self.begin.to_model()
        if self.end:
            return CellRange.with_end(begin=begin, end=self.end.to_model())
        return CellRange(begin=begin)

    @classmethod
    def from_model(cls, cell_range: CellRange) -> "SerializedCellRange":
        return SerializedCellRange(
            begin=SerializedCellCoordinates.from_model(cell_range.begin),
            end=SerializedCellCoordinates.from_model(cell_range.end) if cell_range.end else None,
        )

    def to_dict(self) -> dict[str, Any]:
        cell_range_dict = {"begin": self.begin.to_dict()}
        if self.end:
            cell_range_dict["end"] = self.end.to_dict()
        return cell_range_dict


class SerializedSourceTableCoordinates(SerializedSourceCoordinates):
    cell_ranges: list[SerializedCellRange] = Field(..., alias="cellRanges")

    def to_model(self) -> SourceTableCoordinates:
        return SourceTableCoordinates(value=self.source_id, cell_ranges=[cr.to_model() for cr in self.cell_ranges])

    @classmethod
    def from_model(cls, source_table_coordinates: SourceTableCoordinates) -> "SerializedSourceTableCoordinates":
        return SerializedSourceTableCoordinates(
            source_id=source_table_coordinates.source_id.value,
            cell_ranges=[SerializedCellRange.from_model(cell) for cell in source_table_coordinates.cell_ranges],
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_id": self.source_id,
            "cell_ranges": [cell_range.to_dict() for cell_range in self.cell_ranges],
        }
