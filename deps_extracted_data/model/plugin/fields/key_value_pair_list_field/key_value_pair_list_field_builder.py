from typing import Any, Optional

from deps_extracted_data.constants import CharType

from ..abstract_field import AbstractFieldBuilder
from ..descriptions import (
    AbstractDescription,
    CheckboxDescription,
    EnumDescription,
    KeyValuePairDescription,
    StringDescription,
)
from .key_value_pair_list_field import KeyValuePairListField

__all__ = ["KeyValuePairListFieldBuilder"]


class KeyValuePairListFieldBuilder(AbstractFieldBuilder):
    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        parent: Optional[Any] = None,
    ) -> None:
        super().__init__(code, name, required=required, parent=parent)

        self._key_description: Optional[AbstractDescription] = None
        self._value_description: Optional[AbstractDescription] = None

    def with_string_key(
        self,
        char_type: Optional[CharType] = None,
        char_whitelist: Optional[str] = None,
        char_blacklist: Optional[str] = None,
        display_char_limit: Optional[int] = None,
    ) -> "KeyValuePairListFieldBuilder":
        if self._key_description is None:
            self._key_description = StringDescription(char_type, char_whitelist, char_blacklist, display_char_limit)

        else:
            raise RuntimeError("Key description is already defined.")

        return self

    def with_enum_key(self, options: list[str]) -> "KeyValuePairListFieldBuilder":
        if self._key_description is None:
            self._key_description = EnumDescription(options=options)

        else:
            raise RuntimeError("Key description is already defined.")

        return self

    def with_string_value(
        self,
        char_type: Optional[CharType] = None,
        char_whitelist: Optional[str] = None,
        char_blacklist: Optional[str] = None,
        display_char_limit: Optional[int] = None,
    ) -> "KeyValuePairListFieldBuilder":
        if self._value_description is None:
            self._value_description = StringDescription(char_type, char_whitelist, char_blacklist, display_char_limit)

        else:
            raise RuntimeError("Value description is already defined.")

        return self

    def with_enum_value(self, options: list[str]) -> "KeyValuePairListFieldBuilder":
        if self._value_description is None:
            self._value_description = EnumDescription(options)

        else:
            raise RuntimeError("Value description is already defined.")

        return self

    def with_checkbox_value(self) -> "KeyValuePairListFieldBuilder":
        if self._value_description is None:
            self._value_description = CheckboxDescription()

        else:
            raise RuntimeError("Value description is already defined.")

        return self

    def build(self) -> KeyValuePairListField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> KeyValuePairListField:
        return KeyValuePairListField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
            description=self._build_description(),
        )

    def _build_description(self) -> KeyValuePairDescription:
        if not self._key_description:
            self._key_description = StringDescription()

        if not self._value_description:
            self._value_description = StringDescription()

        return KeyValuePairDescription(
            key_description=self._key_description,
            value_description=self._value_description,
        )
