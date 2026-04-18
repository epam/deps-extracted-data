from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["CellCoordinates"]


class CellCoordinates:
    column = Guard[int](int, ImmutableCheck())
    row = Guard[int](int, ImmutableCheck())

    def __init__(self, column: int, row: int) -> None:
        self.column = column
        self.row = row

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__) and self.column == other.column and self.row == self.row
        )  # noqa: WPS221
