from typing import Any, Optional

from deps_extracted_data import (
    CheckboxValue,
    ExtractedField,
    GenericData,
    GenericDataBuilder,
)
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import CheckboxDescription

__all__ = ["CheckboxField"]


class CheckboxField(AbstractField):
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
        super().__init__(code, name, PluginFieldType.CHECKMARK, required, confidential, read_only)
        self.description = description or CheckboxDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, CheckboxField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_checkbox(self.extracted_field)
        super().build()

    class Builder(GenericDataBuilder[CheckboxValue]):
        def __init__(self, *, parent: Optional[Any] = None):
            super().__init__(value_types=(CheckboxValue,), parent=parent)

        def _add_generic_data(self) -> None:
            self._parent.extracted_field = ExtractedField[GenericData[CheckboxValue]](
                self._parent.code, self._build_generic_data()
            )
