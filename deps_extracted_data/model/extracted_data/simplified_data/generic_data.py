from typing import TypedDict

from .source_coordinates import SimplifiedSourceBboxCoordinates

__all__ = ["SimplifiedGenericData", "SimplifiedCoordinates"]


class SimplifiedCoordinates(TypedDict, total=False):
    source_bbox: list[SimplifiedSourceBboxCoordinates]
    source_table: dict
    source_text: dict


class SimplifiedGenericData(TypedDict):
    value: str
    coordinates: SimplifiedCoordinates
