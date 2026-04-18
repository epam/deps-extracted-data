import datetime as dt

import pytest

from deps_extracted_data.constants import CharType
from deps_extracted_data.model.plugin import PluginBuilder


def test_plugin_builder():
    plugin_name = "Test"
    language = "eng"
    engine = "TESSERACT"
    image_transformations = ["grayscaling", "blurring"]
    description = "test plugin decsription"

    plugin = (
        PluginBuilder.with_name(plugin_name)
        .with_language(language)
        .with_engine(engine)
        .with_description(description)
        .with_image_transformations(image_transformations)
        .with_key_value_pair("kv_pair_1", "Key-value pair 1")
        .with_string_key(char_type=CharType.NUMERIC)
        .with_string_value(char_type=CharType.NUMERIC)
        .with_string("string_1", "String 1")
        .with_description(char_type=CharType.NUMERIC, char_blacklist="125")
        .as_required()
        .as_read_only()
        .as_confidential()
        .with_key_value_pair("kv_pair_2", "Key-value pair 2")
        .with_string_key(char_blacklist="qwerty")
        .with_enum_value(options=["a", "b", "c"])
        .with_key_value_pair("kv_pair_3", "Key-value pair 3")
        .with_enum_key(options=["e", "n", "l"])
        .with_checkbox_value()
        .with_checkbox("checkbox_1", "Checkbox 1")
        .with_table("table_1", "Table 1")
        .with_string_column("Col1", char_type=CharType.NUMERIC)
        .as_read_only()
        .with_string_column("Col2", char_whitelist="12er")
        .with_string_list("string_list_1", "String list 1")
        .with_description(char_type=CharType.NUMERIC, char_blacklist="125")
        .with_checkbox_list("checkbox_list_1", "Checkbox list 1")
        .as_confidential()
        .with_key_value_pair_list("kv_pair_list_1", "Key-value pair list 1")
        .with_string_key(char_blacklist="qwerty")
        .with_enum_value(options=["a", "b", "c"])
        .with_table_list("table_list_1", "Table list 1")
        .with_string_column("Col1", char_type=CharType.NUMERIC)
        .with_string_column("Col2", char_whitelist="12er")
        .with_enum("enum_1", "Enum 1")
        .as_required()
        .with_description(options=["ab", "cd"])
        .with_enum_list("enum_list_1", "Enum list 1")
        .with_description(options=["f", "n", "m"])
        .with_date("date_1", "Date field 1")
        .with_description(format="%d.%m.%Y")
        .build()
    )

    assert plugin.name == plugin_name
    assert plugin.language == language
    assert plugin.engine == engine
    assert plugin.image_transformations == image_transformations
    assert plugin.description == description

    assert len(plugin.fields) == 13


def test_plugin_builder__add_language_twice():
    with pytest.raises(RuntimeError):
        (PluginBuilder.with_name("Test").with_language("eng").with_language("eng").with_engine("TESSERACT").build())


def test_plugin_builder__add_engine_twice():
    with pytest.raises(RuntimeError):
        (PluginBuilder.with_name("Test").with_engine("TESSERACT").with_language("eng").with_engine("TESSERACT").build())


def test_plugin_builder__add_description_twice():
    with pytest.raises(RuntimeError):
        (PluginBuilder.with_name("Test").with_description("TESSERACT").with_description("eng"))


def test_plugin_builder__add_image_transformations_twice():
    with pytest.raises(RuntimeError):
        (
            PluginBuilder.with_name("Test")
            .with_image_transformations(["test1"])
            .with_engine("TESSERACT")
            .with_language("eng")
            .with_image_transformations(["test2"])
            .build()
        )


def test_plugin_builder__make_extracted_data__no_fields():
    plugin = PluginBuilder.with_name("Test").with_language("eng").with_engine("TESSERACT").build()

    plugin.make_extracted_data(document_id=1)


def test_plugin_builder_no_image_transformations():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_image_transformations([])
        .build()
    )

    assert plugin.image_transformations is None


def test_plugin_builder__with_fields(plugin_fields):
    plugin = (
        PluginBuilder.with_name("Test").with_language("en").with_engine("TESSERACT").with_fields(plugin_fields).build()
    )

    for field in plugin_fields:
        assert getattr(plugin, field.code) == field


def test_plugin__for_field():
    field_code = "field_code"

    plugin = (
        PluginBuilder.with_name("PLugin")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair(field_code, "Key-value pair")
        .with_string_key(char_type=CharType.NUMERIC)
        .with_string_value(char_type=CharType.NUMERIC)
        .build()
    )

    assert plugin.for_field(field_code) == plugin.fields[0]

    with pytest.raises(AttributeError):
        plugin.for_field("fields")

    with pytest.raises(AttributeError):
        plugin.for_field("abc")


def test_plugin__finalize(source_bbox_coordinates):
    plugin = (
        PluginBuilder.with_name("PLugin")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_string("string_1", "String 1")
        .with_string("string_2", "String 2")
        .build()
    )

    plugin.for_field("string_1").add_extracted_data().with_group(1, "test_name").with_value("some").with_confidence(
        0.6
    ).with_coordinates([source_bbox_coordinates]).build()

    plugin.not_extracted_fields = {"string_2"}

    plugin.finalize()

    assert plugin.extracted_data.string_fields == []
    assert plugin.not_extracted_fields == {"string_1", "string_2"}
