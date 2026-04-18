from deps_extracted_data.guards import Guard, ImmutableCheck

from .cell_coordinates import CellCoordinates

__all__ = ["CellRange"]


class CellRange:
    begin = Guard[CellCoordinates](CellCoordinates, ImmutableCheck())
    end = Guard[CellCoordinates](CellCoordinates, ImmutableCheck())

    def __init__(self, begin: CellCoordinates) -> None:
        self.begin = begin

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.begin == other.begin and self.end == other.end  # noqa: WPS221

    @classmethod
    def with_end(cls, begin: CellCoordinates, end: CellCoordinates) -> "CellRange":
        cr = cls(begin)
        cr.end = end
        return cr
