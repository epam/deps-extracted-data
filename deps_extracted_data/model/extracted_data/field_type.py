from enum import Enum

__all__ = ["FieldType"]


class FieldType(str, Enum):
    STRING = "string"
    CHECKBOX = "checkbox"
    KEY_VALUE_PAIR = "key_value_pair"
    TABLE = "table"
    STRING_LIST = "string_list"
    CHECKBOX_LIST = "checkbox_list"
    KEY_VALUE_PAIR_LIST = "key_value_pair_list"
    TABLE_LIST = "table_list"
