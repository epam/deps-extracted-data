# flake8: noqa
# type: ignore

# This relies on each of the submodules having an __all__ variable.
from typing import Union

from .bbox import *
from .generic_bbox import *
from .source_id import *
from .table import *
from .text import *

__all__ = (
    source_id.__all__
    + bbox.__all__
    + table.__all__
    + text.__all__
    + generic_bbox.__all__
    + ["Coordinates", "TableCoordinates"]
)

Coordinates = Union[
    list[SourceBboxCoordinates],
    list[SourceTableCoordinates],
    list[SourceTextCoordinates],
]

TableCoordinates = Union[
    SourceBboxCoordinates,
    list[SourceTableCoordinates],
]
