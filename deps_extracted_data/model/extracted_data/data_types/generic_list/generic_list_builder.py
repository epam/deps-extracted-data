from typing import Any, Generic, Optional

from ..entity_id import EntityId
from ..generic_data import CheckboxValue, Data, GenericDataBuilder
from ..generic_list import ElementType, GenericList
from ..key_value_pair import KeyValuePair, KeyValuePairBuilder
from ..table import Table, TableBuilder

__all__ = ["GenericListBuilder"]


class GenericListBuilder(Generic[ElementType]):  # type: ignore
    def __init__(
        self,
        element_type: type,
        *,
        parent: Optional[Any] = None,
    ) -> None:
        self._parent = parent
        self._element_type = element_type
        self._elements: list[ElementType] = []
        self._aliases: dict[EntityId, str] = {}

    def with_element(self) -> Any:
        if self._element_type == str:
            return self._GenericDataBuilder[str](value_types=(str,), parent=self)  # type: ignore

        elif self._element_type == CheckboxValue:
            return self._GenericDataBuilder[CheckboxValue](value_types=(CheckboxValue,), parent=self)  # type: ignore

        elif self._element_type == KeyValuePair:
            return self._KeyValuePairBuilder(parent=self)

        elif self._element_type == Table:
            return self._TableBuilder(parent=self)

        raise RuntimeError(f"List builder for element type '{self._element_type}' not implemented.")

    def build(self) -> GenericList[ElementType]:
        if self._parent:
            self._add_list()
            return self._parent.build()

        return self._build_list()

    def _add_list(self) -> None:
        pass

    def _build_list(self) -> GenericList[ElementType]:
        return GenericList(elements=self._elements, aliases=self._aliases)

    class _GenericDataBuilder(GenericDataBuilder[Data]):
        def with_element(self) -> "GenericListBuilder._GenericDataBuilder":
            self._add_element_to_parent()
            self._add_group_to_extracted_data(self._id(), self._parent._parent.extracted_data)
            return self._parent.with_element()

        def with_alias(self, value: str) -> "GenericListBuilder._GenericDataBuilder":
            if self._id is None:
                self._with_id()
            self._parent._aliases[self._id] = value
            return self

        def _add_generic_data(self) -> None:
            self._add_element_to_parent()

        def _add_element_to_parent(self) -> None:
            self._parent._elements.append(self._build_generic_data())  # noqa: WPS437

    class _KeyValuePairBuilder(KeyValuePairBuilder):
        def with_element(self) -> "GenericListBuilder._KeyValuePairBuilder":
            self._add_element_to_parent()
            self._add_group_to_extracted_data(self._id(), self._parent._parent.extracted_data)
            return self._parent.with_element()

        def _add_key_value_pair(self) -> None:
            self._add_element_to_parent()

        def _add_element_to_parent(self) -> None:
            self._parent._elements.append(self._build_key_value_pair())  # noqa: WPS437

        class ElementBuilder(KeyValuePairBuilder.ElementBuilder):
            def with_element(self) -> "GenericListBuilder._KeyValuePairBuilder":
                self._add_generic_data()
                return self._parent.with_element()

            def with_alias(self, value: str) -> "GenericListBuilder._KeyValuePairBuilder.ElementBuilder":
                if self._parent._id is None:
                    self._parent._with_id()
                self._parent._parent._aliases[self._parent._id] = value

                return self

    class _TableBuilder(TableBuilder):
        def with_element(self) -> "GenericListBuilder._TableBuilder":
            self._add_element_to_parent()
            self._add_group_to_extracted_data(self._id(), self._parent._parent.extracted_data)
            return self._parent.with_element()

        def with_alias(self, value: str) -> "GenericListBuilder._TableBuilder":
            if self._id is None:
                self._with_id()
            self._parent._aliases[self._id] = value
            return self

        def _add_table(self) -> None:
            self._add_element_to_parent()

        def _add_element_to_parent(self) -> None:
            self._parent._elements.append(self._build_table())  # noqa: WPS437
