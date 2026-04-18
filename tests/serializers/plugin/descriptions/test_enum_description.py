from deps_extracted_data.serializers.plugin.descriptions import (
    SerializedEnumDescription,
)


def test_serialized_enum_description(enum_description):
    serialized_description = SerializedEnumDescription.from_model(enum_description)
    initial_description = serialized_description.to_model()

    assert enum_description == initial_description
