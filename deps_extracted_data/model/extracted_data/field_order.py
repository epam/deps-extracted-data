from ...guards import Guard, ImmutableCheck
from .field_type import FieldType

__all__ = ["FieldOrder"]


class FieldOrder:
    type_ = Guard[FieldType](FieldType, ImmutableCheck())
    index = Guard[int](int, ImmutableCheck())

    def __init__(self, type_: FieldType, index: int) -> None:
        self.type_ = type_
        self.index = index

    def __eq__(self, other: object) -> bool:
        return isinstance(other, FieldOrder) and self.type_ == other.type_ and self.index == other.index
