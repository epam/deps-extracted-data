import pytest


def test_string_validation_generic_data(extracted_checkbox, test_extracted_data):
    test_extracted_data.add_string(extracted_checkbox)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_string_validation_other_types(extracted_table, test_extracted_data):
    test_extracted_data.add_string(extracted_table)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_checkbox_validation_generic_data(extracted_string, test_extracted_data):
    test_extracted_data.add_checkbox(extracted_string)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_checkbox_validation_other_types(extracted_table, test_extracted_data):
    test_extracted_data.add_checkbox(extracted_table)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_key_value_validation(extracted_string, test_extracted_data):
    test_extracted_data.add_key_value_pair(extracted_string)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_table_validation(extracted_string, test_extracted_data):
    test_extracted_data.add_table(extracted_string)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_string_list_validation_not_list(extracted_string, test_extracted_data):
    test_extracted_data.add_string_list(extracted_string)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_string_list_validation_not_string_element(extracted_checkbox_list, test_extracted_data):
    test_extracted_data.add_string_list(extracted_checkbox_list)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_checkbox_list_validation_not_list(extracted_checkbox, test_extracted_data):
    test_extracted_data.add_checkbox_list(extracted_checkbox)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_checkbox_list_validation_not_string_element(extracted_string_list, test_extracted_data):
    test_extracted_data.add_checkbox_list(extracted_string_list)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_key_value_pair_list_validation_not_list(extracted_checkbox, test_extracted_data):
    test_extracted_data.add_key_value_pair(extracted_checkbox)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_key_value_pair_list_validation_not_string_element(extracted_string_list, test_extracted_data):
    test_extracted_data.add_key_value_pair(extracted_string_list)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_table_list_validation_not_list(extracted_checkbox, test_extracted_data):
    test_extracted_data.add_table_list(extracted_checkbox)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()


def test_table_list_validation_not_string_element(extracted_string_list, test_extracted_data):
    test_extracted_data.add_table_list(extracted_string_list)

    with pytest.raises(RuntimeError):
        test_extracted_data.validate()
