import pytest

from deps_extracted_data import CheckboxValue
from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import CheckboxDescription


def test_checkbox_list_field(source_bbox_coordinates):
    field_name = "Checkbox list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox_list("checkbox_list", field_name)
        .build()
    )

    assert plugin.checkbox_list.name == field_name
    assert plugin.checkbox_list.description == CheckboxDescription()
    assert not plugin.checkbox_list.required

    plugin.checkbox_list.add_extracted_data().with_element().with_value(CheckboxValue.UNCHECKED).with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).with_element().with_value(CheckboxValue.CHECKED).with_confidence(
        0.9
    ).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.checkbox_list_fields) == 1
    assert len(extracted_data.checkbox_list_fields[0].data.elements) == 2


def test_checkbox_list_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox_list("checkbox_list", "Checkbox list", required=True)
        .build()
    )

    assert plugin.checkbox_list.required


def test_checkbox_list_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox_list("checkbox_list", "Checkbox list")
        .as_read_only()
        .build()
    )

    assert plugin.checkbox_list.read_only


def test_checkbox_list_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox_list("checkbox_list", "Checkbox list")
        .as_confidential()
        .build()
    )

    assert plugin.checkbox_list.confidential


def test_checkbox_list_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox_list("checkbox_list", "Checkbox list field")
        .build()
    )

    with pytest.raises(TypeError):
        plugin.checkbox_list.add_extracted_data().with_element().with_value("False").with_confidence(
            0.6
        ).with_coordinates([source_bbox_coordinates]).with_element().with_value(True).with_confidence(
            0.9
        ).with_coordinates(
            [source_bbox_coordinates]
        ).build()


def test_checkbox_list_field_with_groups__successful(source_bbox_coordinates):
    field_name = "Checkbox list"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox_list("checkbox_list", field_name)
        .build()
    )

    plugin.checkbox_list.add_extracted_data().with_element().with_group(2, "second").with_value(
        CheckboxValue.UNCHECKED
    ).with_confidence(0.6).with_coordinates([source_bbox_coordinates]).with_element().with_group(1, "first").with_value(
        CheckboxValue.CHECKED
    ).with_confidence(
        0.9
    ).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_group(
        2, "second"
    ).with_value(
        CheckboxValue.CHECKED
    ).with_confidence(
        0.9
    ).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_value(
        CheckboxValue.UNCHECKED
    ).with_confidence(
        0.9
    ).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert len(extracted_data.groups[0]._elements) == 2
    assert len(extracted_data.groups[1]._elements) == 1
    assert extracted_data.groups[0].order == 2
    assert extracted_data.groups[1].order == 1
    assert extracted_data.groups[1].name == "first"
    assert extracted_data.groups[0].name == "second"
    assert extracted_data.groups[0]._elements[0] == extracted_data.checkbox_list_fields[0].data._elements[0].id()
    assert extracted_data.groups[1]._elements[0] == extracted_data.checkbox_list_fields[0].data._elements[1].id()
    assert extracted_data.groups[0]._elements[1] == extracted_data.checkbox_list_fields[0].data._elements[2].id()
