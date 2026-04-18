from uuid import uuid4

import pytest
from pydantic import ValidationError

from deps_extracted_data import IllegalArgument
from deps_extracted_data.model import GenericData
from deps_extracted_data.serializers import SerializedGenericData


def test_string__serialized_to_generic_data(extracted_string):
    serialized_string_generic_data = SerializedGenericData.from_model(extracted_string.data)
    deserialized_generic_data = serialized_string_generic_data.to_model()

    assert deserialized_generic_data == extracted_string.data


def test_checkbox__serialized_to_generic_data(extracted_checkbox):
    serialized_checkbox_generic_data = SerializedGenericData.from_model(extracted_checkbox.data)
    deserialized_checkbox_generic_data = serialized_checkbox_generic_data.to_model()

    assert extracted_checkbox.data == deserialized_checkbox_generic_data


def test_string_data_without_coordinates__no_errors():
    efield = GenericData(value=uuid4().hex)
    serialized_generic_data = SerializedGenericData.from_model(efield)
    deserialized_deneric_data = serialized_generic_data.to_model()

    assert deserialized_deneric_data == efield


@pytest.mark.parametrize("good_confidence", [0.0, 0.5, 1.0, -1.0])
def test_confidence_ok(good_confidence):
    obj = SerializedGenericData(
        value="dummy",
        confidence=good_confidence,
        sourceBboxCoordinates=None,
    )

    assert obj.confidence == good_confidence


@pytest.mark.parametrize("bad_confidence", [-0.1, 1.1, 2.0])
def test_confidence_out_of_range_serializer(bad_confidence):
    with pytest.raises(ValidationError):
        SerializedGenericData(
            value="dummy",
            confidence=bad_confidence,
            sourceBboxCoordinates=None,
        )
