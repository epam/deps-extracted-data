from typing import List, Optional

from deps_extracted_data.guards import Guard, ImmutableCheck

from .abstract_description import AbstractDescription
from .string_description import StringDescription

ALLOWED_TABLE_COLUMN_TYPE_DESCRIPTIONS = (StringDescription,)

__all__ = ["TableColumnDescription", "TableDescription"]


class TableColumnDescription(AbstractDescription):
    title = Guard[str](str, ImmutableCheck())
    type_description = Guard[AbstractDescription](AbstractDescription, ImmutableCheck())

    def __init__(self, title: str, type_description: Optional[AbstractDescription] = None):
        self.title = title

        if type_description:
            self._check_type_description(type_description)

        self.type_description = type_description or StringDescription()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, TableColumnDescription)
            and other.title == self.title
            and other.type_description == self.type_description
        )

    @staticmethod
    def _check_type_description(type_description: AbstractDescription) -> None:
        if not isinstance(type_description, ALLOWED_TABLE_COLUMN_TYPE_DESCRIPTIONS):
            raise TypeError(
                f"Wrong table column type description type ({type(type_description)}). "
                + f"Allowed description types - {ALLOWED_TABLE_COLUMN_TYPE_DESCRIPTIONS}"
            )


class TableDescription(AbstractDescription):
    column_descriptions = Guard[List[TableColumnDescription]](list, ImmutableCheck())

    def __init__(self, column_descriptions: Optional[List[TableColumnDescription]] = None):
        self.column_descriptions = column_descriptions or []

    def __eq__(self, other: object) -> bool:
        return isinstance(other, TableDescription) and other.column_descriptions == self.column_descriptions
