from typing import Any, Optional

from ..abstract_field import AbstractFieldBuilder
from ..descriptions import EnumDescription
from .enum_field import EnumField

__all__ = ["EnumFieldBuilder"]


class EnumFieldBuilder(AbstractFieldBuilder):
    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        parent: Optional[Any] = None,
    ) -> None:
        super().__init__(code, name, required=required, parent=parent)

        self._description: Optional[EnumDescription] = None

    def with_description(self, options: list[str]) -> "EnumFieldBuilder":
        if self._description is None:
            self._description = EnumDescription(options)

        else:
            raise RuntimeError("Field description is already defined.")

        return self

    def build(self) -> EnumField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> EnumField:
        if self._description is None:
            raise RuntimeError("Field description must be set.")

        return EnumField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
            description=self._description,
        )
