import pytest
from pydantic import ValidationError

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.model.plugin.fields.descriptions import KeyValuePairDescription
from deps_extracted_data.serializers.plugin.descriptions import (
    SerializedEnumDescription,
    SerializedKeyValuePairDescription,
)


def test_serialized_key_value_pair_description__string_key__string_value(string_description):
    key_value_pair_description = KeyValuePairDescription(
        key_description=string_description, value_description=string_description
    )
    serialized_description = SerializedKeyValuePairDescription.from_model(key_value_pair_description)
    initial_description = serialized_description.to_model()

    assert key_value_pair_description == initial_description


def test_serialized_key_value_pair_description__string_key__enum_value(enum_description, string_description):
    key_value_pair_description = KeyValuePairDescription(
        key_description=string_description, value_description=enum_description
    )
    serialized_description = SerializedKeyValuePairDescription.from_model(key_value_pair_description)
    initial_description = serialized_description.to_model()

    assert key_value_pair_description == initial_description


def test_serialized_key_value_pair_description__enum_key__checkbox_value(enum_description, checkbox_description):
    key_value_pair_description = KeyValuePairDescription(
        key_description=enum_description, value_description=checkbox_description
    )

    serialized_description = SerializedKeyValuePairDescription.from_model(key_value_pair_description)
    initial_description = serialized_description.to_model()

    assert key_value_pair_description.key_description == initial_description.key_description
    assert key_value_pair_description.value_description == initial_description.value_description


def test_serialized_key_value_pair_description__wrong_key_type(enum_description):
    with pytest.raises(ValidationError):
        SerializedKeyValuePairDescription(
            key_type=PluginFieldType.CHECKMARK,
            value_type=PluginFieldType.ENUM,
            key_description=None,
            value_description=SerializedEnumDescription.from_model(enum_description),
        )


def test_serialized_key_value_pair_description__wrong_value_type(enum_description):
    with pytest.raises(ValidationError):
        SerializedKeyValuePairDescription(
            key_type=PluginFieldType.ENUM,
            value_type=PluginFieldType.TABLE,
            key_description=SerializedEnumDescription.from_model(enum_description),
            value_description=SerializedEnumDescription.from_model(enum_description),
        )


def test_serialized_key_value_pair_description__wrong_key_description(enum_description):
    with pytest.raises(ValidationError):
        SerializedKeyValuePairDescription(
            key_type=PluginFieldType.STRING,
            value_type=PluginFieldType.ENUM,
            key_description=SerializedEnumDescription.from_model(enum_description),
            value_description=SerializedEnumDescription.from_model(enum_description),
        )


def test_serialized_key_value_pair_description__wrong_value_description(enum_description):
    with pytest.raises(ValidationError):
        SerializedKeyValuePairDescription(
            key_type=PluginFieldType.ENUM,
            value_type=PluginFieldType.STRING,
            key_description=SerializedEnumDescription.from_model(enum_description),
            value_description=SerializedEnumDescription.from_model(enum_description),
        )
