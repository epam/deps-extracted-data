import pytest

from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import KeyValuePairDescription


def test_key_value_pair_list_field__string_key__string_value(source_bbox_coordinates, string_description):
    field_name = "Key-value pair list"

    kvp_description = KeyValuePairDescription(key_description=string_description, value_description=string_description)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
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

    assert plugin.kvp_list.name == field_name
    assert plugin.kvp_list.description == kvp_description
    assert not plugin.kvp_list.required

    (
        plugin.kvp_list.add_extracted_data()
        .with_element()
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .with_element()
        .with_key("1244233")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("21a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.key_value_pair_list_fields) == 1
    assert len(extracted_data.key_value_pair_list_fields[0].data.elements) == 2


def test_key_value_pair_list_field__string_key__enum_value(
    source_bbox_coordinates, string_description, enum_description
):
    field_name = "Key-value pair list field"

    kvp_description = KeyValuePairDescription(key_description=string_description, value_description=enum_description)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .with_string_key(
            char_type=kvp_description.key_description.char_type,
            char_whitelist=kvp_description.key_description.char_whitelist,
            char_blacklist=kvp_description.key_description.char_blacklist,
            display_char_limit=kvp_description.key_description.display_char_limit,
        )
        .with_enum_value(options=kvp_description.value_description.options)
        .build()
    )

    assert plugin.kvp_list.name == field_name
    assert plugin.kvp_list.description == kvp_description


def test_key_value_pair_field__enum_key__checkbox_value(
    source_bbox_coordinates, enum_description, checkbox_description
):
    field_name = "Key-value pair list field"

    kvp_description = KeyValuePairDescription(key_description=enum_description, value_description=checkbox_description)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .with_enum_key(options=kvp_description.key_description.options)
        .with_checkbox_value()
        .build()
    )

    assert plugin.kvp_list.name == field_name
    assert plugin.kvp_list.description == kvp_description


def test_key_value_pair_list_field__epmty_description():
    field_name = "Key-value pair list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .build()
    )

    assert plugin.kvp_list.name == field_name
    assert plugin.kvp_list.description == KeyValuePairDescription()


def test_key_value_pair_list_field__wrong_key_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", "Key-value pair list field")
        .build()
    )

    with pytest.raises(TypeError):
        (
            plugin.kvp_list.add_extracted_data()
            .with_element()
            .with_key(2)
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.9)
            .with_value("a12")
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.7)
            .build()
        )


def test_key_value_pair_list_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", "Key-value pair list field")
        .build()
    )

    with pytest.raises(TypeError):
        (
            plugin.kvp_list.add_extracted_data()
            .with_element()
            .with_key("4")
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.9)
            .with_value(5)
            .with_coordinates([source_bbox_coordinates])
            .with_confidence(0.7)
            .build()
        )


def test_key_value_pair_list_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", "Key-value pair list field", required=True)
        .build()
    )

    assert plugin.kvp_list.required


def test_key_value_pair_list_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", "Key-value pair list field")
        .as_confidential()
        .build()
    )

    assert plugin.kvp_list.confidential


def test_key_value_pair_list_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", "Key-value pair list field")
        .as_read_only()
        .build()
    )

    assert plugin.kvp_list.read_only


def test_key_value_pair_list_field__with_group_successful(source_bbox_coordinates):
    field_name = "Key-value pair list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_list.add_extracted_data()
        .with_element()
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
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].elements[0] == extracted_data.key_value_pair_list_fields[0].data._elements[0].id()


def test_key_value_pair_list_field__with_group_only_for_one_element_successful(source_bbox_coordinates):
    field_name = "Key-value pair list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_list.add_extracted_data()
        .with_element()
        .with_group(1, "group_name")
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.66)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.55)
        .with_element()
        .with_key("456")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("b13")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].elements[0] == extracted_data.key_value_pair_list_fields[0].data._elements[0].id()


def test_key_value_pair_list_field__one_element_without_group_successful(source_bbox_coordinates):
    field_name = "Key-value pair list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_list.add_extracted_data()
        .with_element()
        .with_group(1, "group_name")
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.66)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.55)
        .with_element()
        .with_key("456")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("b13")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .with_element()
        .with_group(1, "group_name")
        .with_key("789")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.89)
        .with_value("c14")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.44)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "group_name"
    assert len(extracted_data.groups[0].elements) == 2
    assert extracted_data.groups[0].elements[0] == extracted_data.key_value_pair_list_fields[0].data._elements[0].id()
    assert extracted_data.groups[0].elements[1] == extracted_data.key_value_pair_list_fields[0].data._elements[2].id()


def test_key_value_pair_list_field__two_different_groups_successful(source_bbox_coordinates):
    field_name = "Key-value pair list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair_list("kvp_list", field_name)
        .with_string_key()
        .with_string_value()
        .build()
    )

    (
        plugin.kvp_list.add_extracted_data()
        .with_element()
        .with_group(1, "group_name")
        .with_key("123")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.66)
        .with_value("a12")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.55)
        .with_element()
        .with_key("456")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.87)
        .with_value("b13")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.77)
        .with_element()
        .with_group(2, "second_name")
        .with_key("789")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.89)
        .with_value("c14")
        .with_coordinates([source_bbox_coordinates])
        .with_confidence(0.44)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[1].order == 2
    assert extracted_data.groups[1].name == "second_name"
    assert len(extracted_data.groups[0].elements) == 1
    assert len(extracted_data.groups[1].elements) == 1
    assert extracted_data.groups[0].elements[0] == extracted_data.key_value_pair_list_fields[0].data._elements[0].id()
    assert extracted_data.groups[1].elements[0] == extracted_data.key_value_pair_list_fields[0].data._elements[2].id()
