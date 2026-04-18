from deps_extracted_data import ExtractedField, KeyValuePair, KeyValuePairBuilder
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import KeyValuePairDescription

__all__ = ["KeyValuePairField"]


class KeyValuePairField(AbstractField):
    description = Guard[KeyValuePairDescription](KeyValuePairDescription, ImmutableCheck())

    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        confidential: bool = False,
        read_only: bool = False,
        description: KeyValuePairDescription,
    ) -> None:
        super().__init__(code, name, PluginFieldType.DICT, required, confidential, read_only)
        self.description = description or KeyValuePairDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, KeyValuePairField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_key_value_pair(self.extracted_field)
        super().build()

    class Builder(KeyValuePairBuilder):
        def _add_key_value_pair(self) -> None:
            self._parent.extracted_field = ExtractedField[KeyValuePair](self._parent.code, self._build_key_value_pair())
