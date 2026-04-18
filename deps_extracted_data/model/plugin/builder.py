from typing import Any, Optional

from .fields import (
    AbstractField,
    CheckboxFieldBuilder,
    CheckboxListFieldBuilder,
    DateFieldBuilder,
    EnumFieldBuilder,
    EnumListFieldBuilder,
    KeyValuePairFieldBuilder,
    KeyValuePairListFieldBuilder,
    StringFieldBuilder,
    StringListFieldBuilder,
    TableFieldBuilder,
    TableListFieldBuilder,
)
from .plugin import Plugin

__all__ = ["PluginBuilder"]


class PluginBuilder:
    def __init__(self, name: str) -> None:
        self._name = name
        self._engine = ""
        self._language = ""
        self._image_transformations: Optional[list[str]] = None
        self._description: Optional[str] = None

        self._fields: dict[str, AbstractField] = {}

    @classmethod
    def with_name(cls, name: str) -> "PluginBuilder":
        return cls(name)

    def with_engine(self, engine: str) -> "PluginBuilder":
        if not self._engine:
            self._engine = engine

            return self

        raise RuntimeError("Engine cannot be changed.")

    def with_language(self, language: str) -> "PluginBuilder":
        if not self._language:
            self._language = language

            return self

        raise RuntimeError("Language cannot be changed.")

    def with_image_transformations(self, image_transformations: list[str]) -> "PluginBuilder":
        if self._image_transformations is None:
            self._image_transformations = image_transformations

            return self

        raise RuntimeError("Image transformations cannot be changed.")

    def with_description(self, description: str) -> "PluginBuilder":
        if self._description is None:
            self._description = description

            return self

        raise RuntimeError("Description cannot be changed.")

    def with_string(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._StringFieldBuilder":
        return self._StringFieldBuilder(code, name, required=required, parent=self)

    def with_enum(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._EnumFieldBuilder":
        return self._EnumFieldBuilder(code, name, required=required, parent=self)

    def with_key_value_pair(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._KeyValuePairFieldBuilder":
        return self._KeyValuePairFieldBuilder(code, name, required=required, parent=self)

    def with_checkbox(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._CheckboxFieldBuilder":
        return self._CheckboxFieldBuilder(code, name, required=required, parent=self)

    def with_table(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._TableFieldBuilder":
        return self._TableFieldBuilder(code, name, required=required, parent=self)

    def with_date(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._DateFieldBuilder":
        return self._DateFieldBuilder(code, name, required=required, parent=self)

    def with_string_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._StringListFieldBuilder":
        return self._StringListFieldBuilder(code, name, required=required, parent=self)

    def with_checkbox_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._CheckboxListFieldBuilder":
        return self._CheckboxListFieldBuilder(code, name, required=required, parent=self)

    def with_enum_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._EnumListFieldBuilder":
        return self._EnumListFieldBuilder(code, name, required=required, parent=self)

    def with_key_value_pair_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._KeyValuePairListFieldBuilder":
        return self._KeyValuePairListFieldBuilder(code, name, required=required, parent=self)

    def with_table_list(
        self,
        code: str,
        name: str,
        *,
        required: bool = False,
    ) -> "PluginBuilder._TableListFieldBuilder":
        return self._TableListFieldBuilder(code, name, required=required, parent=self)

    def with_fields(self, fields: list[AbstractField]) -> "PluginBuilder":
        for field in fields:
            self._fields[field.code] = field

        return self

    def build(self) -> Any:
        self._check_fields()

        plugin_class = type(  # noqa: WPS317
            self._name,
            (Plugin,),
            self._fields,
        )

        return plugin_class(self._engine, self._language, self._image_transformations, self._description)

    def _check_fields(self) -> None:
        if not self._language:
            raise RuntimeError("Language must be set.")
        if not self._engine:
            raise RuntimeError("Engine must be set.")

    class _KeyValuePairFieldBuilder(KeyValuePairFieldBuilder):
        def _add_field(self) -> None:
            key_value_pair_field = self._build_field()
            self._parent._fields[key_value_pair_field.code] = key_value_pair_field  # noqa: WPS437

    class _StringFieldBuilder(StringFieldBuilder):
        def _add_field(self) -> None:
            string_field = self._build_field()
            self._parent._fields[string_field.code] = string_field

    class _EnumFieldBuilder(EnumFieldBuilder):
        def _add_field(self) -> None:
            enum_field = self._build_field()
            self._parent._fields[enum_field.code] = enum_field

    class _CheckboxFieldBuilder(CheckboxFieldBuilder):
        def _add_field(self) -> None:
            checkbox_field = self._build_field()
            self._parent._fields[checkbox_field.code] = checkbox_field

    class _TableFieldBuilder(TableFieldBuilder):
        def _add_field(self) -> None:
            table_field = self._build_field()
            self._parent._fields[table_field.code] = table_field

    class _DateFieldBuilder(DateFieldBuilder):
        def _add_field(self) -> None:
            date_field = self._build_field()
            self._parent._fields[date_field.code] = date_field

    class _StringListFieldBuilder(StringListFieldBuilder):
        def _add_field(self) -> None:
            string_list_field = self._build_field()
            self._parent._fields[string_list_field.code] = string_list_field

    class _CheckboxListFieldBuilder(CheckboxListFieldBuilder):
        def _add_field(self) -> None:
            checkbox_list_field = self._build_field()
            self._parent._fields[checkbox_list_field.code] = checkbox_list_field

    class _KeyValuePairListFieldBuilder(KeyValuePairListFieldBuilder):
        def _add_field(self) -> None:
            key_value_pair_list_field = self._build_field()
            self._parent._fields[key_value_pair_list_field.code] = key_value_pair_list_field

    class _TableListFieldBuilder(TableListFieldBuilder):
        def _add_field(self) -> None:
            table_list_field = self._build_field()
            self._parent._fields[table_list_field.code] = table_list_field

    class _EnumListFieldBuilder(EnumListFieldBuilder):
        def _add_field(self) -> None:
            enum_list_field = self._build_field()
            self._parent._fields[enum_list_field.code] = enum_list_field
