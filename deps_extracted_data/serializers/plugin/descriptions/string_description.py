from typing import Optional

from pydantic import Field

from deps_extracted_data.constants import CharType
from deps_extracted_data.model.plugin.fields.descriptions import StringDescription

from ...base.configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedStringDescription"]


class SerializedStringDescription(ConfiguredBaseSerializer):
    char_type: Optional[CharType] = Field(None, alias="charType")
    char_whitelist: Optional[str] = Field(None, alias="charWhitelist")
    char_blacklist: Optional[str] = Field(None, alias="charBlacklist")
    display_char_limit: Optional[int] = Field(None, alias="displayCharLimit")

    def to_model(self) -> StringDescription:
        return StringDescription(
            char_type=self.char_type,
            char_whitelist=self.char_whitelist,
            char_blacklist=self.char_blacklist,
            display_char_limit=self.display_char_limit,
        )

    @classmethod
    def from_model(cls, string_description: StringDescription) -> "SerializedStringDescription":
        return cls(
            char_type=string_description.char_type,
            char_whitelist=string_description.char_whitelist,
            char_blacklist=string_description.char_blacklist,
            display_char_limit=string_description.display_char_limit,
        )
