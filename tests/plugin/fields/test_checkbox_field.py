import pytest

from deps_extracted_data import CheckboxValue
from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import CheckboxDescription


def test_checkbox_field(source_bbox_coordinates):
    field_name = "Checkbox field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox("checkbox_field", field_name)
        .build()
    )

    assert plugin.checkbox_field.name == field_name
    assert plugin.checkbox_field.description == CheckboxDescription()
    assert not plugin.checkbox_field.required

    plugin.checkbox_field.add_extracted_data().with_value(CheckboxValue.UNCHECKED).with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.checkbox_fields) == 1


def test_checkbox_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox("checkbox_field", "Checkbox field", required=True)
        .build()
    )

    assert plugin.checkbox_field.required


def test_checkbox_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox("checkbox_field", "Checkbox field")
        .as_confidential()
        .build()
    )

    assert plugin.checkbox_field.confidential


def test_checkbox_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox("checkbox_field", "Checkbox field")
        .as_read_only()
        .build()
    )

    assert plugin.checkbox_field.read_only


def test_checkbox_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox("checkbox_field", "Checkbox field")
        .build()
    )

    with pytest.raises(TypeError):
        plugin.checkbox_field.add_extracted_data().with_value("False").with_confidence(0.6).with_coordinates(
            [source_bbox_coordinates]
        ).build()


def test_checkbox_field_with_group_successful(source_bbox_coordinates):
    field_name = "Checkbox field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_checkbox("checkbox_field", field_name)
        .build()
    )
    plugin.checkbox_field.add_extracted_data().with_group(1, "name").with_value(
        CheckboxValue.UNCHECKED
    ).with_confidence(0.6).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert len(extracted_data.groups[0]._elements) == 1
    assert extracted_data.groups[0]._elements[0] == extracted_data.checkbox_fields[0].data.id()
