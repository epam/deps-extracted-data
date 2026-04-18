import pytest

from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import StringDescription


def test_string_list_field(source_bbox_coordinates, string_description):
    field_name = "String list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", field_name)
        .with_description(
            char_type=string_description.char_type,
            char_blacklist=string_description.char_blacklist,
            char_whitelist=string_description.char_whitelist,
            display_char_limit=string_description.display_char_limit,
        )
        .build()
    )

    assert plugin.string_list.name == field_name
    assert plugin.string_list.description == string_description
    assert not plugin.string_list.required

    plugin.string_list.add_extracted_data().with_element().with_value("a12").with_confidence(0.6).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_value("dkfn").with_confidence(0.8).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.string_list_fields) == 1
    assert len(extracted_data.string_list_fields[0].data.elements) == 2


def test_string_list_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", "String list field", required=True)
        .build()
    )

    assert plugin.string_list.required


def test_string_list_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", "String list field")
        .as_confidential()
        .build()
    )

    assert plugin.string_list.confidential


def test_string_list_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", "String list field")
        .as_read_only()
        .build()
    )

    assert plugin.string_list.read_only


def test_string_list_field__empty_description():
    field_name = "String list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", field_name)
        .build()
    )

    assert plugin.string_list.name == field_name
    assert plugin.string_list.description == StringDescription()


def test_string_list_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", "String list")
        .build()
    )

    with pytest.raises(TypeError):
        plugin.string_list.add_extracted_data().with_element().with_value("a12").with_confidence(0.6).with_coordinates(
            [source_bbox_coordinates]
        ).with_element().with_value(True).with_confidence(0.8).with_coordinates([source_bbox_coordinates]).build()


def test_string_list_with_group_successful(source_bbox_coordinates):
    field_name = "String list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", field_name)
        .build()
    )

    plugin.string_list.add_extracted_data().with_element().with_group(1, "group_name").with_value(
        "a12"
    ).with_confidence(0.6).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert len(extracted_data.groups[0].elements) == 1
    assert extracted_data.string_list_fields[0].data.elements[0].id() == extracted_data.groups[0].elements[0]


def test_string_list_with_group_for_one_element_successful(source_bbox_coordinates):
    field_name = "String list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", field_name)
        .build()
    )

    plugin.string_list.add_extracted_data().with_element().with_group(1, "group_name").with_value(
        "a12"
    ).with_confidence(0.6).with_coordinates([source_bbox_coordinates]).with_element().with_value(
        "second"
    ).with_confidence(
        0.8
    ).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert len(extracted_data.groups[0].elements) == 1
    assert extracted_data.string_list_fields[0].data.elements[0].id() == extracted_data.groups[0].elements[0]


def test_string_list_with_group_for_two_elements_successful(source_bbox_coordinates):
    field_name = "String list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", field_name)
        .build()
    )

    plugin.string_list.add_extracted_data().with_element().with_group(1, "group_name").with_value(
        "a12"
    ).with_confidence(0.6).with_coordinates([source_bbox_coordinates]).with_element().with_group(
        2, "second_name"
    ).with_value(
        "second"
    ).with_confidence(
        0.8
    ).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert len(extracted_data.groups[0].elements) == 1
    assert len(extracted_data.groups[1].elements) == 1
    assert extracted_data.string_list_fields[0].data.elements[0].id() == extracted_data.groups[0].elements[0]
    assert extracted_data.string_list_fields[0].data.elements[1].id() == extracted_data.groups[1].elements[0]
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[1].order == 2
    assert extracted_data.groups[1].name == "second_name"


def test_string_list_with_same_group_for_two_elements_successful(source_bbox_coordinates):
    field_name = "String list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string_list("string_list", field_name)
        .build()
    )

    plugin.string_list.add_extracted_data().with_element().with_group(1, "group_name").with_value(
        "a12"
    ).with_confidence(0.6).with_coordinates([source_bbox_coordinates]).with_element().with_group(
        1, "group_name"
    ).with_value(
        "second"
    ).with_confidence(
        0.8
    ).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert len(extracted_data.groups[0].elements) == 2
    assert extracted_data.string_list_fields[0].data.elements[0].id() == extracted_data.groups[0].elements[0]
    assert extracted_data.string_list_fields[0].data.elements[1].id() == extracted_data.groups[0].elements[1]
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "group_name"
