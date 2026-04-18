from deps_extracted_data.model.plugin.fields.descriptions import EnumDescription

from ...base.configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedEnumDescription"]


class SerializedEnumDescription(ConfiguredBaseSerializer):
    options: list[str]

    def to_model(self) -> EnumDescription:
        return EnumDescription(options=self.options)

    @classmethod
    def from_model(cls, enum_description: EnumDescription) -> "SerializedEnumDescription":
        return cls(options=enum_description.options)
