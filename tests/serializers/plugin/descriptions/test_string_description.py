from deps_extracted_data.serializers.plugin.descriptions import (
    SerializedStringDescription,
)


def test_serialized_string_description(string_description):
    serialized_description = SerializedStringDescription.from_model(string_description)
    initial_description = serialized_description.to_model()

    assert string_description == initial_description
