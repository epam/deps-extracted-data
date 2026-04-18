from ..abstract_field import AbstractFieldBuilder
from .checkbox_field import CheckboxField

__all__ = ["CheckboxFieldBuilder"]


class CheckboxFieldBuilder(AbstractFieldBuilder):
    def build(self) -> CheckboxField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> CheckboxField:
        return CheckboxField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
        )
