from typing import Optional, Union

from pydantic import BaseModel, Field, field_validator

from deps_extracted_data.model.extracted_data import (
    ExtractedData,
    ExtractedField,
    Group,
)
from deps_extracted_data.model.extracted_data.data_types import (
    GenericData,
    GenericList,
    KeyValuePair,
    Table,
)

from ..base import SerializedExtractedData as BaseSerializedExtractedData
from ..base import SerializedExtractedField as BaseSerializedExtractedField
from ..base import SerializedGroup
from .field_data import SerializedDictFieldData, SerializedGenericData
from .table_data import SerializedTableFieldData

__all__ = [
    "SerializedExtractedField",
    "SerializedExtractedData",
    "FieldDataType",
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
    field_code: str = Field(..., alias="fieldPk")
    data: FieldDataType
    is_in_golden_data: bool = Field(default=False, alias="isInGoldenData")

    @field_validator("data", mode="before")
    def detect_data_type(cls, value):  # noqa: WPS212
        def parse_item(item):  # noqa: WPS430
            if isinstance(item, BaseModel):
                return item.model_dump()

            if "cells" in item:
                return SerializedTableFieldData.model_validate(item).model_dump()
            if "key" in item:
                return SerializedDictFieldData.model_validate(item).model_dump()

            return SerializedGenericData.model_validate(item).model_dump()

        if value is None:
            return None

        if isinstance(value, list):
            return [parse_item(v) for v in value]

        return parse_item(value)

    @classmethod
    def from_model(cls, efield: ExtractedField, groups: Optional[dict[str, int]] = None) -> "SerializedExtractedField":
        if isinstance(efield.data, GenericList):
            data = [cls.serialize_data(el, groups if groups else {}) for el in efield.data.elements]
            aliases = {id_(): value for id_, value in efield.data.aliases.items()}
            return cls(field_code=efield.field_code, data=data, aliases=aliases)

        return cls(
            field_code=efield.field_code,
            data=cls.serialize_data(efield.data, groups if groups else {}),
        )

    @classmethod
    def serialize_data(  # noqa: WPS320
        cls, efield: Union[GenericData, KeyValuePair, Table], groups: dict[str, int]
    ) -> Optional[Union[SerializedDictFieldData, SerializedGenericData, SerializedTableFieldData]]:
        if efield:
            if isinstance(efield, GenericData):
                data = SerializedGenericData.from_model(efield)
            elif isinstance(efield, KeyValuePair):
                data = SerializedDictFieldData.from_model(efield)
            else:
                data = SerializedTableFieldData.from_model(efield)
            cls._add_set_index(data, groups)
            return data
        return None

    @staticmethod
    def _add_set_index(
        data: Union[SerializedDictFieldData, SerializedGenericData, SerializedTableFieldData], groups: dict[str, int]
    ) -> None:
        if isinstance(data, SerializedDictFieldData):
            data.key.set_index = groups.get(data.id)
            data.value.set_index = groups.get(data.id)
            return
        data.set_index = groups.get(data.id)


class SerializedExtractedData(BaseSerializedExtractedData):
    fields: list[SerializedExtractedField]

    @classmethod
    def from_model(cls, extracted_data: ExtractedData) -> "SerializedExtractedData":
        groups = [SerializedGroup.model_validate(group, from_attributes=True) for group in extracted_data.groups]
        field_group_map = SerializedExtractedData._make_field_group_map(extracted_data.groups)
        return cls(
            document_id=extracted_data.document_id,
            fields=[SerializedExtractedField.from_model(field, field_group_map) for field in extracted_data.fields],
            groups=groups,
        )

    @staticmethod
    def _make_field_group_map(groups: list[Group]) -> dict[str, int]:
        return {el: group.order for group in groups for el in group.elements}
