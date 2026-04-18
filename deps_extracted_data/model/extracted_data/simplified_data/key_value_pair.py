from typing import TypedDict

from .generic_data import SimplifiedGenericData

__all__ = ["SimplifiedKeyValue"]


class SimplifiedKeyValue(TypedDict):
    key: SimplifiedGenericData
    value: SimplifiedGenericData
