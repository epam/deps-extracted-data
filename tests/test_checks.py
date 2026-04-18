from typing import TypeVar, Union

import pytest

from deps_extracted_data.exceptions import IllegalArgument
from deps_extracted_data.guards.attribute_name import AttributeName
from deps_extracted_data.guards.checks import (
    FormatCheck,
    FrameImmutableCheck,
    ImmutableCheck,
    NoneCheck,
    RangeCheck,
    TypeCheck,
)


def test_none_check():
    expected_message = "Attribute test_name for object object should be provided."

    check = NoneCheck()

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), None, AttributeName("test_name"))

    assert str(excinfo.value) == expected_message


def test_type_check():
    expected_message = "Attribute test_name for object object should be str."

    check = TypeCheck(str)

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), 123, AttributeName("test_name"))

    assert str(excinfo.value) == expected_message


def test_type_check_type_hint():
    expected_message = "Attribute test_name for object object should be typing.Union[str, bool]."

    check = TypeCheck(Union[str, bool])

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), 123, AttributeName("test_name"))

    assert str(excinfo.value) == expected_message


def test_type_check_type_var():
    expected_message = "Attribute test_name for object object should be T."
    T = TypeVar("T", str, bool)

    check = TypeCheck(T)

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), 123, AttributeName("test_name"))

    assert str(excinfo.value) == expected_message


def test_immutable_check():
    class TestClass:
        def __init__(self, test_attr):
            self._test_attr = test_attr

    test_obj = TestClass("test_message")

    expected_message = "Attribute test_attr for TestClass object cannot be changed."

    check = ImmutableCheck()

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(test_obj, 123, AttributeName("test_attr"))

    assert str(excinfo.value) == expected_message


def test_frame_immutable_check():
    class TestClass:
        def __init__(self, test_attr):
            self._test_attr = test_attr

    test_obj = TestClass("test_message")

    expected_message = "Attribute test_attr for TestClass object cannot be changed."

    valid_check = FrameImmutableCheck(__file__, "test_frame_immutable_check")
    invalid_check = FrameImmutableCheck("filename", "function")

    valid_check.is_correct(test_obj, 123, AttributeName("test_attr"))

    with pytest.raises(IllegalArgument) as excinfo:
        invalid_check.is_correct(test_obj, 123, AttributeName("test_attr"))

    assert str(excinfo.value) == expected_message


def test_format_check():
    expected_message = "Attribute test_name for object object should not contain special symbols."

    check = FormatCheck(r"[\w]*")

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), "hello/", AttributeName("test_name"))

    assert str(excinfo.value) == expected_message


def test_range_check_larger():
    min_value = 0.0
    test_value = -1

    expected_message = f"Attribute test_name for object object should be large than {min_value}."

    check = RangeCheck(min_value=min_value)

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), test_value, AttributeName("test_name"))

    assert str(excinfo.value) == expected_message


def test_range_check_smaller():
    max_value = 1.0
    test_value = 1.1

    expected_message = f"Attribute test_name for object object should be smaller than {max_value}."

    check = RangeCheck(max_value=max_value)

    with pytest.raises(IllegalArgument) as excinfo:
        check.is_correct(object(), test_value, AttributeName("test_name"))

    assert str(excinfo.value) == expected_message
