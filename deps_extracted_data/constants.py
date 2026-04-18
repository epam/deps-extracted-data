from enum import Enum

__all__ = ["CharType", "PluginFieldType"]


class CharType(str, Enum):
    NUMERIC = "numeric"
    ALPHABETIC = "alphabetic"
    ALPHANUMERIC = "alphanumeric"
    BOOLEAN = "boolean"

    def __str__(self):
        return str(self.value)


class PluginFieldType(str, Enum):
    TABLE = "table"
    STRING = "string"
    CHECKMARK = "checkmark"
    LIST = "list"
    DICT = "dict"
    ENUM = "enum"
    DATE = "date"
