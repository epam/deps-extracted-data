from deps_extracted_data.guards import Guard, ImmutableCheck

__all__ = ["SourceId"]


class SourceId:
    value = Guard[str](str, ImmutableCheck())

    def __init__(self, value: str) -> None:
        self.value = value

    def __eq__(self, other: object) -> bool:
        return isinstance(other, SourceId) and self.value == other.value
