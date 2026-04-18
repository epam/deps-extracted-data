from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck

from .abstract_description import AbstractDescription

__all__ = ["EnumDescription"]


class EnumDescription(AbstractDescription):
    options = Guard[list[str]](list, ImmutableCheck())

    def __init__(self, options: Optional[list[str]] = None):
        if options:
            self.options = options

    def __eq__(self, other: object) -> bool:
        return isinstance(other, EnumDescription) and sorted(other.options) == sorted(self.options)
