from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["TableMeta"]


class TableMeta:
    chunks_total = Guard[int](int, ImmutableCheck())
    rows_total = Guard[int](int, ImmutableCheck())
    list_index = Guard[int](int, ImmutableCheck())

    def __init__(
        self,
        chunks_total: int,
        rows_total: int,
        list_index: Optional[int] = None,
    ) -> None:
        self.chunks_total = chunks_total
        self.rows_total = rows_total
        if list_index is not None:
            self.list_index = list_index

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.chunks_total == other.chunks_total
            and self.rows_total == other.rows_total
            and self.list_index == other.list_index
        )
