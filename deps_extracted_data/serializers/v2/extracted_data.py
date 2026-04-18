from typing import Optional, Union

from deps_extracted_data.model.extracted_data import (
    ExtractedData,
    ExtractedField,
    GenericData,
    GenericList,
    KeyValuePair,
    Table,
)

from ..base import ConfiguredBaseSerializer, SerializedDictFieldData
from ..base import SerializedExtractedData as BaseSerializedExtractedData
from ..base import SerializedExtractedField as BaseSerializedExtractedField
from ..base import SerializedGenericData, SerializedGroup, SerializedTableFieldData

__all__ = [
    "SerializedExtractedField",
    "SerializedExtractedData",
    "SaveExtractedDataRequest",
]

FieldDataType = Union[
    SerializedGenericData,
    list[SerializedGenericData],
    SerializedDictFieldData,
    list[SerializedDictFieldData],
    SerializedTableFieldData,
    list[SerializedTableFieldData],
]


class SerializedExtractedField(BaseSerializedExtractedField):
    @classmethod
    def from_model(cls, efield: ExtractedField) -> "SerializedExtractedField":
        if isinstance(efield.data, GenericList):
            data = [cls.serialize_data(el) for el in efield.data.elements]
            aliases = {id_(): value for id_, value in efield.data.aliases.items()}
            return cls(field_code=efield.field_code, data=data, aliases=aliases)

        return cls(field_code=efield.field_code, data=cls.serialize_data(efield.data))

    @staticmethod
    def serialize_data(  # noqa: WPS320
        efield: Union[GenericData, KeyValuePair, Table],
    ) -> Optional[Union[SerializedDictFieldData, SerializedGenericData, SerializedTableFieldData]]:
        if efield:
            if isinstance(efield, GenericData):
                return SerializedGenericData.from_model(efield)
            elif isinstance(efield, KeyValuePair):
                return SerializedDictFieldData.from_model(efield)
            return SerializedTableFieldData.from_model(efield)
        return None


class SerializedExtractedData(BaseSerializedExtractedData):
    @classmethod
    def from_model(cls, extracted_data: ExtractedData) -> "SerializedExtractedData":
        return cls(
            document_id=extracted_data.document_id,
            fields=[SerializedExtractedField.from_model(field) for field in extracted_data.fields],
            groups=[SerializedGroup.model_validate(group, from_attributes=True) for group in extracted_data.groups],
        )


class SaveExtractedDataRequest(ConfiguredBaseSerializer):
    fields: list[SerializedExtractedField]
    groups: Optional[list[SerializedGroup]] = None

    @classmethod
    def from_model(cls, extracted_data: ExtractedData) -> "SaveExtractedDataRequest":
        return cls(
            fields=[SerializedExtractedField.from_model(field) for field in extracted_data.fields],
            groups=[SerializedGroup.model_validate(group, from_attributes=True) for group in extracted_data.groups],
        )
