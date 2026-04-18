from deps_extracted_data.guards import Guard, ImmutableCheck

from ..source_id import SourceId
from .cell_range import CellRange

__all__ = ["SourceTableCoordinates"]


class SourceTableCoordinates:
    source_id = Guard[SourceId](SourceId, ImmutableCheck())
    cell_ranges = Guard[list[CellRange]](list, ImmutableCheck())

    def __init__(self, value: str, cell_ranges: list[CellRange]) -> None:
        self.source_id = SourceId(value)
        self.cell_ranges = cell_ranges

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.source_id == other.source_id
            and self.cell_ranges == other.cell_ranges
        )
