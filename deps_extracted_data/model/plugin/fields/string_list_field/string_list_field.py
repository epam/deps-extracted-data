from typing import Any, Optional

from deps_extracted_data import (
    ExtractedField,
    GenericData,
    GenericList,
    GenericListBuilder,
)
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import StringDescription

__all__ = ["StringListField"]


class StringListField(AbstractField):
    description = Guard[StringDescription](StringDescription, ImmutableCheck())

    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        confidential: bool = False,
        read_only: bool = False,
        description: Optional[StringDescription] = None,
    ) -> None:
        super().__init__(code, name, PluginFieldType.LIST, required, confidential, read_only)

        self.description = description if description else StringDescription()

    def __str__(self) -> str:
        return f"StringListField with code: {self.code}, name: {self.name}"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, StringListField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_string_list(self.extracted_field)
        super().build()

    class Builder(GenericListBuilder[str]):
        def __init__(self, *, parent: Optional[Any] = None) -> None:
            super().__init__(element_type=str, parent=parent)

        def _add_list(self) -> None:
            self._parent.extracted_field = ExtractedField[GenericList[GenericData[str]]](
                self._parent.code, self._build_list()
            )
