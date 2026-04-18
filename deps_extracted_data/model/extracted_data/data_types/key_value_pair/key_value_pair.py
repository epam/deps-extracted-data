# type: ignore


from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck

from ..entity_id import EntityId
from ..generic_data import *

__all__ = ["KeyValuePair"]


class KeyValuePair:
    id = Guard[EntityId](EntityId, ImmutableCheck())
    key = Guard[GenericData](GenericData, ImmutableCheck())
    value = Guard[GenericData](GenericData, ImmutableCheck())

    def __init__(
        self,
        key: GenericData,
        value: GenericData,
        id_: Optional[EntityId] = None,
    ) -> None:
        self.id = id_ or EntityId()
        self.key = key
        self.value = value

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.id == other.id
            and self.key == other.key
            and self.value == other.value
        )

    def has_same_type_with(self, other_data: "GenericData") -> bool:
        if not isinstance(other_data, KeyValuePair):
            return False
        return self.key.has_same_type_with(other_data.key) and self.value.has_same_type_with(other_data.value)
