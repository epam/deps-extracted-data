from typing import Optional

from deps_extracted_data import ExtractedField, Table, TableBuilder
from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.guards import Guard, ImmutableCheck

from ..abstract_field import AbstractField
from ..descriptions import TableDescription

__all__ = ["TableField"]


class TableField(AbstractField):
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
        super().__init__(code, name, PluginFieldType.TABLE, required, confidential, read_only)
        self.description = description if description else TableDescription()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, TableField) and super().__eq__(other) and self.description == other.description

    def build(self) -> None:
        self.extracted_data.add_table(self.extracted_field)
        super().build()

    class Builder(TableBuilder):
        def _add_table(self) -> None:
            self._parent.extracted_field = ExtractedField[Table](self._parent.code, self._build_table())
