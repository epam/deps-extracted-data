from typing import Any, Optional

from deps_extracted_data import (
    CheckboxValue,
    ExtractedField,
    GenericData,
    GenericList,
    GenericListBuilder,
)
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import CheckboxDescription

__all__ = ["CheckboxListField"]


class CheckboxListField(AbstractField):
    description = Guard[CheckboxDescription](CheckboxDescription, ImmutableCheck())

    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        confidential: bool = False,
        read_only: bool = False,
        description: Optional[CheckboxDescription] = None,
    ) -> None:
        super().__init__(code, name, PluginFieldType.LIST, required, confidential, read_only)
        self.description = description or CheckboxDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, CheckboxListField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_checkbox_list(self.extracted_field)
        super().build()

    class Builder(GenericListBuilder[CheckboxValue]):
        def __init__(self, *, parent: Optional[Any] = None) -> None:
            super().__init__(element_type=CheckboxValue, parent=parent)

        def _add_list(self) -> None:
            self._parent.extracted_field = ExtractedField[GenericList[GenericData[CheckboxValue]]](
                self._parent.code, self._build_list()
            )
