from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck, RangeCheck

from .abstract_description import AbstractDescription

__all__ = ["DateDescription"]


class DateDescription(AbstractDescription):
    format = Guard[str](str, ImmutableCheck())
    display_char_limit = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))

    def __init__(self, format: str = "%m/%d/%Y", display_char_limit: Optional[int] = None) -> None:
        self.format = format

        if display_char_limit is not None:
            self.display_char_limit = display_char_limit

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, DateDescription)
            and self.format == other.format
            and self.display_char_limit == other.display_char_limit
        )
