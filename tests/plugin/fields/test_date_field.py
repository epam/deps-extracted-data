from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import DateDescription


def test_date_field(source_bbox_coordinates):
    field_name = "Date field"
    description = DateDescription(format="%m.%d.%y", display_char_limit=10)

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_date("date_field", field_name)
        .with_description(format=description.format, display_char_limit=description.display_char_limit)
        .build()
    )

    assert plugin.date_field.name == field_name
    assert plugin.date_field.description == description
    assert not plugin.date_field.required

    plugin.date_field.add_extracted_data().with_value("12.31.23").with_confidence(0.6).with_coordinates(
        [source_bbox_coordinates]
    ).build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.string_fields) == 1


def test_date_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_date("date_field", "field_name")
        .as_confidential()
        .build()
    )

    assert plugin.date_field.confidential


def test_date_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_date("date_field", "field_name")
        .as_required()
        .build()
    )

    assert plugin.date_field.required


def test_date_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_date("date_field", "field_name")
        .as_read_only()
        .build()
    )

    assert plugin.date_field.read_only
