from deps_extracted_data.guards import Guard, ImmutableCheck, RangeCheck

__all__ = ["TableCellCoordinates"]


class TableCellCoordinates:
    column = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    row = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    column_span = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    row_span = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))

    def __init__(self, column: int, row: int, column_span: int, row_span: int) -> None:
        self.column = column
        self.row = row
        self.column_span = column_span
        self.row_span = row_span

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.column == other.column
            and self.row == other.row
            and self.column_span == other.column_span
            and self.row_span == other.row_span
        )
