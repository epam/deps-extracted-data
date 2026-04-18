from typing import Any, Optional

from deps_extracted_data.constants import CharType

from ..abstract_field import AbstractFieldBuilder
from ..descriptions import StringDescription
from .string_list_field import StringListField

__all__ = ["StringListFieldBuilder"]


class StringListFieldBuilder(AbstractFieldBuilder):
    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        parent: Optional[Any] = None,
    ) -> None:
        super().__init__(code, name, required=required, parent=parent)

        self._description: Optional[StringDescription] = None

    def with_description(
        self,
        char_type: Optional[CharType] = None,
        char_whitelist: Optional[str] = None,
        char_blacklist: Optional[str] = None,
        display_char_limit: Optional[int] = None,
    ) -> "StringListFieldBuilder":
        if self._description is None:
            self._description = StringDescription(char_type, char_whitelist, char_blacklist, display_char_limit)

        else:
            raise RuntimeError("Field description is already defined.")

        return self

    def build(self) -> StringListField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> StringListField:
        return StringListField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
            description=self._description,
        )
