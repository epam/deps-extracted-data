from typing import Optional, Union

from pydantic import Field, field_validator
from pydantic_core.core_schema import ValidationInfo

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.model.plugin.fields.descriptions import (
    AbstractDescription,
    CheckboxDescription,
    EnumDescription,
    KeyValuePairDescription,
    StringDescription,
    TableDescription,
)

from ...base.configured_base_serializer import ConfiguredBaseSerializer
from .checkbox_description import SerializedCheckboxDescription
from .enum_description import SerializedEnumDescription
from .key_value_pair_description import SerializedKeyValuePairDescription
from .string_description import SerializedStringDescription
from .table_description import SerializedTableDescription

SerializedListBaseTypeDescription = Union[
    SerializedStringDescription,
    SerializedTableDescription,
    SerializedEnumDescription,
    SerializedKeyValuePairDescription,
    SerializedCheckboxDescription,
]


__all__ = ["SerializedListDescription"]


class SerializedListDescription(ConfiguredBaseSerializer):
    base_type: PluginFieldType = Field(alias="baseType")
    base_type_description: Optional[SerializedListBaseTypeDescription] = Field(None, alias="baseTypeMeta")

    @field_validator("base_type")
    def validate_base_type(cls, base_type: PluginFieldType) -> PluginFieldType:
        expected_serialized_description_class = cls._get_serialized_description_class_by_base_field_type(base_type)

        if not expected_serialized_description_class:
            raise ValueError(f"Wrong base type - {base_type.value}")

        return base_type

    @field_validator("base_type_description")
    def validate_base_type_description(
        cls,
        base_type_description: Optional[SerializedListBaseTypeDescription],
        schema: ValidationInfo,
    ) -> Optional[SerializedListBaseTypeDescription]:
        base_type = schema.data.get("base_type")

        if base_type and base_type_description:
            expected_serialized_description_class = cls._get_serialized_description_class_by_base_field_type(base_type)

            if not isinstance(base_type_description, expected_serialized_description_class):
                raise ValueError(
                    f"Incorrect base type description format. Base type is '{base_type.value}' "
                    + f"while base type description is of type: {base_type_description.__class__.__name__}"
                )

        return base_type_description

    def to_model(self) -> AbstractDescription:
        return self._base_type_description_to_model()

    @classmethod
    def from_model(cls, base_type_description: AbstractDescription) -> "SerializedListDescription":
        base_type = cls._get_base_type_by_description(base_type_description)
        serialized_base_type_description_class = cls._get_serialized_description_class_by_base_field_type(base_type)

        if not serialized_base_type_description_class:
            raise NotImplementedError(
                f"List description serializer for base type {base_type.value} is not implemented."
            )

        serialized_base_type_description = serialized_base_type_description_class.from_model(base_type_description)

        return cls(base_type=base_type, base_type_description=serialized_base_type_description)

    @staticmethod
    def _get_base_type_by_description(
        base_type_description: AbstractDescription,
    ) -> PluginFieldType:
        description_class_to_base_type_mapper = {
            "StringDescription": PluginFieldType.STRING,
            "EnumDescription": PluginFieldType.ENUM,
            "TableDescription": PluginFieldType.TABLE,
            "KeyValuePairDescription": PluginFieldType.DICT,
            "CheckboxDescription": PluginFieldType.CHECKMARK,
        }

        base_type = description_class_to_base_type_mapper.get(base_type_description.__class__.__name__)

        if not base_type:
            raise NotImplementedError(
                "List description serializer for base type description "
                + f"of type {base_type_description.__class__.__name__} is not implemented."
            )

        return base_type

    def _base_type_description_to_model(self) -> AbstractDescription:
        expected_description_class = self._get_description_class_by_base_field_type(self.base_type)

        return self.base_type_description.to_model() if self.base_type_description else expected_description_class()

    @staticmethod
    def _get_serialized_description_class_by_base_field_type(
        field_type: PluginFieldType,
    ) -> Optional[type]:
        field_type_to_serialized_description_class_mapper = {
            PluginFieldType.STRING: SerializedStringDescription,
            PluginFieldType.ENUM: SerializedEnumDescription,
            PluginFieldType.TABLE: SerializedTableDescription,
            PluginFieldType.DICT: SerializedKeyValuePairDescription,
            PluginFieldType.CHECKMARK: SerializedCheckboxDescription,
        }

        return field_type_to_serialized_description_class_mapper.get(field_type)

    @staticmethod
    def _get_description_class_by_base_field_type(
        field_type: PluginFieldType,
    ) -> Optional[type]:
        field_type_to_description_class_mapper = {
            PluginFieldType.STRING: StringDescription,
            PluginFieldType.ENUM: EnumDescription,
            PluginFieldType.TABLE: TableDescription,
            PluginFieldType.DICT: KeyValuePairDescription,
            PluginFieldType.CHECKMARK: CheckboxDescription,
        }

        return field_type_to_description_class_mapper.get(field_type)
