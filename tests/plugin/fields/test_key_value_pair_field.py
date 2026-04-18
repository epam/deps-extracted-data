import pytest

from deps_extracted_data import CheckboxValue
from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import KeyValuePairDescription


def test_key_value_pair_field__string_key__string_value(source_bbox_coordinates, string_description):
    field_name = "Key-value pair field"

    kvp_description = KeyValuePairDescription(key_description=string_description, value_description=string_description)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name)
        .with_string_key(
            char_type=kvp_description.key_description.char_type,
            char_whitelist=kvp_description.key_description.char_whitelist,
            char_blacklist=kvp_description.key_description.char_blacklist,
            display_char_limit=kvp_description.key_description.display_char_limit,
        )
        .with_string_value(
            char_type=kvp_description.value_description.char_type,
            char_whitelist=kvp_description.value_description.char_whitelist,
            char_blacklist=kvp_description.value_description.char_blacklist,
            display_char_limit=kvp_description.value_description.display_char_limit,
        )
        .build()
    )

    assert plugin.kvp_field.name == field_name
    assert plugin.kvp_field.description == kvp_description
    assert not plugin.kvp_field.required

    (
        plugin.kvp_field.add_extracted_data()
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.key_value_pair_fields) == 1


def test_key_value_pair_field__string_key__enum_value(source_bbox_coordinates, string_description, enum_description):
    field_name = "Key-value pair field"

    kvp_description = KeyValuePairDescription(key_description=string_description, value_description=enum_description)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name)
        .with_string_key(
            char_type=kvp_description.key_description.char_type,
            char_whitelist=kvp_description.key_description.char_whitelist,
            char_blacklist=kvp_description.key_description.char_blacklist,
            display_char_limit=kvp_description.key_description.display_char_limit,
        )
        .with_enum_value(options=kvp_description.value_description.options)
        .build()
    )

    assert plugin.kvp_field.name == field_name
    assert plugin.kvp_field.description == kvp_description

    (
        plugin.kvp_field.add_extracted_data()
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.98)
        .with_value("a")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.98)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.key_value_pair_fields) == 1


def test_key_value_pair_field__enum_key__checkbox_value(
    source_bbox_coordinates, enum_description, checkbox_description
):
    field_name = "Key-value pair field"

    kvp_description = KeyValuePairDescription(key_description=enum_description, value_description=checkbox_description)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name)
        .with_enum_key(options=kvp_description.key_description.options)
        .with_checkbox_value()
        .build()
    )

    assert plugin.kvp_field.name == field_name
    assert plugin.kvp_field.description == kvp_description

    (
        plugin.kvp_field.add_extracted_data()
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.98)
        .with_value(CheckboxValue.CHECKED)
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.98)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.key_value_pair_fields) == 1


def test_key_value_pair_field__epmty_description(source_bbox_coordinates):
    field_name = "Key-value pair field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name)
        .build()
    )

    assert plugin.kvp_field.name == field_name
    assert plugin.kvp_field.description == KeyValuePairDescription()

    (
        plugin.kvp_field.add_extracted_data()
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.9)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.7)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.key_value_pair_fields) == 1


def test_key_value_pair_field__wrong_key_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", "Key-value pair field")
        .build()
    )

    with pytest.raises(TypeError):
        (
            plugin.kvp_field.add_extracted_data()
            .with_key(2)
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.9)
            .with_value("a12")
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.7)
            .build()
        )


def test_key_value_pair_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", "Key-value pair field")
        .build()
    )

    with pytest.raises(TypeError):
        (
            plugin.kvp_field.add_extracted_data()
            .with_key("4")
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.9)
            .with_value(5)
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.7)
            .build()
        )


def test_key_value_pair_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", "Key-value pair field", required=True)
        .build()
    )

    assert plugin.kvp_field.required


def test_key_value_pair_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", "Key-value pair field")
        .as_confidential()
        .build()
    )

    assert plugin.kvp_field.confidential


def test_key_value_pair_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", "Key-value pair field")
        .as_read_only()
        .build()
    )

    assert plugin.kvp_field.read_only


def test_key_value_pair_field__with_group_successful(source_bbox_coordinates):
    field_name = "Key-value pair field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_field.add_extracted_data()
        .with_group(1, "group_name")
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.key_value_pair_fields[0].data.id() == extracted_data.groups[0].elements[0]


def test_key_value_pair_field__with_two_different_group_successful(source_bbox_coordinates):
    field_name_1 = "Key-value pair field"
    field_name_2 = "Key-value pair field_2"
    group_order_1 = 1
    group_order_2 = 2
    group_name_1 = "group_name_1"
    group_name_2 = "group_name_2"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name_1)
        .with_string_key()
        .with_string_value()
        .with_key_value_pair("kvp_field_2", field_name_2)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_field.add_extracted_data()
        .with_group(group_order_1, group_name_1)
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )
    (
        plugin.kvp_field.add_extracted_data()
        .with_group(group_order_2, group_name_2)
        .with_key("456")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("b34")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert extracted_data.key_value_pair_fields[0].data.id() == extracted_data.groups[0].elements[0]
    assert extracted_data.key_value_pair_fields[1].data.id() == extracted_data.groups[1].elements[0]


def test_key_value_pair_field__with_same_group_successful(source_bbox_coordinates):
    field_name_1 = "Key-value pair field"
    field_name_2 = "Key-value pair field_2"
    group_order_1 = 1
    group_name_1 = "group_name_1"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name_1)
        .with_string_key()
        .with_string_value()
        .with_key_value_pair("kvp_field_2", field_name_2)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_field.add_extracted_data()
        .with_group(group_order_1, group_name_1)
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )
    (
        plugin.kvp_field_2.add_extracted_data()
        .with_group(group_order_1, group_name_1)
        .with_key("456")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("b34")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.key_value_pair_fields[0].data.id() == extracted_data.groups[0].elements[0]
    assert extracted_data.key_value_pair_fields[1].data.id() == extracted_data.groups[0].elements[1]


def test_key_value_pair_field__with_group_for_element__error(source_bbox_coordinates):
    field_name_1 = "Key-value pair field"
    field_name_2 = "Key-value pair field_2"
    group_order_1 = 1
    group_name_1 = "group_name_1"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kvp_field", field_name_1)
        .with_string_key()
        .with_string_value()
        .with_key_value_pair("kvp_field_2", field_name_2)
        .with_string_key()
        .with_string_value()
        .build()
    )
    with pytest.raises(AttributeError):
        (
            plugin.kvp_field.add_extracted_data()
            .with_group(group_order_1, group_name_1)
            .with_key("123")
            .with_group(11, "abc")
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.87)
            .with_value("a12")
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.77)
            .build()
        )
