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
from ..descriptions import EnumDescription

__all__ = ["EnumListField"]


class EnumListField(AbstractField):
    description = Guard[EnumDescription](EnumDescription, ImmutableCheck())

    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        confidential: bool = False,
        read_only: bool = False,
        description: Optional[EnumDescription] = None,
    ) -> None:
        super().__init__(code, name, PluginFieldType.LIST, required, confidential, read_only)

        self.description = description or EnumDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, EnumListField) and super().__eq__(other) and self.description == other.description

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
