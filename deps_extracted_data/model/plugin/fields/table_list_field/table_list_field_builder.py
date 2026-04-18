from typing import Any, Optional

from deps_extracted_data.constants import CharType

from ..abstract_field import AbstractFieldBuilder
from ..descriptions import StringDescription, TableColumnDescription, TableDescription
from .table_list_field import TableListField

__all__ = ["TableListFieldBuilder"]


class TableListFieldBuilder(AbstractFieldBuilder):
    def __init__(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
        parent: Optional[Any] = None,
    ) -> None:
        super().__init__(code, name, required=required, parent=parent)

        self._description = TableDescription()

    def with_string_column(
        self,
        title: str,
        char_type: Optional[CharType] = None,
        char_whitelist: Optional[str] = None,
        char_blacklist: Optional[str] = None,
        display_char_limit: Optional[int] = None,
    ) -> "TableListFieldBuilder":
        type_description = StringDescription(
            char_type=char_type,
            char_whitelist=char_whitelist,
            char_blacklist=char_blacklist,
            display_char_limit=display_char_limit,
        )
        self._description.column_descriptions.append(
            TableColumnDescription(title=title, type_description=type_description)
        )

        return self

    def build(self) -> TableListField:
        if self._parent:
            self._add_field()
            return self._parent.build()

        return self._build_field()

    def _add_field(self) -> None:
        pass

    def _build_field(self) -> TableListField:
        return TableListField(
            self._code,
            self._name,
            required=self._required,
            confidential=self._confidential,
            read_only=self._read_only,
            description=self._description,
        )
