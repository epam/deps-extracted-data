# type: ignore
from enum import Enum
from statistics import mean
from typing import Generic, Optional, Type, TypeVar, Union

from deps_extracted_data.guards import FrameImmutableCheck, Guard, ImmutableCheck

from ...default_confidence import NULL_CONFIDENCE
from ..entity_id import EntityId
from ..source_coordinates import *

__all__ = ["GenericData", "Data", "CheckboxValue"]


class CheckboxValue(Enum):
    CHECKED = "checked"
    UNCHECKED = "unchecked"
    UNRECOGNIZED = "unrecognized"

    @property
    def mapped_value(self) -> Optional[bool]:
        if self == CheckboxValue.CHECKED:
            return True
        if self == CheckboxValue.UNCHECKED:
            return False
        if self == CheckboxValue.UNRECOGNIZED:
            return None
        raise ValueError(f"{self} is not mapped to any value")

    @classmethod
    def create(cls, value: Optional[bool | str]) -> "CheckboxValue":  # noqa: WPS212
        if value is True:
            return cls.CHECKED
        if value is False:
            return cls.UNCHECKED
        if value is None:
            return cls.UNRECOGNIZED

        if isinstance(value, str):
            val = value.strip().lower()
            if val in {"checked", "true"}:
                return cls.CHECKED
            if val in {"unchecked", "false"}:
                return cls.UNCHECKED
            if val == "unrecognized":
                return cls.UNRECOGNIZED

        raise ValueError(f"{value} is not a valid {cls} variant")


Data = TypeVar("Data", str, CheckboxValue)


class GenericData(Generic[Data]):
    id = Guard[EntityId](EntityId, ImmutableCheck())
    value = Guard[Data](Data, FrameImmutableCheck(__file__, "merge"))  # type: ignore
    confidence = Guard[float](float, FrameImmutableCheck(__file__, "merge"))
    source_bbox_coordinates = Guard[list[SourceBboxCoordinates]](list, FrameImmutableCheck(__file__, "merge"))
    source_table_coordinates = Guard[list[SourceTableCoordinates]](list, FrameImmutableCheck(__file__, "merge"))
    source_text_coordinates = Guard[list[SourceTextCoordinates]](list, FrameImmutableCheck(__file__, "merge"))

    def __init__(
        self,
        value: Data,
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> None:
        self.value = value
        self.confidence = confidence
        self.id = id_ or EntityId()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.id == other.id
            and self.value == other.value
            and self.confidence == other.confidence
            and self.source_text_coordinates == other.source_text_coordinates
            and self.source_bbox_coordinates == other.source_bbox_coordinates
            and self.source_table_coordinates == other.source_table_coordinates
        )

    @classmethod
    def with_bbox_coordinates(
        cls,
        value: Data,
        coordinates: list[SourceBboxCoordinates],
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> "GenericData":
        fd = cls(id_=id_, value=value, confidence=confidence)
        fd.source_bbox_coordinates = coordinates
        return fd

    @classmethod
    def with_table_coordinates(
        cls,
        value: Data,
        coordinates: list[SourceTableCoordinates],
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> "GenericData":
        fd = cls(id_=id_, value=value, confidence=confidence)
        fd.source_table_coordinates = coordinates
        return fd

    @classmethod
    def with_text_coordinates(
        cls,
        value: Data,
        coordinates: list[SourceTextCoordinates],
        confidence: float = NULL_CONFIDENCE,
        id_: Optional[EntityId] = None,
    ) -> "GenericData":
        fd = cls(id_=id_, value=value, confidence=confidence)
        fd.source_text_coordinates = coordinates
        return fd

    def merge(self, other_data: "GenericData"):
        if not self.has_same_type_with(other_data):
            raise ValueError(f"Can't merge types {self.__class__.__name__} with {self.__class__.__name__}")

        self_used_coordinates_type = self._get_used_coordinates_type()
        other_used_coordinates_type = other_data._get_used_coordinates_type()
        if self_used_coordinates_type != other_used_coordinates_type:
            raise ValueError("Data with different coordinates can't be merged")

        self.value = f"{self.value}\n{other_data.value}"
        self.confidence = mean([self.confidence, other_data.confidence])

        if self_used_coordinates_type == SourceBboxCoordinates:
            self.source_bbox_coordinates.extend(other_data.source_bbox_coordinates)
        elif self_used_coordinates_type == SourceTableCoordinates:
            self.source_table_coordinates.extend(other_data.source_table_coordinates)
        elif self_used_coordinates_type == SourceTextCoordinates:
            self.source_text_coordinates.extend(other_data.source_text_coordinates)

    def has_same_type_with(self, other_data: "GenericData") -> bool:
        if not isinstance(other_data, GenericData):
            return False
        for type_ in (str, bool):
            if isinstance(self.value, type_) ^ isinstance(other_data.value, type_):
                return False
        return True

    def _get_used_coordinates_type(  # noqa: WPS320
        self,
    ) -> Optional[Union[Type[SourceBboxCoordinates], Type[SourceTableCoordinates], Type[SourceTextCoordinates]]]:
        if self.source_bbox_coordinates is not None:
            return SourceBboxCoordinates

        if self.source_table_coordinates is not None:
            return SourceTableCoordinates

        if self.source_text_coordinates is not None:
            return SourceTextCoordinates

        return None
