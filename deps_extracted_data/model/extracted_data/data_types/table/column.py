from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["TableColumn"]


class TableColumn:
    x = Guard[float](float, ImmutableCheck())

    def __init__(self, x: float) -> None:
        self.x = x

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.x == other.x
