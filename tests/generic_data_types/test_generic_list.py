import pytest

from deps_extracted_data.model.extracted_data import EntityId, GenericList


def test_generic_list(
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)

    test_output = fd_factory.create_generic_list([test_element_1, test_element_2])

    assert test_element_1 in test_output.elements
    assert test_element_2 in test_output.elements


def test_generic_list_wrong_element_type(
    fd_factory,
):
    with pytest.raises(RuntimeError):
        fd_factory.create_generic_list([1, 2, 3])


@pytest.mark.parametrize("aliases", [None, {}])
def test_generic_list__without_aliases__no_errors(
    aliases,
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)

    test_output = fd_factory.create_generic_list(elements=[test_element_1, test_element_2], aliases=aliases)
    assert test_output.aliases == {}


def test_generic_list__with_aliases(
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)
    aliases = {test_element_1.id: "first_element", test_element_2.id: "second_element"}
    test_output = fd_factory.create_generic_list(elements=[test_element_1, test_element_2], aliases=aliases)

    assert test_element_1.id in test_output.aliases
    assert test_element_2.id in test_output.aliases


def test_generic_list__add_alias__ok(
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)
    test_field = fd_factory.create_generic_list(elements=[test_element_1, test_element_2])

    test_field.add_alias(element_id=test_element_1.id, alias="TestAlias")

    assert test_element_1.id in test_field.aliases
    assert test_element_2.id not in test_field.aliases


def test_generic_list__add_alias__element_doesnt_exist__error(
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)
    test_field = fd_factory.create_generic_list(elements=[test_element_1, test_element_2])

    with pytest.raises(RuntimeError):
        test_field.add_alias(element_id="fake_element_id", alias="TestAlias")


@pytest.mark.parametrize("alias", ["TestAlias" * 30, ""])
def test_generic_list__add_alias__alias_invalid__error(
    alias,
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)
    test_field = fd_factory.create_generic_list(elements=[test_element_1, test_element_2])

    with pytest.raises(RuntimeError):
        test_field.add_alias(element_id=test_element_1.id, alias=alias)


def test_generic_list__create_directly__add_alias__element_doesnt_exist__error(
    value,
    confidence,
    source_bbox_coordinates,
    source_table_coordinates,
    fd_factory,
):
    test_element_1 = fd_factory.create_string(value, [source_bbox_coordinates], confidence)
    test_element_2 = fd_factory.create_string(value, [source_table_coordinates], confidence)

    with pytest.raises(RuntimeError):
        GenericList(elements=[test_element_1, test_element_2], aliases={EntityId(): "test_alias"})
