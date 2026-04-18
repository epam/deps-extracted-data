from typing import Optional, Type, Union

from pydantic import Field, field_validator
from pydantic_core.core_schema import ValidationInfo

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.model.plugin.fields.descriptions import (
    AbstractDescription,
    StringDescription,
    TableColumnDescription,
    TableDescription,
)

from ...base.configured_base_serializer import ConfiguredBaseSerializer
from .string_description import SerializedStringDescription

SerializedColumnTypeDescription = Union[SerializedStringDescription]


__all__ = ["SerializedTableColumnDescription", "SerializedTableDescription"]


class SerializedTableColumnDescription(ConfiguredBaseSerializer):
    title: str
    column_type: PluginFieldType = Field(alias="columnType")
    type_description: Optional[SerializedColumnTypeDescription] = Field(None, alias="columnMeta")

    @field_validator("type_description")
    def validate_type_description(
        cls, type_description: Optional[SerializedColumnTypeDescription], schema: ValidationInfo
    ) -> Optional[SerializedColumnTypeDescription]:
        column_type = schema.data["column_type"]

        expected_serialized_description_class = cls._get_column_type_serialized_description_class_by_column_type(
            column_type
        )

        if (
            type_description
            and expected_serialized_description_class
            and not isinstance(type_description, expected_serialized_description_class)
        ):
            raise ValueError(
                f"Incorrect column type description format. Column type is {column_type.value} "
                + f"while column type description is of type {type(type_description).__name__}"
            )

        return type_description

    def to_model(self) -> TableColumnDescription:
        return TableColumnDescription(
            title=self.title,
            type_description=self._type_description_to_model(),
        )

    @classmethod
    def from_model(cls, column_description: TableColumnDescription) -> "SerializedTableColumnDescription":
        if isinstance(column_description.type_description, StringDescription):
            column_type = PluginFieldType.STRING
            type_description = SerializedStringDescription.from_model(column_description.type_description)

        else:
            raise NotImplementedError(
                "Table column type description serializer for column type description of type "
                + f"{type(column_description.type_description).__name__} is not implemented."
            )

        return cls(
            title=column_description.title,
            column_type=column_type,
            type_description=type_description,
        )

    def _get_default_column_type_description_class(self) -> Type[AbstractDescription]:
        if self.column_type == PluginFieldType.STRING:
            return StringDescription

        raise TypeError("The table column type can only be a string.")

    def _type_description_to_model(self) -> AbstractDescription:
        default_column_type_description_class = self._get_default_column_type_description_class()

        type_description = (
            self.type_description.to_model() if self.type_description else default_column_type_description_class()
        )

        if not isinstance(type_description, default_column_type_description_class):
            raise TypeError(
                "Wrong table column type description. "
                + f"Description must be an instance of {default_column_type_description_class.__name__}"
            )

        return type_description

    @staticmethod
    def _get_column_type_serialized_description_class_by_column_type(
        column_type: PluginFieldType,
    ) -> Type:
        column_type_to_column_type_serialized_description_mapper = {
            PluginFieldType.STRING: SerializedStringDescription,
        }

        if column_type not in column_type_to_column_type_serialized_description_mapper:
            raise ValueError(f"Table column of type {column_type.value} is not allowed.")

        return column_type_to_column_type_serialized_description_mapper[column_type]


class SerializedTableDescription(ConfiguredBaseSerializer):
    column_descriptions: list[SerializedTableColumnDescription] = Field(alias="columns")

    def to_model(self) -> TableDescription:
        return TableDescription(
            column_descriptions=[column_description.to_model() for column_description in self.column_descriptions]
        )

    @classmethod
    def from_model(cls, table_description: TableDescription) -> "SerializedTableDescription":
        return cls(
            column_descriptions=[
                SerializedTableColumnDescription.from_model(column_description)
                for column_description in table_description.column_descriptions
            ]
        )
