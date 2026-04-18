# type: ignore

import abc
from typing import Any, Generic, Optional, Tuple

from ...default_confidence import NULL_CONFIDENCE
from ..entity_id import *
from ..source_coordinates import *
from .generic_data import *

__all__ = ["AbstractGenericDataBuilder"]


class AbstractGenericDataBuilder(abc.ABC, Generic[Data]):
    def __init__(
        self,
        value_types: Tuple[type],
        *,
        parent: Optional[Any] = None,
    ) -> None:
        self._id = None
        self._parent = parent
        self._value: Data = None
        self._value_types = value_types

        self._confidence: float = NULL_CONFIDENCE
        self._coordinates: Coordinates = None

    def with_value(self, value: Data) -> "AbstractGenericDataBuilder":
        self._add_value(value)
        return self

    def with_confidence(self, confidence: float) -> "AbstractGenericDataBuilder":
        self._confidence = confidence
        return self

    def with_coordinates(
        self,
        coordinates: Optional[Coordinates] = None,
    ) -> "AbstractGenericDataBuilder":
        self._coordinates = coordinates
        return self

    def build(self) -> GenericData[Data]:
        if self._parent:
            self._add_generic_data()
            return self._parent.build()

        return self._build_generic_data()

    def _with_id(self, id_: Optional[str] = None) -> "AbstractGenericDataBuilder":
        self._id = EntityId(id_)
        return self

    def _add_value(self, value: Data) -> None:
        self._check_value_type(value)
        self._value = value

    def _check_value_type(self, value: Data):
        if not isinstance(value, self._value_types):
            raise TypeError(f"Wrong value type - '{type(value)}', expected types - '{self._value_types}'")

    @abc.abstractmethod
    def _add_generic_data(self) -> None:
        pass

    def _build_generic_data(self) -> GenericData[Data]:
        if self._id is None:
            self._id = EntityId()

        if self._coordinates is None:
            return GenericData[Data](id_=self._id, value=self._value, confidence=self._confidence)

        elif self._is_bbox_coordinates():
            return GenericData[Data].with_bbox_coordinates(
                id_=self._id,
                value=self._value,
                coordinates=self._coordinates,
                confidence=self._confidence,
            )
        elif self._is_table_coordinates():
            return GenericData[Data].with_table_coordinates(
                id_=self._id,
                value=self._value,
                coordinates=self._coordinates,
                confidence=self._confidence,
            )
        elif self._is_text_coordinates():
            return GenericData[Data].with_text_coordinates(
                id_=self._id,
                value=self._value,
                coordinates=self._coordinates,
                confidence=self._confidence,
            )
        else:
            raise RuntimeError("Wrong coordinates type.")  # noqa: WPS503

    def _is_bbox_coordinates(self) -> bool:
        return (
            isinstance(self._coordinates, list)  # type: ignore
            and self._coordinates
            and isinstance(self._coordinates[0], SourceBboxCoordinates)
        )

    def _is_table_coordinates(self) -> bool:
        return (
            isinstance(self._coordinates, list)  # type: ignore
            and self._coordinates
            and isinstance(self._coordinates[0], SourceTableCoordinates)
        )

    def _is_text_coordinates(self) -> bool:
        return (
            isinstance(self._coordinates, list)  # type: ignore
            and self._coordinates
            and isinstance(self._coordinates[0], SourceTextCoordinates)
        )
