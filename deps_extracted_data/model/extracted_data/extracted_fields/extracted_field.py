# type: ignore

from typing import Generic, TypeVar

from deps_extracted_data.guards import Guard, ImmutableCheck

from ..data_types import GenericData, GenericList, KeyValuePair, Table

__all__ = ["ExtractedField", "FieldData"]

FieldData = TypeVar(
    "FieldData",
    GenericData,
    KeyValuePair,
    Table,
    GenericList,
)


class ExtractedField(Generic[FieldData]):
    field_code = Guard[str](str, ImmutableCheck())
    data = Guard[FieldData](FieldData, ImmutableCheck())

    def __init__(self, field_code: str, data: FieldData) -> None:
        self.field_code = field_code
        self.data = data

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__) and self.field_code == other.field_code and self.data == other.data
        )  # noqa: WPS221
