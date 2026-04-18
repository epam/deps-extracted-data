import pytest

from deps_extracted_data import (
    Bbox,
    CheckboxValue,
    EntityId,
    SourceBboxCoordinates,
    TableCellCoordinates,
)
from deps_extracted_data.constants import CharType
from deps_extracted_data.model.plugin import PluginBuilder

coordinates = SourceBboxCoordinates("qwerty", [Bbox(0.1, 0.2, 0.3, 0.4)])
table_cell_coords = TableCellCoordinates(column=0, row=0, column_span=1, row_span=1)


@pytest.fixture
def plugin():
    return (
        PluginBuilder.with_name("Falcons")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_key_value_pair("kv_pair_1", "Key-value pair 1", required=True)
        .with_string_key(char_type=CharType.NUMERIC)
        .with_string_value(char_type=CharType.NUMERIC)
        .with_string("string_1", "String 1")
        .with_description(char_type=CharType.NUMERIC, char_blacklist="125")
        .with_checkbox("checkbox_1", "Checkbox 1")
        .with_table("table_1", "Table 1")
        .with_string_column("Col1", char_type=CharType.NUMERIC)
        .with_string_column("Col2", char_whitelist="12er")
        .with_string_list("string_list_1", "String list 1")
        .with_description(char_type=CharType.NUMERIC, char_blacklist="125")
        .with_checkbox_list("checkbox_list_1", "Checkbox list 1")
        .with_key_value_pair_list("kv_pair_list_1", "Key-value pair list 1")
        .with_string_key(char_blacklist="qwerty")
        .with_enum_value(options=["a", "b", "c"])
        .with_table_list("table_list_1", "Table list 1", required=True)
        .with_string_column("Col1", char_type=CharType.NUMERIC)
        .with_string_column("Col2", char_whitelist="12er")
        .with_enum("enum_1", "Enum 1")
        .with_description(options=["1", "qwerty", "abc"])
        .with_enum_list("enum_list_1", "Enum list 1")
        .with_description(options=["f", "n", "m"])
        .with_date("date_1", "Date field 1")
        .with_description(format="%d.%m.%Y")
        .build()
    )


@pytest.fixture
def string_list_1(plugin):
    plugin.string_list_1.add_extracted_data().with_element().with_value("abc").with_confidence(0.5).with_coordinates(
        [coordinates]
    ).with_element().with_value("qwerty").with_confidence(0.8).with_coordinates(
        [coordinates]
    ).with_element().with_value(
        "jnvkfe"
    ).with_confidence(
        0.9
    ).with_coordinates(
        [coordinates]
    ).build()


@pytest.fixture
def checkbox_list_1(plugin):
    plugin.checkbox_list_1.add_extracted_data().with_element().with_value(CheckboxValue.CHECKED).with_coordinates(
        [coordinates]
    ).with_element().with_value(CheckboxValue.UNCHECKED).with_coordinates([coordinates]).with_element().with_value(
        CheckboxValue.CHECKED
    ).with_coordinates(
        [coordinates]
    ).build()


@pytest.fixture
def enum_list_1(plugin):
    plugin.enum_list_1.add_extracted_data().with_element().with_value("en1").with_confidence(1.0).with_coordinates(
        [coordinates]
    ).with_element().with_value("en1").with_confidence(1.0).with_coordinates([coordinates]).build()


@pytest.fixture
def kv_pair_list_1(plugin):
    plugin.kv_pair_list_1.add_extracted_data().with_element().with_key("k").with_value("v").with_coordinates(
        [coordinates]
    ).with_element().with_key("m").with_coordinates([coordinates]).with_value("n").with_coordinates(
        [coordinates]
    ).build()


@pytest.fixture
def table_list_1(plugin):
    plugin.table_list_1.add_extracted_data().with_element().with_columns([0.1, 0.5]).with_rows([0.1, 0.5]).with_cells(
        [("Content 1", 0.7, table_cell_coords, [coordinates], EntityId("2"))]
    ).with_coordinates(coordinates).with_element().with_columns([0.1, 0.5]).with_rows([0.1, 0.5]).with_cells(
        [("Content 2", 0.7, table_cell_coords, [coordinates], EntityId("2"))]
    ).with_coordinates(
        coordinates
    ).build()


@pytest.fixture
def string_1(plugin):
    plugin.for_field("string_1").add_extracted_data().with_value("09").with_confidence(1.0).with_coordinates(
        [coordinates]
    ).build()


@pytest.fixture
def enum_1(plugin):
    plugin.enum_1.add_extracted_data().with_value("qwerty_enum").with_confidence(1.0).with_coordinates(
        [coordinates]
    ).build()


@pytest.fixture
def kv_pair_1(plugin):
    plugin.kv_pair_1.add_extracted_data().with_key("k").with_coordinates([coordinates]).with_value(
        "v"
    ).with_coordinates([coordinates]).build()


@pytest.fixture
def checkbox_1(plugin):
    plugin.checkbox_1.add_extracted_data().with_value(CheckboxValue.CHECKED).with_coordinates([coordinates]).build()


@pytest.fixture
def table_1(plugin):
    plugin.table_1.add_extracted_data().with_columns([0.1, 0.5]).with_rows([0.1, 0.5]).with_cells(
        [("Content", 0.7, table_cell_coords, [coordinates], EntityId("1"))]
    ).with_coordinates(coordinates).build()


@pytest.fixture
def date_1(plugin):
    plugin.date_1.add_extracted_data().with_value("23.10.2020").with_confidence(0.8).with_coordinates(
        [coordinates]
    ).build()
