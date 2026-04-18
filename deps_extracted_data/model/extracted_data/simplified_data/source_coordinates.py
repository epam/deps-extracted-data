from typing import TypedDict

__all__ = ["SimplifiedBbox", "SimplifiedSourceBboxCoordinates"]


class SimplifiedBbox(TypedDict):
    x: float
    y: float
    w: float
    h: float


class SimplifiedSourceBboxCoordinates(TypedDict):
    source_id: str
    bboxes: list[SimplifiedBbox]
