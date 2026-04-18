from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.constants import CharType
from deps_extracted_data import EntityId, SourceBboxCoordinates, Bbox, TableCellCoordinates
from deps_extracted_data.model.extracted_data.data_types import CheckboxValue


if __name__ == "__main__":
    plugin = (
        PluginBuilder
        .with_name("Falcons")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_description("example plugin")
        .with_image_transformations(["blurring"])
        .with_key_value_pair("kv_pair_1", "Key-value pair 1", required=True)
            .with_string_key(char_type=CharType.NUMERIC)
            .with_string_value(char_type=CharType.NUMERIC)
        .with_string("string_1", "String 1")
            .with_description(char_type=CharType.NUMERIC, char_blacklist="125")
        .with_key_value_pair("kv_pair_2", "Key-value pair 2")
            .with_string_key(char_blacklist="qwerty")
            .with_enum_value(options=["a", "b", "c"])
        .with_key_value_pair("kv_pair_3", "Key-value pair 3", required=True)
            .with_enum_key(options=["e", "n", "l"])
            .with_checkbox_value()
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

    print(type(plugin))

    coordinates = SourceBboxCoordinates("qwerty", [Bbox(.1, .2, .3, .4)])
    table_cell_coords = TableCellCoordinates(column=1, row=2, column_span=3, row_span=4)

    plugin.string_list_1\
        .add_extracted_data()\
            .with_element()\
                .with_value("abc") \
                .with_confidence(0.5)\
                .with_coordinates([coordinates]) \
                .with_alias("First string alias.") \
            .with_element() \
                .with_value("qwerty") \
                .with_confidence(0.8) \
                .with_coordinates([coordinates]) \
            .with_element() \
                .with_value("jnvkfe")\
                .with_confidence(0.9) \
                .with_coordinates([coordinates]) \
                .with_alias("Third string alias.") \
        .build()

    plugin.checkbox_list_1\
        .add_extracted_data() \
            .with_element() \
                .with_value(CheckboxValue.CHECKED) \
                .with_coordinates([coordinates]) \
            .with_element() \
                .with_value(CheckboxValue.UNCHECKED) \
                .with_coordinates([coordinates]) \
                .with_alias("Second checkbox alias.") \
            .with_element() \
                .with_value(CheckboxValue.CHECKED) \
                .with_coordinates([coordinates]) \
        .build()

    plugin.enum_list_1\
        .add_extracted_data()\
            .with_element()\
                .with_value("en1") \
                .with_confidence(1.0) \
                .with_coordinates([coordinates]) \
            .with_element() \
                .with_value("en1") \
                .with_confidence(1.0) \
                .with_coordinates([coordinates]) \
                .with_alias("Second enum alias.") \
        .build()

    plugin.kv_pair_list_1\
        .add_extracted_data()\
            .with_element() \
                .with_key("k") \
                .with_value("v") \
                    .with_coordinates([coordinates]) \
                .with_alias("First kv alias.") \
            .with_element() \
                .with_key("m") \
                    .with_coordinates([coordinates]) \
                .with_value("n") \
                    .with_coordinates([coordinates]) \
                .with_alias("Second kv alias.") \
        .build()

    plugin.table_list_1\
        .add_extracted_data()\
            .with_element() \
                .with_columns([0.1, 0.5]) \
                .with_rows([0.1, 0.5]) \
                .with_cells([("Content 1", 0.7, table_cell_coords, [coordinates], EntityId("1"))]) \
                .with_coordinates(coordinates) \
                .with_alias("Table alias 1.") \
            .with_element() \
                .with_columns([0.1, 0.5]) \
                .with_rows([0.1, 0.5]) \
                .with_cells([("Content 2", 0.7, table_cell_coords, [coordinates], EntityId("1"))]) \
                .with_coordinates(coordinates) \
        .build()


    plugin.for_field("string_1")\
        .add_extracted_data()\
            .with_value("09")\
            .with_confidence(1.0)\
            .with_coordinates([coordinates])\
        .build()

    plugin.enum_1\
        .add_extracted_data() \
            .with_value("qwerty_enum") \
            .with_confidence(1.0) \
            .with_coordinates([coordinates]) \
        .build()

    plugin.kv_pair_1\
        .add_extracted_data()\
            .with_key("k")\
                .with_coordinates([coordinates])\
            .with_value("v") \
                .with_coordinates([coordinates]) \
        .build()

    plugin.kv_pair_2\
        .add_extracted_data() \
            .with_key("X") \
                .with_coordinates([coordinates]) \
            .with_value("Y") \
                .with_coordinates([coordinates]) \
        .build()

    plugin.kv_pair_3 \
        .add_extracted_data() \
            .with_key("n") \
                .with_coordinates([coordinates]) \
            .with_value(CheckboxValue.CHECKED) \
                .with_coordinates([coordinates]) \
        .build()

    plugin.checkbox_1\
        .add_extracted_data() \
            .with_value(CheckboxValue.CHECKED) \
            .with_coordinates([coordinates]) \
        .build()

    plugin.table_1\
        .add_extracted_data()\
            .with_columns([0.1, 0.5])\
            .with_rows([0.1, 0.5])\
            .with_cells([("Content", 0.7, table_cell_coords, [coordinates], EntityId("1"))])\
            .with_coordinates(coordinates)\
        .build()

    plugin.date_1\
        .add_extracted_data()\
            .with_value("23.10.2020")\
            .with_confidence(0.8)\
            .with_coordinates([coordinates])\
        .build()

    extracted_data = plugin.make_extracted_data(document_id=1)

    print(extracted_data.events)

    for string in extracted_data.string_fields:
        print(f"String - {string.data.value}")

    for key_value_pair in extracted_data.key_value_pair_fields:
        print(f"Key-value pair - {key_value_pair.data.key.value, key_value_pair.data.value.value}")

    for checkbox in extracted_data.checkbox_fields:
        print(f"Checkbox - {checkbox.data.value}")

    for table in extracted_data.table_fields:
        print(f"Table - {table.data.cells[0].value}")

    for string_list in extracted_data.string_list_fields:
        print(f"String list {string_list.field_code}")
        for string in string_list.data.elements:
            print(f"   String - {string.value}, confidence - {string.confidence}, Alias - {string_list.data.aliases.get(string.id)}")


    for checkbox_list in extracted_data.checkbox_list_fields:
        print(f"Checkbox list {checkbox_list.field_code}")
        for checkbox in checkbox_list.data.elements:
            print(f"   Checkbox - {checkbox.value}, Alias - {checkbox_list.data.aliases.get(checkbox.id)}")

    for kv_pair_list in extracted_data.key_value_pair_list_fields:
        print(f"Key-value pair list {kv_pair_list.field_code}")
        for kv_pair in kv_pair_list.data.elements:
            print(f"   Key-value pair - {kv_pair.key.value, kv_pair.value.value}, Alias - {kv_pair_list.data.aliases.get(kv_pair.id)}")

    for table_list in extracted_data.table_list_fields:
        print(f"Table list {table_list.field_code}")
        for table in table_list.data.elements:
            print(f"   Table - {table.cells[0].value}, Aliases - {table_list.data.aliases.get(table.id)}")

    plugin.for_field("string_1") \
        .add_extracted_data() \
        .with_value("09") \
        .with_confidence(1.0) \
        .with_coordinates([coordinates]) \
        .build()

    extracted_data = plugin.make_extracted_data(document_id=2)

    print(extracted_data.events)

    for string in extracted_data.string_fields:
        print(f"String - {string.data.value}")
