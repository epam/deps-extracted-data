import pytest
from pydantic import ValidationError

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.serializers.plugin.descriptions import (
    SerializedListDescription,
)


def test_string_list_description(string_description):
    serialized_description = SerializedListDescription.from_model(string_description)

    assert serialized_description.base_type == PluginFieldType.STRING
    assert serialized_description.to_model() == string_description

    with pytest.raises(ValidationError):
        SerializedListDescription(
            base_type=PluginFieldType.LIST,
            base_type_description=serialized_description.base_type_description,
        )


def test_enum_list_description(enum_description):
    serialized_description = SerializedListDescription.from_model(enum_description)

    assert serialized_description.base_type == PluginFieldType.ENUM
    assert serialized_description.to_model() == enum_description

    with pytest.raises(ValidationError):
        SerializedListDescription(
            base_type=PluginFieldType.STRING,
            base_type_description=serialized_description.base_type_description,
        )


def test_checkbox_list_description(checkbox_description):
    serialized_description = SerializedListDescription.from_model(checkbox_description)

    assert serialized_description.base_type == PluginFieldType.CHECKMARK


def test_table_list_description(table_description_with_string_column):
    serialized_description = SerializedListDescription.from_model(table_description_with_string_column)

    assert serialized_description.base_type == PluginFieldType.TABLE
    assert serialized_description.to_model() == table_description_with_string_column

    with pytest.raises(ValidationError):
        SerializedListDescription(
            base_type=PluginFieldType.LIST,
            base_type_description=serialized_description.base_type_description,
        )


def test_key_value_pair_list_description(key_value_pair_description):
    serialized_description = SerializedListDescription.from_model(key_value_pair_description)

    assert serialized_description.base_type == PluginFieldType.DICT
    assert serialized_description.to_model() == key_value_pair_description

    with pytest.raises(ValidationError):
        SerializedListDescription(
            base_type=PluginFieldType.ENUM,
            base_type_description=serialized_description.base_type_description,
        )
