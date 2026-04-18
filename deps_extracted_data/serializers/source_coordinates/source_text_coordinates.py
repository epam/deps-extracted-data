from typing import Any

from pydantic import Field, field_validator
from pydantic_core.core_schema import ValidationInfo

from deps_extracted_data.model import CharRange, SourceTextCoordinates

from ..base.configured_base_serializer import ConfiguredBaseSerializer
from .source_coordinates_model import SerializedSourceCoordinates

__all__ = ["SerializedCharRange", "SerializedSourceTextCoordinates"]


class SerializedCharRange(ConfiguredBaseSerializer):
    begin: int = Field(..., ge=0)
    end: int = Field(..., ge=0)

    @field_validator("end")
    def end_ge_than_begin(cls, value: int, schema: ValidationInfo):  # noqa: N805
        if value < schema.data["begin"]:
            raise ValueError("End value should be greater or equal than begin.")
        return value

    def to_model(self) -> CharRange:
        return CharRange(begin=self.begin, end=self.end)

    @classmethod
    def from_model(cls, char_range: CharRange) -> "SerializedCharRange":
        return SerializedCharRange(begin=char_range.begin, end=char_range.end)

    def to_dict(self) -> dict[str, Any]:
        return {"begin": self.begin, "end": self.end}


class SerializedSourceTextCoordinates(SerializedSourceCoordinates):
    char_ranges: list[SerializedCharRange] = Field(..., alias="charRanges")

    def to_model(self) -> SourceTextCoordinates:
        return SourceTextCoordinates(value=self.source_id, char_ranges=[cr.to_model() for cr in self.char_ranges])

    @classmethod
    def from_model(cls, source_text_coordinates: SourceTextCoordinates) -> "SerializedSourceTextCoordinates":
        return SerializedSourceTextCoordinates(
            source_id=source_text_coordinates.source_id.value,
            char_ranges=[SerializedCharRange.from_model(cr) for cr in source_text_coordinates.char_ranges],
        )

    def to_dicts(self) -> dict[str, Any]:
        return {
            "source_id": self.source_id,
            "char_ranges": [char_range.to_dict() for char_range in self.char_ranges],
        }
