from typing import Any, Optional

from deps_extracted_data import ExtractedField, GenericList, GenericListBuilder, Table
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import TableDescription

__all__ = ["TableListField"]


class TableListField(AbstractField):
    description = Guard[TableDescription](TableDescription, ImmutableCheck())

    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        confidential: bool = False,
        read_only: bool = False,
        description: Optional[TableDescription] = None,
    ) -> None:
        super().__init__(code, name, PluginFieldType.LIST, required, confidential, read_only)

        self.description = description if description else TableDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, TableListField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_table_list(self.extracted_field)
        super().build()

    class Builder(GenericListBuilder[Table]):
        def __init__(self, *, parent: Optional[Any] = None) -> None:
            super().__init__(element_type=Table, parent=parent)

        def _add_list(self) -> None:
            self._parent.extracted_field = ExtractedField[GenericList[Table]](self._parent.code, self._build_list())
