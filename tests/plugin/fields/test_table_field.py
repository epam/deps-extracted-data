from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields.descriptions import TableDescription


def test_table_field__string_column(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", field_name)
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

    assert plugin.table_field.name == field_name
    assert plugin.table_field.description == table_description_with_string_column
    assert not plugin.table_field.required

    (
        plugin.table_field.add_extracted_data()
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.table_fields) == 1


def test_table_field__epmty_description(source_bbox_coordinates, test_table_cell_coordinates, entity_id):
    field_name = "Table field"

    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", field_name)
        .build()
    )

    assert plugin.table_field.name == field_name
    assert plugin.table_field.description == TableDescription()

    (
        plugin.table_field.add_extracted_data()
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates(source_bbox_coordinates)
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.table_fields) == 1


def test_table_field__required():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", "Table field", required=True)
        .build()
    )

    assert plugin.table_field.required


def test_table_field__confidential():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", "Table field")
        .as_confidential()
        .build()
    )

    assert plugin.table_field.confidential


def test_table_field__readonly():
    plugin = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", "Table field")
        .as_read_only()
        .build()
    )

    assert plugin.table_field.read_only


def test_table_field__with_group_successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", field_name)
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
        plugin.table_field.add_extracted_data()
        .with_group(1, "group_name")
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )
    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].elements[0] == extracted_data.table_fields[0].data.id()
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1


def test_table_field__with_two_groups_successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", field_name)
    )

    for column_description in table_description_with_string_column.column_descriptions:
        plugin_builder.with_string_column(
            column_description.title,
            char_type=column_description.type_description.char_type,
            char_whitelist=column_description.type_description.char_whitelist,
            char_blacklist=column_description.type_description.char_blacklist,
        )

    plugin_builder.with_string_column("deps-title")
    plugin = plugin_builder.build()

    (
        plugin.table_field.add_extracted_data()
        .with_group(1, "group_name")
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )
    (
        plugin.table_field.add_extracted_data()
        .with_group(2, "group_name_2")
        .with_columns([0.2, 0.6])
        .with_rows([0.2, 0.6])
        .with_cells([("Content2", 0.1, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 2
    assert extracted_data.groups[0].elements[0] == extracted_data.table_fields[0].data.id()
    assert extracted_data.groups[1].elements[0] == extracted_data.table_fields[1].data.id()
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1
    assert extracted_data.groups[1].name == "group_name_2"
    assert extracted_data.groups[1].order == 2


def test_table_field__with_same_group_successful(
    source_bbox_coordinates,
    source_table_coordinates,
    table_description_with_string_column,
    test_table_cell_coordinates,
    entity_id,
):
    field_name = "Table field"

    plugin_builder = (
        PluginBuilder.with_name("Test")
        .with_language("eng")
        .with_engine("TESSERACT")
        .with_table("table_field", field_name)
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
        plugin.table_field.add_extracted_data()
        .with_group(1, "group_name")
        .with_columns([0.1, 0.5])
        .with_rows([0.1, 0.5])
        .with_cells([("Content", 0.7, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )
    (
        plugin.table_field.add_extracted_data()
        .with_group(1, "group_name")
        .with_columns([0.2, 0.6])
        .with_rows([0.2, 0.6])
        .with_cells([("Content2", 0.1, test_table_cell_coordinates, [source_bbox_coordinates], entity_id())])
        .with_coordinates([source_table_coordinates])
        .build()
    )

    extracted_data = plugin.make_extracted_data(document_id=1)

    assert len(extracted_data.groups) == 1
    assert extracted_data.groups[0].elements[0] == extracted_data.table_fields[0].data.id()
    assert extracted_data.groups[0].elements[1] == extracted_data.table_fields[1].data.id()
    assert extracted_data.groups[0].name == "group_name"
    assert extracted_data.groups[0].order == 1
