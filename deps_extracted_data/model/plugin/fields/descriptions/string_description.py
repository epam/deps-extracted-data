from typing import Optional

from deps_extracted_data.constants import CharType
from deps_extracted_data.guards import Guard, ImmutableCheck, RangeCheck

from .abstract_description import AbstractDescription

__all__ = ["StringDescription"]


class StringDescription(AbstractDescription):
    char_type = Guard[CharType](CharType, ImmutableCheck())
    char_whitelist = Guard[str](str, ImmutableCheck())
    char_blacklist = Guard[str](str, ImmutableCheck())
    display_char_limit = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))

    def __init__(
        self,
        char_type: Optional[CharType] = None,
        char_whitelist: Optional[str] = None,
        char_blacklist: Optional[str] = None,
        display_char_limit: Optional[int] = None,
    ) -> None:
        if char_type:
            self.char_type = char_type

        if char_blacklist:
            self.char_blacklist = char_blacklist

        if char_whitelist:
            self.char_whitelist = char_whitelist

        if display_char_limit is not None:
            self.display_char_limit = display_char_limit

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, StringDescription)
            and other.char_type == self.char_type
            and other.char_whitelist == self.char_whitelist
            and other.char_blacklist == self.char_blacklist
            and other.display_char_limit == self.display_char_limit
        )
