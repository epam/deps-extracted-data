from typing import Optional, Type, Union

from pydantic import Field, field_validator
from pydantic_core.core_schema import ValidationInfo

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.model.plugin.fields.descriptions import (
    AbstractDescription,
    CheckboxDescription,
    EnumDescription,
    KeyValuePairDescription,
    StringDescription,
)

from ...base.configured_base_serializer import ConfiguredBaseSerializer
from .checkbox_description import SerializedCheckboxDescription
from .enum_description import SerializedEnumDescription
from .string_description import SerializedStringDescription

SerializedKeyDescription = Union[SerializedStringDescription, SerializedEnumDescription]
SerializedValueDescription = Union[
    SerializedStringDescription,
    SerializedEnumDescription,
    SerializedCheckboxDescription,
]


__all__ = ["SerializedKeyValuePairDescription"]


class SerializedKeyValuePairDescription(ConfiguredBaseSerializer):
    key_type: PluginFieldType = Field(alias="keyType")
    value_type: PluginFieldType = Field(alias="valueType")
    key_description: Optional[SerializedKeyDescription] = Field(None, alias="keyMeta")
    value_description: Optional[SerializedValueDescription] = Field(None, alias="valueMeta")

    @field_validator("key_type")
    def validate_key_type(cls, key_type: PluginFieldType, schema: ValidationInfo) -> PluginFieldType:
        expected_serialized_description_class = cls._get_serialized_key_description_class_by_key_type(key_type)

        if not expected_serialized_description_class:
            raise ValueError(f"Wrong key type - {key_type.value}.")

        return key_type

    @field_validator("value_type")
    def validate_value_type(cls, value_type: PluginFieldType, schema: ValidationInfo) -> PluginFieldType:
        expected_serialized_description_class = cls._get_serialized_value_description_class_by_value_type(value_type)

        if not expected_serialized_description_class:
            raise ValueError(f"Wrong value type - {value_type.value}.")

        return value_type

    @field_validator("key_description")
    def validate_key_description(
        cls,
        key_description: Optional[SerializedKeyDescription],
        schema: ValidationInfo,
    ) -> Optional[SerializedKeyDescription]:
        key_type = schema.data.get("key_type")

        if key_type:
            expected_serialized_description_class = cls._get_serialized_key_description_class_by_key_type(key_type)

            if key_description and not isinstance(key_description, expected_serialized_description_class):
                raise ValueError(
                    f"Incorrect key description format. Key type is {key_type.value} "
                    + f"while key description is of type {type(key_description).__name__}"
                )

        return key_description

    @field_validator("value_description")
    def validate_value_description(
        cls,
        value_description: Optional[SerializedValueDescription],
        schema: ValidationInfo,
    ) -> Optional[SerializedValueDescription]:
        value_type = schema.data.get("value_type")

        if value_type:
            expected_serialized_description_class = cls._get_serialized_value_description_class_by_value_type(
                value_type
            )

            if value_description and not isinstance(value_description, expected_serialized_description_class):
                raise ValueError(
                    f"Incorrect value description format. Value type is {value_type.value} "
                    + f"while value description is of type {type(value_description).__name__}"
                )

        return value_description

    def to_model(self) -> KeyValuePairDescription:
        return KeyValuePairDescription(
            key_description=self._key_description_to_model(),
            value_description=self._value_description_to_model(),
        )

    @classmethod
    def from_model(cls, key_value_pair_description: KeyValuePairDescription) -> "SerializedKeyValuePairDescription":
        key_type, key_description = cls._key_description_from_model(key_value_pair_description.key_description)
        value_type, value_description = cls._value_description_from_model(key_value_pair_description.value_description)

        return cls(
            key_type=key_type,
            value_type=value_type,
            key_description=key_description,
            value_description=value_description,
        )

    def _key_description_to_model(self) -> AbstractDescription:
        expected_description_class = self._get_expected_key_description_class()

        return self.key_description.to_model() if self.key_description else expected_description_class()

    def _value_description_to_model(self) -> AbstractDescription:
        expected_description_class = self._get_expected_value_description_class()

        return self.value_description.to_model() if self.value_description else expected_description_class()

    @classmethod
    def _key_description_from_model(
        cls, key_description: AbstractDescription
    ) -> tuple[PluginFieldType, SerializedKeyDescription]:
        key_type = cls._get_key_type_by_description(key_description)
        key_serialized_description_class = cls._get_serialized_key_description_class_by_key_type(key_type)

        if not key_serialized_description_class:
            raise NotImplementedError(
                f"Key-value pair description serializer for key type {key_type.value} is not implemented."
            )

        serialized_key_description = key_serialized_description_class.from_model(key_description)

        return key_type, serialized_key_description

    @classmethod
    def _value_description_from_model(
        cls, value_description: AbstractDescription
    ) -> tuple[PluginFieldType, SerializedValueDescription]:
        value_type = cls._get_value_type_by_description(value_description)
        value_serialized_description_class = cls._get_serialized_value_description_class_by_value_type(value_type)

        if not value_serialized_description_class:
            raise NotImplementedError(
                f"Key-value pair description serializer for value type {value_type.value} is not implemented."
            )

        serialized_value_description = value_serialized_description_class.from_model(value_description)

        return value_type, serialized_value_description

    def _get_expected_key_description_class(self) -> Type:
        key_type_to_description_class_mapper = {
            PluginFieldType.STRING: StringDescription,
            PluginFieldType.ENUM: EnumDescription,
        }

        description_class = key_type_to_description_class_mapper.get(self.key_type)

        if not description_class:
            raise NotImplementedError(
                f"Key-value pair description serializer for key type {self.key_type.value} is not implemented."
            )

        return description_class

    def _get_expected_value_description_class(self) -> Type:
        value_type_to_description_class_mapper = {
            PluginFieldType.STRING: StringDescription,
            PluginFieldType.ENUM: EnumDescription,
            PluginFieldType.CHECKMARK: CheckboxDescription,
        }

        description_class = value_type_to_description_class_mapper.get(self.value_type)

        if not description_class:
            raise NotImplementedError(
                f"Key-value pair description serializer for value type {self.value_type.value} is not implemented."
            )

        return description_class

    @staticmethod
    def _get_key_type_by_description(
        key_description: AbstractDescription,
    ) -> PluginFieldType:
        key_description_to_key_type_mapper = {
            "StringDescription": PluginFieldType.STRING,
            "EnumDescription": PluginFieldType.ENUM,
        }

        key_type = key_description_to_key_type_mapper.get(key_description.__class__.__name__)

        if not key_type:
            raise NotImplementedError(
                "Key-value pair description serializer for key description "
                + f"of type {key_description.__class__.__name__} is not implemented."
            )

        return key_type

    @staticmethod
    def _get_value_type_by_description(
        value_description: AbstractDescription,
    ) -> PluginFieldType:
        value_description_to_value_type_mapper = {
            "StringDescription": PluginFieldType.STRING,
            "EnumDescription": PluginFieldType.ENUM,
            "CheckboxDescription": PluginFieldType.CHECKMARK,
        }

        value_type = value_description_to_value_type_mapper.get(value_description.__class__.__name__)

        if not value_type:
            raise NotImplementedError(
                "Key-value pair description serializer for value description "
                + f"of type {value_description.__class__.__name__} is not implemented."
            )

        return value_type

    @staticmethod
    def _get_serialized_key_description_class_by_key_type(
        key_type: PluginFieldType,
    ) -> Optional[Type]:
        field_type_to_serialized_description_class_mapper = {
            PluginFieldType.STRING: SerializedStringDescription,
            PluginFieldType.ENUM: SerializedEnumDescription,
        }

        return field_type_to_serialized_description_class_mapper.get(key_type)

    @staticmethod
    def _get_serialized_value_description_class_by_value_type(
        value_type: PluginFieldType,
    ) -> Optional[Type]:
        field_type_to_serialized_description_class_mapper = {
            PluginFieldType.STRING: SerializedStringDescription,
            PluginFieldType.ENUM: SerializedEnumDescription,
            PluginFieldType.CHECKMARK: SerializedCheckboxDescription,
        }

        return field_type_to_serialized_description_class_mapper.get(value_type)
