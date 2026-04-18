from abc import ABC
from typing import Any, Optional, TypeVar

from deps_extracted_data import ExtractedData
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["AbstractField"]

Self = TypeVar("Self", bound="AbstractField")  # noqa: WPS117


class AbstractField(ABC):
    code = Guard[str](str, ImmutableCheck())
    name = Guard[str](str, ImmutableCheck())
    type = Guard[PluginFieldType](PluginFieldType, ImmutableCheck())
    required = Guard[bool](bool, ImmutableCheck())
    confidential = Guard[bool](bool, ImmutableCheck())
    read_only = Guard[bool](bool, ImmutableCheck())

    def __init__(
        self: Self,
        code: str,
        name: str,
        type_: PluginFieldType,
        required: bool = False,
        confidential: bool = False,
        read_only: bool = False,
    ) -> None:
        self.code = code
        self.name = name
        self.type = type_
        self.required = required
        self.confidential = confidential
        self.read_only = read_only

        self.extracted_field = None
        self.extracted_data: ExtractedData = None
        self.not_extracted_fields: set[str] = None

    def __eq__(self: Self, other: object) -> bool:
        return (
            isinstance(other, AbstractField)
            and self.code == other.code
            and self.name == other.name
            and self.type == other.type
            and self.required == other.required
            and self.confidential == other.confidential
            and self.read_only == other.read_only
        )

    def __get__(self: Self, plugin: "Plugin", objtype: Optional[Any] = None) -> Self:  # noqa: F821
        self.extracted_data = plugin.extracted_data
        self.not_extracted_fields = plugin.not_extracted_fields
        return self

    def __set__(self: Self, domain_obj: Any, value: Self) -> None:
        raise RuntimeError("Field cannot be changed")

    def build(self: Self) -> None:
        self.extracted_field = None
        self.not_extracted_fields.discard(self.code)

    def add_extracted_data(self: Self) -> "Self.Builder":
        return self.Builder(parent=self)
