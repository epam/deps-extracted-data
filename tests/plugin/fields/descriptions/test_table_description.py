import pytest

from deps_extracted_data.model.plugin.fields.descriptions import (
    StringDescription,
    TableColumnDescription,
    TableDescription,
)


def test_column_description():
    title = "Col1"
    column_description = TableColumnDescription(title=title)

    assert column_description.type_description == StringDescription()
    assert column_description.title == title

    type_description = StringDescription(char_blacklist="123")

    column_description = TableColumnDescription(title=title, type_description=type_description)

    assert column_description.type_description == type_description


def test_column_description__wrong_type_description(enum_description):
    with pytest.raises(TypeError):
        TableColumnDescription(title="abc", type_description=enum_description)


def test_table_description():
    table_description = TableDescription()

    assert table_description.column_descriptions == []

    column_descriptions = [TableColumnDescription("Col1"), TableColumnDescription("Col2")]

    table_description = TableDescription(column_descriptions=column_descriptions)

    assert table_description.column_descriptions == column_descriptions
