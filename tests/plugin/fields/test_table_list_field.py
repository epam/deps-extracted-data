from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import TableDescription


def test_table_list_field__string_column(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table list field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
    )

    for column_description in table_description_with_string_column.column_descriptions:
        plugin_builder.with_string_column(
            column_description.title,
            char_type=column_description.type_description.char_type,
            char_whitelist=column_description.type_description.char_whitelist,
            char_blacklist=column_description.type_description.char_blacklist,
            display_char_limit=column_description.type_description.display_char_limit,
        )

    plugin = plugin_builder.build()

    assert plugin.table_list.name == field_name
    assert plugin.table_list.description == table_description_with_string_column
    assert not plugin.table_list.required

    (
        plugin.table_list.add_extracted_data()
        .with_element()
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_columns([0.4, 0.5])
        .with_rows([0.1, 0.3])
        .with_cells([("Test", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.table_list_fields) == 1
    assert len(extracted_data.table_list_fields[0].data.elements) == 2


def test_table_list_field__epmty_description():
    field_name = "Table list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
        .build()
    )

    assert plugin.table_list.name == field_name
    assert plugin.table_list.description == TableDescription()


def test_table_list_field__required():
    field_name = "Table list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name, required=True)
        .build()
    )

    assert plugin.table_list.required


def test_table_list_field__confidential():
    field_name = "Table list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
        .as_confidential()
        .build()
    )

    assert plugin.table_list.confidential


def test_table_list_field__readonly():
    field_name = "Table list field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
        .as_read_only()
        .build()
    )

    assert plugin.table_list.read_only


def test_table_list_field__with_group__successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table list field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
    )

    for column_description in table_description_with_string_column.column_descriptions:
        plugin_builder.with_string_column(
            column_description.title,
            char_type=column_description.type_description.char_type,
            char_whitelist=column_description.type_description.char_whitelist,
            char_blacklist=column_description.type_description.char_blacklist,
        )

    plugin = plugin_builder.build()

    (
        plugin.table_list.add_extracted_data()
        .with_element()
        .with_group(1, "group_name")
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0]._elements[0] == extracted_data.table_list_fields[0].data._elements[0].id()


def test_table_list_field__with_group_for_one_element__successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table list field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
    )

    for column_description in table_description_with_string_column.column_descriptions:
        plugin_builder.with_string_column(
            column_description.title,
            char_type=column_description.type_description.char_type,
            char_whitelist=column_description.type_description.char_whitelist,
            char_blacklist=column_description.type_description.char_blacklist,
        )

    plugin = plugin_builder.build()
    (
        plugin.table_list.add_extracted_data()
        .with_element()
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_group(1, "group_name")
        .with_columns([0.4, 0.5])
        .with_rows([0.1, 0.3])
        .with_cells([("Test", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_columns([0.35, 0.64])
        .with_rows([0.1, 0.3])
        .with_cells([("Greek", 0.6, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )
    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[0]._elements[0] == extracted_data.table_list_fields[0].data._elements[1].id()


def test_table_list_field__with_same_group__successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table list field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
    )

    for column_description in table_description_with_string_column.column_descriptions:
        plugin_builder.with_string_column(
            column_description.title,
            char_type=column_description.type_description.char_type,
            char_whitelist=column_description.type_description.char_whitelist,
            char_blacklist=column_description.type_description.char_blacklist,
        )

    plugin = plugin_builder.build()
    (
        plugin.table_list.add_extracted_data()
        .with_element()
        .with_group(1, "group_name")
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_group(1, "group_name")
        .with_columns([0.4, 0.5])
        .with_rows([0.1, 0.3])
        .with_cells([("Test", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_columns([0.35, 0.64])
        .with_rows([0.1, 0.3])
        .with_cells([("Greek", 0.6, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )
    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1
    assert len(extracted_data.groups[0]._elements) == 2
    assert extracted_data.groups[0]._elements[0] == extracted_data.table_list_fields[0].data._elements[0].id()
    assert extracted_data.groups[0]._elements[1] == extracted_data.table_list_fields[0].data._elements[1].id()


def test_table_list_field__with_different_groups__successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table list field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table_list("table_list", field_name)
    )

    for column_description in table_description_with_string_column.column_descriptions:
        plugin_builder.with_string_column(
            column_description.title,
            char_type=column_description.type_description.char_type,
            char_whitelist=column_description.type_description.char_whitelist,
            char_blacklist=column_description.type_description.char_blacklist,
        )

    plugin = plugin_builder.build()
    (
        plugin.table_list.add_extracted_data()
        .with_element()
        .with_group(1, "group_name")
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_group(2, "second_name")
        .with_columns([0.4, 0.5])
        .with_rows([0.1, 0.3])
        .with_cells([("Test", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .with_element()
        .with_group(1, "group_name")
        .with_columns([0.35, 0.64])
        .with_rows([0.1, 0.3])
        .with_cells([("Greek", 0.6, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )
    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[1].name == "second_name"
    assert extracted_data.groups[1].order == 2
    assert len(extracted_data.groups[0]._elements) == 2
    assert len(extracted_data.groups[1]._elements) == 1
    assert extracted_data.groups[0]._elements[0] == extracted_data.table_list_fields[0].data._elements[0].id()
    assert extracted_data.groups[0]._elements[1] == extracted_data.table_list_fields[0].data._elements[2].id()
    assert extracted_data.groups[1]._elements[0] == extracted_data.table_list_fields[0].data._elements[1].id()
