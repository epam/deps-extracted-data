import pytest

from deps_extracted_data.model.plugin import PluginBuilder


def test_enum_field(source_bbox_coordinates, enum_description):
    field_name = "Enum field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum("enum_field", field_name)
        .with_description(options=enum_description.options)
        .build()
    )

    assert plugin.enum_field.name == field_name
    assert plugin.enum_field.description == enum_description
    assert not plugin.enum_field.required

    plugin.enum_field.add_extracted_data().with_value("abcd").with_confidence(0.6).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.string_fields) == 1


def test_enum_field__required(enum_description):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum("enum_field", "Enum field", required=True)
        .with_description(options=enum_description.options)
        .build()
    )

    assert plugin.enum_field.required


def test_enum_field__confidential(enum_description):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum("enum_field", "Enum field")
        .with_description(options=enum_description.options)
        .as_confidential()
        .build()
    )

    assert plugin.enum_field.confidential


def test_enum_field__readonly(enum_description):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum("enum_field", "Enum field")
        .with_description(options=enum_description.options)
        .as_read_only()
        .build()
    )

    assert plugin.enum_field.read_only


def test_enum_field__empty_description():
    with pytest.raises(RuntimeError):
        (
            PluginBuilder.with_name("Test")
            .with_language("eng")
            .with_engine("TESSERACT")
            .with_enum("enum_field", "Enum field")
            .build()
        )


def test_enum_field__wrong_value_type(source_bbox_coordinates, enum_description):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum("enum_field", "Enum field")
        .with_description(options=enum_description.options)
        .build()
    )

    with pytest.raises(TypeError):
        plugin.enum_field.add_extracted_data().with_value(True).with_confidence(0.8).with_coordinates(
            [source_bbox_coordinates]
        ).build()


def test_enum_field_with_group(source_bbox_coordinates, enum_description):
    field_name = "Enum field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum("enum_field", field_name)
        .with_description(options=enum_description.options)
        .build()
    )

    plugin.enum_field.add_extracted_data().with_group(1, "name").with_value("abcd").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert len(extracted_data.groups[0]._elements) == 1
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0].name == "name"
    assert extracted_data.groups[0]._elements[0] == extracted_data.string_fields[0].data.id()
