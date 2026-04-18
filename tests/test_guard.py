import pytest

from deps_extracted_data.exceptions import IllegalArgument
from deps_extracted_data.guards import FormatCheck, Guard


def test_validator_default_checks_none():
    expected_message = "Attribute test_attr for object object should be provided."

    validator = Guard(int)
    validator.__set_name__(object(), "test_attr")

    with pytest.raises(IllegalArgument) as excinfo:
        validator.validate(object(), None)

    assert str(excinfo.value) == expected_message


def test_validator_default_checks_type():
    expected_message = "Attribute test_attr for object object should be int."

    validator = Guard(int)
    validator.__set_name__(object(), "test_attr")

    with pytest.raises(IllegalArgument) as excinfo:
        validator.validate(object(), "1")

    assert str(excinfo.value) == expected_message


def test_validator_additional_check():
    expected_message = "Attribute test_attr for object object should not contain special symbols."

    validator = Guard(str, FormatCheck(r"[\w]*"))
    validator.__set_name__(object(), "test_attr")

    with pytest.raises(IllegalArgument) as excinfo:
        validator.validate(object(), "1/")

    assert str(excinfo.value) == expected_message
