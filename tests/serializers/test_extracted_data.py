import pytest

from deps_extracted_data.serializers.v1 import SerializedExtractedData
from deps_extracted_data.serializers.v2 import (
    SerializedExtractedData as SerializedExtractedData_v2,
)


def test_extracted_data_v1(test_extracted_data_with_fields):
    serialized_extracted_data = SerializedExtractedData.from_model(test_extracted_data_with_fields)

    assert test_extracted_data_with_fields == serialized_extracted_data.to_model()


def test_extracted_data_v2(test_extracted_data_with_fields):
    serialized_extracted_data = SerializedExtractedData_v2.from_model(test_extracted_data_with_fields)

    assert test_extracted_data_with_fields == serialized_extracted_data.to_model()


def test_extracted_data_v1_with_aliases(test_extracted_data_with_fields_and_aliases):
    serialized_extracted_data = SerializedExtractedData.from_model(test_extracted_data_with_fields_and_aliases)

    assert test_extracted_data_with_fields_and_aliases == serialized_extracted_data.to_model()


def test_extracted_data_v2_with_aliases(test_extracted_data_with_fields_and_aliases):

    serialized_extracted_data = SerializedExtractedData_v2.from_model(test_extracted_data_with_fields_and_aliases)
    assert test_extracted_data_with_fields_and_aliases == serialized_extracted_data.to_model()


def test_extracted_data_v1_with_aliases__alias_not_valid__error():
    raw_edata = {
        "document_id": 5,
        "fields": [
            {
                "field_code": "9bb51c01f47f45b9a12ca83ad03d41f0",
                "data": [
                    {
                        "id": "fbc498092fde423fa86219ac6300645a",
                        "value": "ff2a5a86337046839cecedbec8e53631",
                    }
                ],
                "aliases": {"fbc498092fde423fa86219ac6300645a": "a" * 300},
            },
        ],
    }
    with pytest.raises(ValueError):
        SerializedExtractedData(**raw_edata)
