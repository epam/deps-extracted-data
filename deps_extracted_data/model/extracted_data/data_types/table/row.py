from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["TableRow"]


class TableRow:
    y = Guard[float](float, ImmutableCheck())

    def __init__(self, y: float) -> None:
        self.y = y

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.y == other.y
