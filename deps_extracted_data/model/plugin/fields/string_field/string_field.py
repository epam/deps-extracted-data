from typing import Any, Optional

from deps_extracted_data import ExtractedField, GenericData, GenericDataBuilder
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import StringDescription

__all__ = ["StringField"]


class StringField(AbstractField):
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
        super().__init__(code, name, PluginFieldType.STRING, required, confidential, read_only)

        self.description = description if description else StringDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, StringField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_string(self.extracted_field)
        super().build()

    class Builder(GenericDataBuilder[str]):
        def __init__(self, *, parent: Optional[Any] = None):
            super().__init__(value_types=(str,), parent=parent)

        def _add_generic_data(self) -> None:
            self._parent.extracted_field = ExtractedField[GenericData[str]](
                self._parent.code, self._build_generic_data()
            )
