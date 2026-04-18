import pytest

from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import StringDescription


def test_string_field(source_bbox_coordinates, string_description):
    field_name = "String field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", field_name)
        .with_description(
            char_type=string_description.char_type,
            char_blacklist=string_description.char_blacklist,
            char_whitelist=string_description.char_whitelist,
            display_char_limit=string_description.display_char_limit,
        )
        .build()
    )

    assert plugin.string_field.name == field_name
    assert plugin.string_field.description == string_description
    assert not plugin.string_field.required

    plugin.string_field.add_extracted_data().with_group(1, "test_name").with_value("a12").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.string_fields) == 1


def test_string_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", "String field", required=True)
        .build()
    )

    assert plugin.string_field.required


def test_string_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", "String field")
        .as_confidential()
        .build()
    )

    assert plugin.string_field.confidential


def test_string_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", "String field")
        .as_read_only()
        .build()
    )

    assert plugin.string_field.read_only


def test_string_field__empty_description(source_bbox_coordinates):
    field_name = "String field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", field_name)
        .build()
    )

    assert plugin.string_field.name == field_name
    assert plugin.string_field.description == StringDescription()

    plugin.string_field.add_extracted_data().with_value("a12").with_confidence(0.8).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.string_fields) == 1


def test_string_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", "String field")
        .build()
    )

    with pytest.raises(TypeError):
        plugin.string_field.add_extracted_data().with_value(True).with_confidence(0.8).with_coordinates(
            [source_bbox_coordinates]
        ).build()


def test_string_field__with_group__successful(source_bbox_coordinates):
    field_name = "String field"
    group_order = 1
    group_name = "group_name"
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", field_name)
        .build()
    )

    plugin.string_field.add_extracted_data().with_group(group_order, group_name).with_value("a12").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)
    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].name == group_name
    assert extracted_data.groups[0].order == group_order
    assert extracted_data.string_fields[0].data.id() in extracted_data.groups[0].elements


def test_two_string_field__with_different_group__successful(source_bbox_coordinates):
    field_name = "String field"
    group_order = 1
    group_name = "group_name"

    field_name_2 = "String field2"
    group_order_2 = 2
    group_name_2 = "group_name2"
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", field_name)
        .with_string("string_field_2", field_name_2)
        .build()
    )

    plugin.string_field.add_extracted_data().with_group(group_order, group_name).with_value("a12").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    plugin.string_field_2.add_extracted_data().with_group(group_order_2, group_name_2).with_value(
        "a1211"
    ).with_confidence(0.61).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert extracted_data.groups[0].name == group_name
    assert extracted_data.groups[0].order == group_order
    assert len(extracted_data.groups[0].elements) == 1
    assert extracted_data.string_fields[0].data.id() in extracted_data.groups[0].elements
    assert extracted_data.groups[1].name == group_name_2
    assert extracted_data.groups[1].order == group_order_2
    assert len(extracted_data.groups[1].elements) == 1
    assert extracted_data.string_fields[1].data.id() in extracted_data.groups[1].elements


def test_two_string_field__with_same_group__successful(source_bbox_coordinates):
    field_name = "String field"
    group_order = 1
    group_name = "group_name"

    field_name_2 = "String field2"
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", field_name)
        .with_string("string_field_2", field_name_2)
        .build()
    )

    plugin.string_field.add_extracted_data().with_group(group_order, group_name).with_value("a12").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    plugin.string_field_2.add_extracted_data().with_group(group_order, group_name).with_value("a1211").with_confidence(
        0.61
    ).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].name == group_name
    assert extracted_data.groups[0].order == group_order
    assert len(extracted_data.groups[0].elements) == 2
    assert extracted_data.string_fields[0].data.id() in extracted_data.groups[0].elements
    assert extracted_data.string_fields[1].data.id() in extracted_data.groups[0].elements


def test_two_string_field__with_groups_same_order_diff_names__error(source_bbox_coordinates):
    field_name = "String field"
    group_order = 1
    group_name = "group_name"

    field_name_2 = "String field2"
    group_name_2 = "group_name2"
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_field", field_name)
        .with_string("string_field_2", field_name_2)
        .build()
    )

    plugin.string_field.add_extracted_data().with_group(group_order, group_name).with_value("a12").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    with pytest.raises(RuntimeError):
        plugin.string_field_2.add_extracted_data().with_group(group_order, group_name_2).with_value(
            "a1211"
        ).with_confidence(0.61).with_coordinates([source_bbox_coordinates]).build()
