from typing import Optional, Type, Union

from pydantic import Field, field_validator
from pydantic_core.core_schema import ValidationInfo

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.model.plugin.fields import (
    AbstractField,
    CheckboxField,
    CheckboxListField,
    DateField,
    EnumField,
    EnumListField,
    KeyValuePairField,
    KeyValuePairListField,
    StringField,
    StringListField,
    TableField,
    TableListField,
)

from ..base.configured_base_serializer import ConfiguredBaseSerializer
from .descriptions import (
    SerializedCheckboxDescription,
    SerializedDateDescription,
    SerializedEnumDescription,
    SerializedKeyValuePairDescription,
    SerializedListDescription,
    SerializedStringDescription,
    SerializedTableDescription,
)

SerializedPluginFieldDescription = Union[
    SerializedKeyValuePairDescription,
    SerializedTableDescription,
    SerializedEnumDescription,
    SerializedStringDescription,
    SerializedListDescription,
    SerializedCheckboxDescription,
    SerializedDateDescription,
]


__all__ = ["SerializedPluginField"]


class SerializedPluginField(ConfiguredBaseSerializer):
    id: Optional[str] = Field(None, alias="pk")
    code: str
    name: str
    type: PluginFieldType = Field(alias="fieldType")
    required: bool = False
    confidential: bool = False
    read_only: bool = Field(default=False, alias="readOnly")
    description: Optional[SerializedPluginFieldDescription] = Field(None, alias="fieldMeta")

    @field_validator("type")
    def validate_type(cls, field_type: PluginFieldType) -> PluginFieldType:
        expected_description_type = cls._get_serialized_description_class_by_field_type(field_type)

        if not expected_description_type:
            raise ValueError(f"Wrong field type - {field_type.value}")

        return field_type

    @field_validator("description")
    def validate_description(
        cls,
        description: Optional[SerializedPluginFieldDescription],
        schema: ValidationInfo,
    ) -> Optional[SerializedPluginFieldDescription]:
        field_type = schema.data.get("type")

        if field_type and description:
            expected_description_type = cls._get_serialized_description_class_by_field_type(field_type)

            if not expected_description_type or not isinstance(description, expected_description_type):
                raise ValueError(
                    f"Cannot create field due to incorrect description format. Field type is '{field_type.value}' "
                    + f"while description is of type: {description.__class__.__name__}"
                )

        return description

    def to_model(self) -> AbstractField:
        description = self.description.to_model() if self.description else None

        field_class = self._get_field_class()

        return field_class(  # type: ignore
            code=self.code,
            name=self.name,
            required=self.required,
            confidential=self.confidential,
            read_only=self.read_only,
            description=description,
        )

    @classmethod
    def from_model(cls, plugin_field: AbstractField) -> "SerializedPluginField":
        serialized_description_class = cls._get_serialized_description_class_by_field_type(plugin_field.type)

        return cls(
            id=plugin_field.code,
            code=plugin_field.code,
            name=plugin_field.name,
            type=plugin_field.type,
            required=plugin_field.required,
            confidential=plugin_field.confidential,
            read_only=plugin_field.read_only,
            description=serialized_description_class.from_model(plugin_field.description)
            if serialized_description_class and plugin_field.description
            else None,
        )

    def _get_field_class(self) -> Type[AbstractField]:
        plugin_field_type_to_field_class_mapper = {
            PluginFieldType.STRING: StringField,
            PluginFieldType.ENUM: EnumField,
            PluginFieldType.TABLE: TableField,
            PluginFieldType.DICT: KeyValuePairField,
            PluginFieldType.CHECKMARK: CheckboxField,
            PluginFieldType.DATE: DateField,
            PluginFieldType.LIST: {
                PluginFieldType.STRING: StringListField,
                PluginFieldType.ENUM: EnumListField,
                PluginFieldType.TABLE: TableListField,
                PluginFieldType.DICT: KeyValuePairListField,
                PluginFieldType.CHECKMARK: CheckboxListField,
            },
        }

        if self.type == PluginFieldType.LIST:
            field_class = plugin_field_type_to_field_class_mapper[self.type].get(self.description.base_type)

            if not field_class:
                raise NotImplementedError(
                    f"Plugin list field with base type description {self.description.base_type.value} not implemented."
                )

        else:
            field_class = plugin_field_type_to_field_class_mapper.get(self.type)

            if not field_class:
                raise NotImplementedError(
                    f"Plugin field description for field with type {self.type.value} not implemented."
                )

        return field_class

    @staticmethod
    def _get_serialized_description_class_by_field_type(
        field_type: PluginFieldType,
    ) -> Optional[Type]:
        plugin_field_type_to_serialized_description_class_mapper = {
            PluginFieldType.STRING: SerializedStringDescription,
            PluginFieldType.ENUM: SerializedEnumDescription,
            PluginFieldType.TABLE: SerializedTableDescription,
            PluginFieldType.DICT: SerializedKeyValuePairDescription,
            PluginFieldType.LIST: SerializedListDescription,
            PluginFieldType.CHECKMARK: SerializedCheckboxDescription,
            PluginFieldType.DATE: SerializedDateDescription,
        }

        return plugin_field_type_to_serialized_description_class_mapper.get(field_type)
