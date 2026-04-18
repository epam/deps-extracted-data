import pytest

from deps_extracted_data.model.plugin import PluginBuilder


def test_enum_list_field(source_bbox_coordinates, enum_description):
    field_name = "Enum list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum_list("enum_list", field_name)
        .with_description(options=enum_description.options)
        .build()
    )

    assert plugin.enum_list.name == field_name
    assert plugin.enum_list.description == enum_description
    assert not plugin.enum_list.required

    plugin.enum_list.add_extracted_data().with_element().with_value("a12").with_confidence(0.6).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_value("dkfn").with_confidence(0.8).with_coordinates([source_bbox_coordinates]).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.string_list_fields) == 1
    assert len(extracted_data.string_list_fields[0].data.elements) == 2


def test_enum_list_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum_list("enum_list", "Enum list field", required=True)
        .with_description(options=["a", "b"])
        .build()
    )

    assert plugin.enum_list.required


def test_enum_list_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum_list("enum_list", "Enum list field")
        .with_description(options=["a", "b"])
        .as_confidential()
        .build()
    )

    assert plugin.enum_list.confidential


def test_enum_list_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum_list("enum_list", "Enum list field")
        .with_description(options=["a", "b"])
        .as_read_only()
        .build()
    )

    assert plugin.enum_list.read_only


def test_enum_list_field__empty_description():
    with pytest.raises(RuntimeError):
        (
            PluginBuilder.with_name("Test")
            .with_language("eng")
            .with_engine("TESSERACT")
            .with_enum_list("enum_list", "Enum list")
            .build()
        )


def test_enum_list_field__wrong_value_type(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum_list("enum_list", "Enum list")
        .with_description(options=["a", "b"])
        .build()
    )

    with pytest.raises(TypeError):
        plugin.enum_list.add_extracted_data().with_element().with_value("a12").with_confidence(0.6).with_coordinates(
            [source_bbox_coordinates]
        ).with_element().with_value(True).with_confidence(0.8).with_coordinates([source_bbox_coordinates]).build()


def test_enum_list_field_with_groups(source_bbox_coordinates, enum_description):
    field_name = "Enum list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_enum_list("enum_list", field_name)
        .with_description(options=enum_description.options)
        .build()
    )

    plugin.enum_list.add_extracted_data().with_element().with_value("a12").with_confidence(0.6).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_group(1, "first").with_value("dkfn").with_confidence(0.8).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_group(
        2, "second"
    ).with_value(
        "saf"
    ).with_confidence(
        0.84
    ).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_group(
        1, "first"
    ).with_value(
        "342"
    ).with_confidence(
        0.81
    ).with_coordinates(
        [source_bbox_coordinates]
    ).with_element().with_value(
        "hhh"
    ).with_confidence(
        0.82
    ).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert len(extracted_data.groups[0]._elements) == 2
    assert len(extracted_data.groups[1]._elements) == 1
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[1].order == 2
    assert extracted_data.groups[0].name == "first"
    assert extracted_data.groups[1].name == "second"
    assert extracted_data.groups[0]._elements[0] == extracted_data.string_list_fields[0].data.elements[1].id()
    assert extracted_data.groups[0]._elements[1] == extracted_data.string_list_fields[0].data.elements[3].id()
    assert extracted_data.groups[1]._elements[0] == extracted_data.string_list_fields[0].data.elements[2].id()
