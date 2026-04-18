from copy import deepcopy
from random import uniform
from uuid import uuid4

import pytest

from deps_extracted_data import ExtractedFieldCorrected
from deps_extracted_data.model.extracted_data import FieldType, Group
from deps_extracted_data.model.extracted_data.simplified_data import (
    SimplifiedDataFactory,
)

FIELD_FIXTURE_AND_ADD_METHOD = (
    ("extracted_string", "add_string"),
    ("extracted_checkbox", "add_checkbox"),
    ("extracted_key_value_pair", "add_key_value_pair"),
    ("extracted_table", "add_table"),
    ("extracted_string_list", "add_string_list"),
    ("extracted_checkbox_list", "add_checkbox_list"),
    ("extracted_key_value_pair_list", "add_key_value_pair_list"),
    ("extracted_table_list", "add_table_list"),
)


@pytest.fixture
def extracted_strings(ef_factory, source_bbox_coordinates):
    return [
        ef_factory.create_string(uuid4().hex, uuid4().hex, [source_bbox_coordinates], uniform(0.1, 0.9))
        for _ in range(3)
    ]


def test_string(extracted_string, test_extracted_data):
    test_extracted_data.add_string(extracted_string)

    assert extracted_string in test_extracted_data.string_fields
    assert extracted_string in test_extracted_data.fields


def test_checkbox(extracted_checkbox, test_extracted_data):
    test_extracted_data.add_checkbox(extracted_checkbox)

    assert extracted_checkbox in test_extracted_data.checkbox_fields
    assert extracted_checkbox in test_extracted_data.fields


def test_key_value_pair(extracted_key_value_pair, test_extracted_data):
    test_extracted_data.add_key_value_pair(extracted_key_value_pair)

    assert extracted_key_value_pair in test_extracted_data.key_value_pair_fields
    assert extracted_key_value_pair in test_extracted_data.fields


def test_table(extracted_table, test_extracted_data):
    test_extracted_data.add_table(extracted_table)

    assert extracted_table in test_extracted_data.table_fields
    assert extracted_table in test_extracted_data.fields


def test_string_list(extracted_string_list, test_extracted_data):
    test_extracted_data.add_string_list(extracted_string_list)

    assert extracted_string_list in test_extracted_data.string_list_fields
    assert extracted_string_list in test_extracted_data.fields


def test_checkbox_list(extracted_checkbox_list, test_extracted_data):
    test_extracted_data.add_checkbox_list(extracted_checkbox_list)

    assert extracted_checkbox_list in test_extracted_data.checkbox_list_fields
    assert extracted_checkbox_list in test_extracted_data.fields


def test_key_value_pair_list(extracted_key_value_pair_list, test_extracted_data):
    test_extracted_data.add_key_value_pair_list(extracted_key_value_pair_list)

    assert extracted_key_value_pair_list in test_extracted_data.key_value_pair_list_fields
    assert extracted_key_value_pair_list in test_extracted_data.fields


def test_table_list(extracted_table_list, test_extracted_data):
    test_extracted_data.add_table_list(extracted_table_list)

    assert extracted_table_list in test_extracted_data.table_list_fields
    assert extracted_table_list in test_extracted_data.fields


def test_field_order(
    extracted_string,
    extracted_checkbox,
    extracted_key_value_pair,
    extracted_table,
    test_extracted_data,
):
    test_extracted_data.add_string(extracted_string)
    test_extracted_data.add_string(extracted_table)
    test_extracted_data.add_string(extracted_key_value_pair)
    test_extracted_data.add_string(extracted_checkbox)

    test_output = test_extracted_data.fields

    assert extracted_string == test_output[0]
    assert extracted_table == test_output[1]
    assert extracted_key_value_pair == test_output[2]
    assert extracted_checkbox == test_output[3]


@pytest.mark.parametrize(
    "field,method_name",
    FIELD_FIXTURE_AND_ADD_METHOD,
)
def test_get_field(test_extracted_data, field, method_name, request):
    field = request.getfixturevalue(field)

    assert test_extracted_data.get(field.field_code) is None, "Field expected to be not saved yet"

    method = getattr(test_extracted_data, method_name)
    method(field)

    assert test_extracted_data.get(field.field_code) == field


@pytest.mark.parametrize(
    "field_type,method_name",
    FIELD_FIXTURE_AND_ADD_METHOD,
)
def test_update_field__field_updated(test_extracted_data, field_type, method_name, request):
    mapper = {
        "extracted_string": test_extracted_data.string_fields,
        "extracted_checkbox": test_extracted_data.checkbox_fields,
        "extracted_key_value_pair": test_extracted_data.key_value_pair_fields,
        "extracted_table": test_extracted_data.table_fields,
        "extracted_string_list": test_extracted_data.string_list_fields,
        "extracted_checkbox_list": test_extracted_data.checkbox_list_fields,
        "extracted_key_value_pair_list": test_extracted_data.key_value_pair_list_fields,
        "extracted_table_list": test_extracted_data.table_list_fields,
    }
    field = request.getfixturevalue(field_type)
    method = getattr(test_extracted_data, method_name)
    method(field)

    assert field in mapper[field_type]

    field2 = request.getfixturevalue(f"{field_type}_factory")(field_code=field.field_code)
    assert field2 != field
    test_extracted_data.events.clear()
    test_extracted_data.save_extracted_field(new_field=field2)
    assert field2 in mapper[field_type]
    assert field not in mapper[field_type]
    assert test_extracted_data.events == [
        ExtractedFieldCorrected(
            document_id=test_extracted_data.document_id,
            field_code=field2.field_code,
            old_value=SimplifiedDataFactory().simplify(field.data),
            new_value=SimplifiedDataFactory().simplify(field2.data),
        )
    ]


@pytest.mark.parametrize(
    "field_type,method_name",
    FIELD_FIXTURE_AND_ADD_METHOD,
)
def test_update_field__same_field__field_is_not_updated(test_extracted_data, field_type, method_name, request):
    mapper = {
        "extracted_string": test_extracted_data.string_fields,
        "extracted_checkbox": test_extracted_data.checkbox_fields,
        "extracted_key_value_pair": test_extracted_data.key_value_pair_fields,
        "extracted_table": test_extracted_data.table_fields,
        "extracted_string_list": test_extracted_data.string_list_fields,
        "extracted_checkbox_list": test_extracted_data.checkbox_list_fields,
        "extracted_key_value_pair_list": test_extracted_data.key_value_pair_list_fields,
        "extracted_table_list": test_extracted_data.table_list_fields,
    }
    field = request.getfixturevalue(field_type)
    method = getattr(test_extracted_data, method_name)
    method(field)

    assert field in mapper[field_type]

    field2 = deepcopy(field)
    assert field == field2 and field2 == field
    test_extracted_data.events.clear()
    test_extracted_data.save_extracted_field(new_field=field2)
    assert field2 in mapper[field_type]
    assert test_extracted_data.events == []


@pytest.mark.parametrize(
    "field_type,method_name",
    FIELD_FIXTURE_AND_ADD_METHOD,
)
def test_update_field__wrong_field_type__field_not_updated(test_extracted_data, field_type, method_name, request):
    mapper = {
        "extracted_string": test_extracted_data.string_fields,
        "extracted_checkbox": test_extracted_data.checkbox_fields,
        "extracted_key_value_pair": test_extracted_data.key_value_pair_fields,
        "extracted_table": test_extracted_data.table_fields,
        "extracted_string_list": test_extracted_data.string_list_fields,
        "extracted_checkbox_list": test_extracted_data.checkbox_list_fields,
        "extracted_key_value_pair_list": test_extracted_data.key_value_pair_list_fields,
        "extracted_table_list": test_extracted_data.table_list_fields,
    }
    field = request.getfixturevalue(field_type)
    method = getattr(test_extracted_data, method_name)
    method(field)
    assert field in mapper[field_type]

    for wrong_field_type in mapper:
        if wrong_field_type == field_type:
            continue
        field2 = request.getfixturevalue(f"{wrong_field_type}_factory")(field_code=field.field_code)
        assert field2 != field

        with pytest.raises(ValueError):
            test_extracted_data.save_extracted_field(new_field=field2)
            assert False, f"Failed with {field_type = } and {wrong_field_type = }"


def test_delete_fields_by_code__fields_deleted_from_field_type_list(
    test_extracted_data, extracted_strings, extracted_string_list
):
    test_extracted_data.add_extracted_fields(extracted_strings)
    test_extracted_data.delete_fields_by_code([extracted_strings[0].field_code, extracted_string_list.field_code])

    assert len(test_extracted_data.string_fields) == 2
    assert len(test_extracted_data.string_list_fields) == 0


def test_delete_fields_by_code__fields_deleted__fields_order_changed(
    test_extracted_data, extracted_strings, extracted_table
):
    expected_new_order = [(FieldType.STRING, 0), (FieldType.TABLE, 0), (FieldType.STRING, 1)]

    test_extracted_data.add_string(extracted_strings[0])
    test_extracted_data.add_table(extracted_table)
    test_extracted_data.add_string(extracted_strings[1])
    test_extracted_data.add_string(extracted_strings[2])

    test_extracted_data.delete_fields_by_code([extracted_strings[1].field_code])

    assert [(order.type_, order.index) for order in test_extracted_data._order] == expected_new_order


def test_delete_first_and_last_fields_by_code__fields_deleted__fields_order_changed(
    test_extracted_data, extracted_strings
):
    expected_new_order = [(FieldType.STRING, 0)]

    test_extracted_data.add_string(extracted_strings[0])
    test_extracted_data.add_string(extracted_strings[1])
    test_extracted_data.add_string(extracted_strings[2])

    test_extracted_data.delete_fields_by_code([extracted_strings[0].field_code, extracted_strings[2].field_code])

    assert [(order.type_, order.index) for order in test_extracted_data._order] == expected_new_order


def test_delete_fields_by_code__string_field__deleted_from_group(test_extracted_data, extracted_strings):
    test_extracted_data.add_extracted_fields(extracted_strings)
    group = Group(order=1, name="group_name")
    group.add_element(extracted_strings[0].data.id)
    test_extracted_data.add_group(group)

    test_extracted_data.delete_fields_by_code([extracted_strings[0].field_code])

    assert not extracted_strings[0].data.id in test_extracted_data.groups[0].elements


def test_delete_fields_by_code__string_list_field__element_deleted_from_group(
    test_extracted_data, extracted_string_list
):
    test_extracted_data.add_extracted_fields([extracted_string_list])
    group = Group(order=1, name="group_name")
    group.add_element(extracted_string_list.data.elements[0].id)
    test_extracted_data.add_group(group)

    test_extracted_data.delete_fields_by_code([extracted_string_list.field_code])

    assert not extracted_string_list.data.elements[0].id in test_extracted_data.groups[0].elements


@pytest.mark.parametrize(
    "field_type,method_name",
    FIELD_FIXTURE_AND_ADD_METHOD,
)
def test_replace_fields_with__existing_field__fields_replaced(test_extracted_data, field_type, method_name, request):
    mapper = {
        "extracted_string": test_extracted_data.string_fields,
        "extracted_checkbox": test_extracted_data.checkbox_fields,
        "extracted_key_value_pair": test_extracted_data.key_value_pair_fields,
        "extracted_table": test_extracted_data.table_fields,
        "extracted_string_list": test_extracted_data.string_list_fields,
        "extracted_checkbox_list": test_extracted_data.checkbox_list_fields,
        "extracted_key_value_pair_list": test_extracted_data.key_value_pair_list_fields,
        "extracted_table_list": test_extracted_data.table_list_fields,
    }
    field = request.getfixturevalue(field_type)
    method = getattr(test_extracted_data, method_name)
    method(field)
    assert field in mapper[field_type]
    test_extracted_data.replace_fields_with([field])
    assert test_extracted_data.fields == [field]


@pytest.mark.parametrize(
    "field_type,method_name",
    FIELD_FIXTURE_AND_ADD_METHOD,
)
def test_replace_fields_with__new_field__fields_replaced(test_extracted_data, field_type, method_name, request):
    field = request.getfixturevalue(field_type)
    test_extracted_data.replace_fields_with([field])
    assert test_extracted_data.fields == [field]


@pytest.mark.parametrize(
    "edata_method, edata_field, field_factory",
    [
        ("add_string_list", "string_list_fields", "extracted_string_list_factory"),
        (
            "add_key_value_pair_list",
            "key_value_pair_list_fields",
            "extracted_key_value_pair_list_factory",
        ),
        ("add_table_list", "table_list_fields", "extracted_table_list_factory"),
        (
            "add_checkbox_list",
            "checkbox_list_fields",
            "extracted_checkbox_list_factory",
        ),
    ],
)
def test_edata_adding_list_of_items_with_aliases__ok(
    edata_method, edata_field, field_factory, request, test_extracted_data
):
    efield = request.getfixturevalue(field_factory)(with_aliases=True)
    getattr(test_extracted_data, edata_method)(efield)
    field = getattr(test_extracted_data, edata_field)
    for f in field:
        for el in f.data.elements:
            assert el.id in f.data.aliases


def test_edata__update_aliases__ok(test_extracted_data, extracted_string_list_factory):
    test_extracted_data.add_string_list(extracted_string_list_factory(with_aliases=True))
    element_id = test_extracted_data.string_list_fields[-1].data.elements[-1].id

    updated_value = "Updated alias"
    updated_alias = {element_id: updated_value}

    test_extracted_data.update_field_aliases(
        field_code=test_extracted_data.string_list_fields[-1].field_code, aliases=updated_alias
    )

    assert test_extracted_data.string_list_fields[-1].data.aliases[element_id] == updated_value


def test_edata__update_aliases__invalid_field_code__error(test_extracted_data, extracted_string_list_factory):
    test_extracted_data.add_string_list(extracted_string_list_factory(with_aliases=True))
    element_id = test_extracted_data.string_list_fields[-1].data.elements[-1].id

    updated_value = "Updated alias"
    updated_alias = {element_id: updated_value}

    with pytest.raises(RuntimeError):
        test_extracted_data.update_field_aliases(field_code="fake_field_code", aliases=updated_alias)


def test_edata__update_aliases__field_is_not_list__error(test_extracted_data, extracted_string_factory):
    test_extracted_data.add_string(extracted_string_factory())
    element_id = test_extracted_data.string_fields[-1].data.id

    updated_value = "Updated alias"
    updated_alias = {element_id: updated_value}

    with pytest.raises(RuntimeError):
        test_extracted_data.update_field_aliases(
            field_code=test_extracted_data.string_fields[-1].field_code, aliases=updated_alias
        )
