from typing import Optional

from pydantic import Field

from deps_extracted_data.model.plugin.fields.descriptions import DateDescription

from ...base.configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedDateDescription"]


class SerializedDateDescription(ConfiguredBaseSerializer):
    format: str
    display_char_limit: Optional[int] = Field(None, alias="displayCharLimit")

    def to_model(self) -> DateDescription:
        return DateDescription(format=self.format, display_char_limit=self.display_char_limit)

    @classmethod
    def from_model(cls, date_description: DateDescription) -> "SerializedDateDescription":
        return cls(format=date_description.format, display_char_limit=date_description.display_char_limit)
