from typing import Any, Optional

from ..abstract_field import AbstractFieldBuilder
from ..descriptions import DateDescription
from .date_field import DateField

__all__ = ["DateFieldBuilder"]


class DateFieldBuilder(AbstractFieldBuilder):
    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        parent: Optional[Any] = None,
    ) -> None:
        super().__init__(code, name, required=required, parent=parent)

        self._description: Optional[DateDescription] = None

    def with_description(self, format: str, display_char_limit: Optional[int] = None) -> "DateFieldBuilder":
        if self._description is None:
            self._description = DateDescription(format, display_char_limit)

        else:
            raise RuntimeError("Field description is already defined.")

        return self

    def build(self) -> DateField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> DateField:
        return DateField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
            description=self._description,
        )
