# type: ignore

import logging
from contextlib import suppress
from functools import cached_property
from typing import Any, Callable, Optional, TypeVar

from ...guards import Guard, ImmutableCheck
from .. import ExtractedFieldCorrected
from .data_types import *
from .extracted_fields import *
from .field_order import FieldOrder
from .field_type import FieldType
from .group import Group
from .simplified_data import SimplifiedDataFactory

__all__ = ["ExtractedData"]

T = TypeVar("T")


class ExtractedData:
    document_id = Guard[int](int, ImmutableCheck())

    string_fields = Guard[list[String]](list, ImmutableCheck())
    checkbox_fields = Guard[list[Checkbox]](list, ImmutableCheck())
    key_value_pair_fields = Guard[list[KeyValuePair_]](list, ImmutableCheck())
    table_fields = Guard[list[Table_]](list, ImmutableCheck())

    string_list_fields = Guard[list[StringList]](list, ImmutableCheck())
    checkbox_list_fields = Guard[list[CheckboxList]](list, ImmutableCheck())
    key_value_pair_list_fields = Guard[list[KeyValuePairList]](list, ImmutableCheck())
    table_list_fields = Guard[list[TableList]](list, ImmutableCheck())

    def __init__(
        self,
        document_id: Optional[int] = None,
        *,
        string_fields: Optional[list[String]] = None,
        checkbox_fields: Optional[list[Checkbox]] = None,
        key_value_pair_fields: Optional[list[KeyValuePair_]] = None,
        table_fields: Optional[list[Table_]] = None,
        string_list_fields: Optional[list[StringList]] = None,
        checkbox_list_fields: Optional[list[CheckboxList]] = None,
        key_value_pair_list_fields: Optional[list[KeyValuePairList]] = None,
        table_list_fields: Optional[list[TableList]] = None,
        events: Optional[list[T]] = None,
    ) -> None:
        if document_id is not None:
            self.document_id = document_id

        self.string_fields = string_fields if string_fields is not None else []
        self.checkbox_fields = checkbox_fields if checkbox_fields is not None else []
        self.key_value_pair_fields = key_value_pair_fields if key_value_pair_fields is not None else []
        self.table_fields = table_fields if table_fields is not None else []

        self.string_list_fields = string_list_fields if string_list_fields is not None else []
        self.checkbox_list_fields = checkbox_list_fields if checkbox_list_fields is not None else []
        self.key_value_pair_list_fields = key_value_pair_list_fields if key_value_pair_list_fields is not None else []
        self.table_list_fields = table_list_fields if table_list_fields is not None else []

        self._order: list[FieldOrder] = []

        self._mapping = {
            FieldType.STRING: self.string_fields,
            FieldType.CHECKBOX: self.checkbox_fields,
            FieldType.KEY_VALUE_PAIR: self.key_value_pair_fields,
            FieldType.TABLE: self.table_fields,
            FieldType.STRING_LIST: self.string_list_fields,
            FieldType.CHECKBOX_LIST: self.checkbox_list_fields,
            FieldType.KEY_VALUE_PAIR_LIST: self.key_value_pair_list_fields,
            FieldType.TABLE_LIST: self.table_list_fields,
        }
        self._group_map = {}

        self._events = events if events is not None else []

        self._logger = logging.getLogger(self.__class__.__name__)

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__) and self.document_id == other.document_id and self._compare_fields(other)
        )

    def __str__(self) -> str:
        return (
            "Extracted Data with:\n"  # noqa: WPS 221
            f"Document ID: {self.document_id}\n"
            f"{len(self.string_fields)} String Fields\n"
            f"{len(self.checkbox_fields)} Checkbox Fields\n"
            f"{len(self.key_value_pair_fields)} Key Value Pair Fields\n"
            f"{len(self.table_fields)} Table Fields\n"
            f"{len(self.string_list_fields)} String List Fields\n"
            f"{len(self.checkbox_list_fields)} Checkbox List Fields\n"
            f"{len(self.key_value_pair_list_fields)} Key Value Pair List Fields\n"
            f"{len(self.table_list_fields)} Table List Fields\n"
        )

    @property
    def events(self) -> list[T]:
        return self._events

    @property
    def fields(self) -> list[ExtractedField]:
        return [self._mapping[field_order.type_][field_order.index] for field_order in self._order]

    @property
    def groups(self):
        return [self._group_map[order] for order in self._group_map]

    def has_field(self, field_code: str) -> bool:
        return bool(self._hash_map.get(field_code, None))

    def get(self, field_code: str) -> Optional[ExtractedField]:
        return self._hash_map.get(field_code, None)

    def attach_document_id(self, document_id: int) -> None:
        self.document_id = document_id

    def add_string(self, string: String) -> None:
        self._add_field(FieldType.STRING, string)

    def add_checkbox(self, checkbox: Checkbox) -> None:
        self._add_field(FieldType.CHECKBOX, checkbox)

    def add_key_value_pair(self, key_value_pair: KeyValuePair_) -> None:
        self._add_field(FieldType.KEY_VALUE_PAIR, key_value_pair)

    def add_table(self, table: Table_) -> None:
        self._add_field(FieldType.TABLE, table)

    def add_string_list(self, string_list: StringList) -> None:
        self._add_field(FieldType.STRING_LIST, string_list)

    def add_checkbox_list(self, checkbox_list: CheckboxList) -> None:
        self._add_field(FieldType.CHECKBOX_LIST, checkbox_list)

    def add_key_value_pair_list(self, key_value_pair_list: KeyValuePairList) -> None:
        self._add_field(FieldType.KEY_VALUE_PAIR_LIST, key_value_pair_list)

    def add_table_list(self, table_list: TableList) -> None:
        self._add_field(FieldType.TABLE_LIST, table_list)

    def add_extracted_field(self, extracted_field: ExtractedField) -> None:
        if method := self._method_mapper.map(extracted_field):
            method(extracted_field)

    def add_extracted_fields(self, extracted_fields: list[ExtractedField]) -> None:
        for efield in extracted_fields:
            self.add_extracted_field(efield)

    def save_extracted_field(self, new_field: ExtractedField) -> None:
        if not self.has_field(new_field.field_code):
            self.add_extracted_field(new_field)
            return

        old_field = self.get(new_field.field_code)
        if old_field == new_field:
            return
        self._replace_field_with(old_field=old_field, new_field=new_field)

    def add_group(self, group: Group) -> None:
        if (existing_group := self._group_map.get(group.order)) is not None:
            if existing_group.name != group.name:
                raise RuntimeError("Group with same id but different names mustn't be added to extracted-data.")
            existing_group.merge_elements(group.elements)
            return
        self._group_map[group.order] = group

    def add_groups(self, groups: list[Group]) -> None:
        for group in groups:
            self.add_group(group)

    def delete_fields_by_code(self, field_codes: list[str]) -> None:
        for field_code in field_codes:
            field = None
            order = next(
                (
                    order
                    for order in self._order
                    if (field := self._mapping[order.type_][order.index]).field_code == field_code
                ),
                None,
            )

            if order and field:
                self._remove_field_from_order(order)
                self._remove_field_from_field_type_list(field_code, order)
                self._remove_field_from_groups(field)

    def replace_fields_with(self, extracted_fields: list[ExtractedField]):
        if self.fields:
            fields_to_delete = [
                field_code
                for field_code in self._hash_map
                if field_code not in {field.field_code for field in extracted_fields}
            ]
        else:
            fields_to_delete = []
        self.delete_fields_by_code(fields_to_delete)

        for field in extracted_fields:
            self.save_extracted_field(field)

    def update_field_aliases(self, field_code: str, aliases: dict[EntityId, str]) -> None:
        if (field := self.get(field_code)) and isinstance(field.data, GenericList):
            for element_id, alias in aliases.items():
                field.data.add_alias(element_id=element_id, alias=alias)
        else:
            raise RuntimeError(f"Aliases can't be updated for field <{field_code}>.")

    def _remove_field_from_order(self, field_order: FieldOrder):
        field_index = self._order.index(field_order)
        self._order.remove(field_order)

        for i, order in enumerate(self._order[field_index:], start=field_index):
            if order.type_ == field_order.type_:
                self._order[i] = FieldOrder(order.type_, order.index - 1)

    def _remove_field_from_field_type_list(self, field_code: str, order: FieldOrder):
        type_list = self._mapping[order.type_]
        element_to_remove = next(filter(lambda field: field.field_code == field_code, type_list))
        type_list.remove(element_to_remove)

    def _remove_field_from_groups(self, extracted_field: ExtractedField):
        elements = self._get_extracted_field_elements(extracted_field)
        for group in self.groups:  # noqa: WPS426
            elements_in_group = list(filter(lambda elem: elem in group.elements, elements))
            group.delete_elements(elements_in_group)

    def _get_extracted_field_elements(self, extracted_field: ExtractedField) -> list[str]:
        extracted_field_type = type(extracted_field.data)
        if extracted_field_type is GenericList:
            elements = [elem.id for elem in extracted_field.data.elements] if extracted_field.data.elements else []
        else:
            elements = [extracted_field.data.id]

        return elements

    def validate(self) -> None:
        self.validator(self).validate()

    @cached_property
    def _method_mapper(self):
        return self.ExtractedFieldMapper(self)

    def _compare_fields(self, other: "ExtractedData") -> bool:
        if len(self.fields) != len(other.fields):
            return False

        first_fields_list = sorted(self.fields, key=lambda field: field.field_code)
        second_fields_list = sorted(other.fields, key=lambda field: field.field_code)
        for first_field, second_field in zip(first_fields_list, second_fields_list):
            if first_field != second_field:
                return False
        return True

    def _replace_field_with(self, old_field: ExtractedField, new_field: ExtractedField):
        if not old_field.data.has_same_type_with(new_field.data):
            raise ValueError(
                f"Different data types for {old_field.data.__class__.__name__} and {new_field.data.__class__.__name__}"
            )
        for sequence in self._mapping.values():
            with suppress(ValueError):
                index = sequence.index(old_field)
                sequence[index] = new_field
                if self._get_extracted_field_elements(old_field) != self._get_extracted_field_elements(new_field):
                    self._remove_field_from_groups(old_field)
                self.events.append(
                    ExtractedFieldCorrected(
                        document_id=self.document_id,
                        field_code=old_field.field_code,
                        old_value=SimplifiedDataFactory().simplify(old_field.data),
                        new_value=SimplifiedDataFactory().simplify(new_field.data),
                    )
                )
                return
        raise RuntimeError("Can't find the old field in any sequence presented")

    def _add_field(self, field_type: FieldType, field: ExtractedField):
        type_list = self._mapping.get(field_type)
        order = FieldOrder(field_type, len(type_list))
        self._mapping[field_type].append(field)
        self._order.append(order)

    @property
    def _hash_map(self):
        return {field.field_code: field for fields in self._mapping.values() for field in fields}

    class ExtractedFieldMapper:
        def __init__(self, extracted_data: "ExtractedData") -> None:
            self.extracted_data = extracted_data
            self.method_mappper = {
                CheckboxValue: self.extracted_data.add_checkbox,
                str: self.extracted_data.add_string,
                KeyValuePair: self.extracted_data.add_key_value_pair,
                Table: self.extracted_data.add_table,
                GenericList: {
                    CheckboxValue: self.extracted_data.add_checkbox_list,
                    str: self.extracted_data.add_string_list,
                    KeyValuePair: self.extracted_data.add_key_value_pair_list,
                    Table: self.extracted_data.add_table_list,
                },
            }

        def map(self, efield: ExtractedField) -> Optional[Callable]:
            efield_type = type(efield.data)
            if efield_type is GenericList:
                if efield.data.elements:
                    element_type = type(efield.data.elements[0])
                    return (
                        self.method_mappper[element_type]
                        if element_type is not GenericData
                        else self.method_mappper[GenericList][type(efield.data.elements[0].value)]
                    )
                return None
            return (
                self.method_mappper[efield_type]
                if efield_type is not GenericData
                else self.method_mappper[type(efield.data.value)]
            )

    class validator:  # noqa: N801
        def __init__(self, extracted_data: "ExtractedData") -> None:
            self._extracted_data = extracted_data

        def validate(self) -> None:
            self._check_string_fields()
            self._check_checkbox_fields()
            self._check_key_value_pair_fields()
            self._check_table_fields()
            self._check_string_list_fields()
            self._check_checkbox_list_fields()
            self._check_key_value_pair_list_fields()
            self._check_table_list_fields()

        def _check_string_fields(self) -> None:
            for string_field in self._extracted_data.string_fields:
                if not self._is_string(string_field.data):
                    raise RuntimeError("String fields should contain strings")

        def _is_string(self, string: Any) -> bool:
            return isinstance(string, GenericData) and isinstance(string.value, str)

        def _check_checkbox_fields(self) -> None:
            for checkbox_field in self._extracted_data.checkbox_fields:
                if not self._is_checkbox(checkbox_field.data):
                    raise RuntimeError("Checkbox fields should contain checkboxes")

        def _is_checkbox(self, checkbox: Any) -> bool:
            return isinstance(checkbox, GenericData) and isinstance(checkbox.value, bool)

        def _check_key_value_pair_fields(self) -> None:
            for key_value_pair_field in self._extracted_data.key_value_pair_fields:
                if not self._is_key_value_pair(key_value_pair_field.data):
                    raise RuntimeError("Key value pair fields should contain Key value pairs")

        def _is_key_value_pair(self, key_value_pair: Any) -> bool:
            return isinstance(key_value_pair, KeyValuePair)

        def _check_table_fields(self) -> None:
            for table_field in self._extracted_data.table_fields:
                if not self._is_table(table_field.data):
                    raise RuntimeError("Table fields should contain tables")

        def _is_table(self, table: Any) -> bool:
            return isinstance(table, Table)

        def _check_string_list_fields(self) -> None:
            for string_list_field in self._extracted_data.string_list_fields:
                self._check_list(string_list_field.data)

                for string in string_list_field.data.elements:
                    if not self._is_string(string):
                        raise RuntimeError("String List elements should be strings")  # noqa: WPS220

        def _check_list(self, list_field_data: Any) -> None:
            if not isinstance(list_field_data, GenericList):
                raise RuntimeError("List fields should contain lists")

        def _check_checkbox_list_fields(self) -> None:
            for checkbox_list_field in self._extracted_data.checkbox_list_fields:
                self._check_list(checkbox_list_field.data)

                for checkbox in checkbox_list_field.data.elements:
                    if not self._is_checkbox(checkbox):
                        raise RuntimeError("Checkbox List elements should be checkboxes")  # noqa: WPS220

        def _check_key_value_pair_list_fields(self) -> None:
            for key_value_pair_list_field in self._extracted_data.key_value_pair_list_fields:  # noqa: WPS352
                self._check_list(key_value_pair_list_field.data)

                for key_value_pair in key_value_pair_list_field.data.elements:
                    if not self._is_key_value_pair(key_value_pair):
                        raise RuntimeError("Key value pair List elements should be key value pairs")  # noqa: WPS220

        def _check_table_list_fields(self) -> None:
            for table_list_field in self._extracted_data.table_list_fields:
                self._check_list(table_list_field.data)

                for table in table_list_field.data.elements:
                    if not self._is_table(table):
                        raise RuntimeError("Table List elements should be tables")  # noqa: WPS220
