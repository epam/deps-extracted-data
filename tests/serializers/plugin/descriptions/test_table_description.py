import pytest
from pydantic import ValidationError

from deps_extracted_data.constants import PluginFieldType
from deps_extracted_data.serializers.plugin.descriptions import (
    SerializedStringDescription,
    SerializedTableColumnDescription,
    SerializedTableDescription,
)


def test_serialized_table_description(table_description_with_string_column):
    serialized_description = SerializedTableDescription.from_model(table_description_with_string_column)
    initial_description = serialized_description.to_model()

    assert table_description_with_string_column == initial_description


def test_serialized_column_description__wrong_column_type(string_description):
    with pytest.raises(ValidationError):
        SerializedTableColumnDescription(
            title="abc",
            column_type=PluginFieldType.ENUM,
            type_description=SerializedStringDescription.from_model(string_description),
        )
