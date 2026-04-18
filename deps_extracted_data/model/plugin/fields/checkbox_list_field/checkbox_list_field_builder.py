from ..abstract_field import AbstractFieldBuilder
from .checkbox_list_field import CheckboxListField

__all__ = ["CheckboxListFieldBuilder"]


class CheckboxListFieldBuilder(AbstractFieldBuilder):
    def build(self) -> CheckboxListField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> CheckboxListField:
        return CheckboxListField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
        )
