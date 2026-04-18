# type: ignore

from typing import Generic, Optional, TypeVar

from deps_extracted_data.guards import Guard, ImmutableCheck

from ..entity_id import EntityId
from ..generic_data import GenericData
from ..key_value_pair import KeyValuePair
from ..table import Table

__all__ = ["GenericList", "ElementType", "MAX_ALIAS_LENGTH", "MIN_ALIAS_LENGTH"]

ElementType = TypeVar("ElementType", GenericData, KeyValuePair, Table)
MIN_ALIAS_LENGTH = 1
MAX_ALIAS_LENGTH = 255


class GenericList(Generic[ElementType]):
    elements = Guard[list[ElementType]](list, ImmutableCheck())
    aliases = Guard[dict[EntityId, str]](dict, ImmutableCheck())

    def __init__(
        self,
        *,
        elements: Optional[list[ElementType]] = None,
        aliases: Optional[dict[EntityId, str]] = None,
    ) -> None:
        self.elements = elements if elements is not None else []
        self.aliases = aliases or {}

        self._element_ids = {el.id for el in self.elements}

        self.validate()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__) and self.elements == other.elements and self.aliases == other.aliases
        )  # noqa: WPS221

    def add_element(self, element: ElementType, alias: Optional[str] = None) -> None:
        if not isinstance(element, ElementType.__constraints__):  # type: ignore
            raise RuntimeError(f"Wrong element type for generic list ({type(element)})")

        self.elements.append(element)
        self._element_ids.add(element.id)
        if alias is not None:
            self.add_alias(element_id=element.id, alias=alias)

    def add_alias(self, element_id: EntityId, alias: str) -> None:
        if self._alias_can_be_added(element_id=element_id, alias=alias):
            self.aliases[element_id] = alias
            return
        raise RuntimeError(f"Alias for element <{element_id}> can't be added.")

    def has_same_type_with(self, other_data: "GenericData") -> bool:
        if not isinstance(other_data, GenericList):
            return False

        if not other_data.elements or not self.elements:
            return True

        return self.elements[0].has_same_type_with(other_data.elements[0])

    def validate(self) -> None:
        self._Validator(self).validate()

    def _alias_can_be_added(self, element_id: EntityId, alias: str) -> bool:
        if element_id in self._element_ids:
            return self._Validator.is_alias_valid(alias)

        return False

    class _Validator:
        def __init__(self, generic_list: "GenericList") -> None:
            self._generic_list = generic_list

        def validate(self) -> None:
            self._validate_aliases()

        @staticmethod
        def is_alias_valid(alias: str) -> bool:
            return MIN_ALIAS_LENGTH <= len(alias) <= MAX_ALIAS_LENGTH

        def _validate_aliases(self) -> None:
            for element_id, alias in self._generic_list.aliases.items():
                if not all((element_id in self._generic_list._element_ids, self.is_alias_valid(alias))):
                    raise RuntimeError(f"Alias for element <{element_id.value}> invalid.")
