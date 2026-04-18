from deps_extracted_data.serializers.plugin.descriptions import (
    SerializedDateDescription,
)


def test_serialized_string_description(date_description):
    serialized_description = SerializedDateDescription.from_model(date_description)
    initial_description = serialized_description.to_model()

    assert date_description == initial_description
