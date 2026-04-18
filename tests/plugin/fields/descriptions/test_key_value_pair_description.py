import pytest

from deps_extracted_data.model.plugin.fields.descriptions import (
    EnumDescription,
    KeyValuePairDescription,
    StringDescription,
)


def test_key_value_pair_description():
    enum_description = EnumDescription(options=["1", "2"])
    string_description = StringDescription(char_whitelist="123456")

    key_value_pair_description_1 = KeyValuePairDescription(
        key_description=string_description, value_description=enum_description
    )

    assert key_value_pair_description_1.key_description == string_description
    assert key_value_pair_description_1.value_description == enum_description

    key_value_pair_description_2 = KeyValuePairDescription()
    empty_string_descriptions = StringDescription()

    assert key_value_pair_description_2.key_description == empty_string_descriptions
    assert key_value_pair_description_2.value_description == empty_string_descriptions


def test_key_value_pair_description__wrong_key_description(string_description, table_description_with_string_column):
    with pytest.raises(TypeError):
        KeyValuePairDescription(
            key_description=table_description_with_string_column, value_description=string_description
        )


def test_key_value_pair_description__wrong_value_description(string_description, table_description_with_string_column):
    with pytest.raises(TypeError):
        KeyValuePairDescription(
            key_description=string_description, value_description=table_description_with_string_column
        )
