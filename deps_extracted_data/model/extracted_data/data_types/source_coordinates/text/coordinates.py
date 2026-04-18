from deps_extracted_data.guards import Guard, ImmutableCheck

from ..source_id import SourceId
from .char_range import CharRange

__all__ = ["SourceTextCoordinates"]


class SourceTextCoordinates:
    source_id = Guard[SourceId](SourceId, ImmutableCheck())
    char_ranges = Guard[list[CharRange]](list, ImmutableCheck())

    def __init__(self, value: str, char_ranges: list[CharRange]) -> None:
        self.source_id = SourceId(value)
        self.char_ranges = char_ranges

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.source_id == other.source_id
            and self.char_ranges == other.char_ranges
        )
