from typing import Any, Optional, Union

from pydantic import Field, field_validator

from deps_extracted_data.model.extracted_data import (
    EntityId,
    ExtractedData,
    ExtractedField,
)
from deps_extracted_data.model.extracted_data.data_types import (
    MAX_ALIAS_LENGTH,
    MIN_ALIAS_LENGTH,
    GenericList,
)

from .configured_base_serializer import ConfiguredBaseSerializer
from .field_data import SerializedDictFieldData, SerializedGenericData
from .group import SerializedGroup
from .table_data import SerializedTableFieldData

__all__ = ["SerializedExtractedField", "SerializedExtractedData", "FieldDataType"]

FieldDataType = Union[
    SerializedGenericData,
    list[SerializedGenericData],
    SerializedDictFieldData,
    list[SerializedDictFieldData],
    SerializedTableFieldData,
    list[SerializedTableFieldData],
]


class SerializedExtractedField(ConfiguredBaseSerializer):
    field_code: str = Field(..., alias="fieldCode")
    data: FieldDataType
    aliases: Optional[dict[str, str]] = None

    def to_model(self) -> ExtractedField:
        data = (
            GenericList(
                elements=[x.to_model() for x in self.data],
                aliases={EntityId(key): val for key, val in self.aliases.items()}
                if self.aliases
                else self.aliases,  # noqa: WPS221
            )
            if isinstance(self.data, list)
            else self.data.to_model()
        )

        return ExtractedField(
            field_code=self.field_code,
            data=data,  # type: ignore
        )

    def model_dump(self, **kwargs) -> dict[str, Any]:
        """
        Generate a dictionary representation of the model.
        Removes the 'aliases' field from the result if it is None.
        This behavior ensures that the 'aliases' field is not included in the output
        when it has the default value of None.
        """
        result = super().model_dump(**kwargs)
        if "aliases" in result and result["aliases"] is None:
            result.pop("aliases")
        return result

    @field_validator("aliases")
    def check_length_of_aliases(cls, v):
        for value in v.values() if v else {}:
            if MIN_ALIAS_LENGTH > len(value) or len(value) > MAX_ALIAS_LENGTH:
                error_message = (
                    f"Alias length error! Alias mustn't be more than {MAX_ALIAS_LENGTH} "
                    + f"and less than {MIN_ALIAS_LENGTH} characters."
                )
                raise ValueError(error_message)

        return v


class SerializedExtractedData(ConfiguredBaseSerializer):
    document_id: int = Field(..., alias="documentId")
    fields: list[SerializedExtractedField]
    groups: list[SerializedGroup] = Field(default_factory=list)

    def to_model(self) -> ExtractedData:
        extracted_data = ExtractedData(document_id=self.document_id)
        extracted_data.add_extracted_fields([field.to_model() for field in self.fields])
        extracted_data.add_groups([group.to_model() for group in self.groups])
        return extracted_data
