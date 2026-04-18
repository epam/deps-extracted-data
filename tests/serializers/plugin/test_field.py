import pytest
from pydantic import ValidationError

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.model.plugin.fields.descriptions import (
    CheckboxDescription,
    EnumDescription,
    KeyValuePairDescription,
    StringDescription,
    TableDescription,
)
from deps_extracted_data.serializers.plugin import SerializedPluginField


def test_string_plugin_field(string_plugin_field):
    serialized_field = SerializedPluginField.from_model(string_plugin_field)

    assert string_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.ENUM,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )

    serialized_field.description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == StringDescription()


def test_string_list_plugin_field(string_list_plugin_field):
    serialized_field = SerializedPluginField.from_model(string_list_plugin_field)

    assert string_list_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.TABLE,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )

    serialized_field.description.base_type_description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == StringDescription()


def test_checkbox_plugin_field(checkbox_plugin_field):
    serialized_field = SerializedPluginField.from_model(checkbox_plugin_field)

    assert checkbox_plugin_field == serialized_field.to_model()

    serialized_field.description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == CheckboxDescription()


def test_checkbox_list_plugin_field(checkbox_list_plugin_field):
    serialized_field = SerializedPluginField.from_model(checkbox_list_plugin_field)

    assert checkbox_list_plugin_field == serialized_field.to_model()

    serialized_field.description.base_type_description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == CheckboxDescription()


def test_enum_plugin_field(enum_plugin_field):
    serialized_field = SerializedPluginField.from_model(enum_plugin_field)

    assert enum_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.LIST,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )


def test_enum_list_plugin_field(enum_list_plugin_field):
    serialized_field = SerializedPluginField.from_model(enum_list_plugin_field)

    assert enum_list_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.CHECKMARK,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )


def test_table_plugin_field(table_plugin_field):
    serialized_field = SerializedPluginField.from_model(table_plugin_field)

    assert table_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.DICT,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )

    serialized_field.description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == TableDescription()


def test_table_list_plugin_field(table_list_plugin_field):
    serialized_field = SerializedPluginField.from_model(table_list_plugin_field)

    assert table_list_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.STRING,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )

    serialized_field.description.base_type_description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == TableDescription()


def test_key_value_pair_plugin_field(key_value_pair_plugin_field):
    serialized_field = SerializedPluginField.from_model(key_value_pair_plugin_field)

    assert key_value_pair_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.LIST,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )

    serialized_field.description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == KeyValuePairDescription()


def test_key_value_pair_list_plugin_field(key_value_pair_list_plugin_field):
    serialized_field = SerializedPluginField.from_model(key_value_pair_list_plugin_field)

    assert key_value_pair_list_plugin_field == serialized_field.to_model()

    with pytest.raises(ValidationError):
        SerializedPluginField(
            id=serialized_field.code,
            code=serialized_field.code,
            name=serialized_field.name,
            type=PluginFieldType.ENUM,
            required=serialized_field.required,
            confidential=serialized_field.confidential,
            read_only=serialized_field.read_only,
            description=serialized_field.description,
        )

    serialized_field.description.base_type_description = None
    deserialized_field = serialized_field.to_model()

    assert deserialized_field.description == KeyValuePairDescription()


def test_default_value__confidential__read_only__required(plugin_fields):
    for field in plugin_fields:
        serialized_field = SerializedPluginField(
            id=field.code,
            code=field.code,
            name=field.name,
            type=field.type,
        )

        assert not serialized_field.confidential
        assert not serialized_field.read_only
        assert not serialized_field.required
