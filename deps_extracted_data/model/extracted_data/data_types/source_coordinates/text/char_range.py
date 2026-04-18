from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["CharRange"]


class CharRange:
    begin = Guard[int](int, ImmutableCheck())
    end = Guard[int](int, ImmutableCheck())

    def __init__(self, begin: int, end: int) -> None:
        self.begin = begin
        self.end = end

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.begin == other.begin and self.end == other.end  # noqa: WPS221
