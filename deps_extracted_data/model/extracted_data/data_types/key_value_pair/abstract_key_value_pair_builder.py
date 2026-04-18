# type: ignore

import abc
import enum
from typing import Any, Generic, Optional

from ..entity_id import EntityId
from ..generic_data import *
from .key_value_pair import *

__all__ = ["AbstractKeyValuePairBuilder"]


class AbstractKeyValuePairBuilder(abc.ABC, Generic[Data]):
    def __init__(self, *, parent: Optional[Any] = None) -> None:
        self._parent = parent
        self._element_builder = self._get_element_builder()

        self._id: EntityId = None
        self._key: GenericData = None
        self._value: GenericData = None

    def with_key(self, value: str) -> Any:
        element_builder = self._element_builder(self.Selector.KEY, parent=self)
        element_builder._add_value(value)  # noqa: WPS437

        return element_builder

    def with_value(self, value: Data) -> Any:
        element_builder = self._element_builder(self.Selector.VALUE, parent=self)
        element_builder._add_value(value)  # noqa: WPS437

        return element_builder

    def build(self) -> KeyValuePair:
        if self._parent:
            self._add_key_value_pair()
            return self._parent.build()

        return KeyValuePair(id_=self._id, key=self._key, value=self._value)

    def set_key(self, key: GenericData) -> None:  # noqa: WPS615
        self._key = key

    def set_value(self, value: GenericData) -> None:  # noqa: WPS615
        self._value = value

    @abc.abstractmethod
    def _get_element_builder(self) -> Any:
        pass

    @abc.abstractmethod
    def _add_key_value_pair(self) -> None:
        pass

    def _with_id(self, id_: Optional[str] = None) -> "AbstractKeyValuePairBuilder":
        self._id = EntityId(id_)

        return self

    def _build_key_value_pair(self) -> KeyValuePair:
        if self._id is None:
            self._id = EntityId()
        return KeyValuePair(
            id_=self._id,
            key=self._key,
            value=self._value,
        )

    class Selector(enum.Enum):
        KEY = enum.auto()
        VALUE = enum.auto()
