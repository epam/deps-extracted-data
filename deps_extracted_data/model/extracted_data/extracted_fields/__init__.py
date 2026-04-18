# flake8: noqa
# type: ignore

# This relies on each of the submodules having an __all__ variable.
from ..data_types import *
from .extracted_field import *
from .extracted_field_factory import *

__all__ = (
    extracted_field.__all__
    + extracted_field_factory.__all__
    + [
        "String",
        "Checkbox",
        "KeyValuePair_",
        "Table_",
        "StringList",
        "CheckboxList",
        "KeyValuePairList",
        "TableList",
    ]
)


String = ExtractedField[GenericData[str]]
Checkbox = ExtractedField[GenericData[CheckboxValue]]
KeyValuePair_ = ExtractedField[KeyValuePair]
Table_ = ExtractedField[Table]

StringList = ExtractedField[GenericList[GenericData[str]]]
CheckboxList = ExtractedField[GenericList[GenericData[CheckboxValue]]]
KeyValuePairList = ExtractedField[GenericList[KeyValuePair]]
TableList = ExtractedField[GenericList[Table]]
