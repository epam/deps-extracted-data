# type: ignore

from typing import Any, Optional, Type

from ...group import GroupMixin
from ..generic_data import *
from .abstract_key_value_pair_builder import *
from .key_value_pair import KeyValuePair

__all__ = ["KeyValuePairBuilder"]


class KeyValuePairBuilder(AbstractKeyValuePairBuilder, GroupMixin):
    def build(self) -> KeyValuePair:
        kv_pair = super().build()
        if self._parent:
            self._add_group(self._id(), parent=self._parent)
        return kv_pair

    def _get_element_builder(self) -> "Type[KeyValuePairBuilder.ElementBuilder]":
        return self.ElementBuilder

    def _add_key_value_pair(self) -> None:
        pass

    class ElementBuilder(AbstractGenericDataBuilder[Data]):
        def __init__(
            self,
            selector: "KeyValuePairBuilder.Selector",
            *,
            parent: Optional[Any] = None,
        ) -> None:
            super().__init__(value_types=(str, CheckboxValue), parent=parent)

            self._selector = selector

        def with_key(self, value: str) -> "KeyValuePairBuilder":
            self._add_generic_data()
            return self._parent.with_key(value)

        def with_value(self, value: Data) -> "KeyValuePairBuilder":
            self._add_generic_data()
            return self._parent.with_value(value)

        def _add_generic_data(self) -> None:
            if self._selector == KeyValuePairBuilder.Selector.KEY:
                self._parent.set_key(self._build_generic_data())

            if self._selector == KeyValuePairBuilder.Selector.VALUE:
                self._parent.set_value(self._build_generic_data())
