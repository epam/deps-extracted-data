from enum import Enum

__all__ = ["ExtractedDataValueType"]


class ExtractedDataValueType(str, Enum):
    STRING = "string"
    BOOL = "bool"
    CHECKBOX = "checkbox"
