from abc import ABC, abstractmethod
from typing import Any, Optional

__all__ = ["AbstractFieldBuilder"]


class AbstractFieldBuilder(ABC):
    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        parent: Optional[Any] = None,
    ) -> None:
        self._code = code
        self._name = name
        self._required = required

        self._confidential = False
        self._read_only = False

        self._parent = parent

    def as_confidential(self) -> "AbstractFieldBuilder":
        self._confidential = True
        return self

    def as_read_only(self) -> "AbstractFieldBuilder":
        self._read_only = True
        return self

    def as_required(self) -> "AbstractFieldBuilder":
        self._required = True
        return self

    def with_name(self, name: str) -> Any:
        self._add_field()
        return self._parent.with_name(name)

    def with_engine(self, engine: str) -> Any:
        self._add_field()
        return self._parent.with_engine(engine)

    def with_language(self, language: str) -> Any:
        self._add_field()
        return self._parent.with_language(language)

    def with_string(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_string(code, name, required=required)

    def with_enum(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_enum(code, name, required=required)

    def with_key_value_pair(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> Any:
        self._add_field()
        return self._parent.with_key_value_pair(code, name, required=required)

    def with_checkbox(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_checkbox(code, name, required=required)

    def with_date(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_date(code, name, required=required)

    def with_table(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_table(code, name, required=required)

    def with_string_list(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_string_list(code, name, required=required)

    def with_checkbox_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> Any:
        self._add_field()
        return self._parent.with_checkbox_list(code, name, required=required)

    def with_enum_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> Any:
        self._add_field()
        return self._parent.with_enum_list(code, name, required=required)

    def with_key_value_pair_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> Any:
        self._add_field()
        return self._parent.with_key_value_pair_list(code, name, required=required)

    def with_table_list(self, code: str, name: str, *, required: bool = False) -> Any:
        self._add_field()
        return self._parent.with_table_list(code, name, required=required)

    @abstractmethod
    def _add_field(self) -> Any:
        pass
