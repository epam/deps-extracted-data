# type: ignore

from random import choice, randint, uniform
from typing import Callable
from uuid import uuid4

import pytest

from deps_extracted_data import *
from deps_extracted_data.constants import CharType
from deps_extracted_data.model.plugin import PluginBuilder
from deps_extracted_data.model.plugin.fields import *
from deps_extracted_data.model.plugin.fields.descriptions import *


@pytest.fixture
def float_coordinates_factory():
    return lambda: (uniform(0.0, 0.7), uniform(0.0, 0.7), uniform(0.0, 0.2), uniform(0.0, 0.2))


@pytest.fixture
def float_coordinates():
    return uniform(0.0, 0.7), uniform(0.0, 0.7), uniform(0.0, 0.2), uniform(0.0, 0.2)


@pytest.fixture
def bbox_factory(float_coordinates_factory):
    return lambda: Bbox(*float_coordinates_factory())


@pytest.fixture
def test_bbox(float_coordinates):
    return Bbox(*float_coordinates)


@pytest.fixture
def source_id_factory():
    return lambda: uuid4().hex


@pytest.fixture
def test_source_id():
    return uuid4().hex


@pytest.fixture
def test_source_coordinates_factory(test_source_id_factory):
    return lambda: SourceId(test_source_id_factory())


@pytest.fixture
def test_source_coordinates(test_source_id):
    return SourceId(test_source_id)


@pytest.fixture
def source_bbox_coordinates_factory(source_id_factory, bbox_factory):
    return lambda: SourceBboxCoordinates(source_id_factory(), [bbox_factory()])


@pytest.fixture
def source_bbox_coordinates(test_source_id, test_bbox):
    return SourceBboxCoordinates(test_source_id, [test_bbox])


@pytest.fixture
def int_coordinates_factory():
    return lambda: randint(0, 100), randint(0, 100)


@pytest.fixture
def int_coordinates():
    return randint(0, 100), randint(0, 100)


@pytest.fixture
def entity_id():
    return lambda: EntityId()


@pytest.fixture
def test_table_cell_coordinates(int_coordinates):
    return TableCellCoordinates(column=0, row=0, column_span=1, row_span=1)


@pytest.fixture
def test_cell_coordinates_factory(int_coordinates_factory):
    return lambda: CellCoordinates(*int_coordinates_factory())


@pytest.fixture
def test_cell_coordinates(int_coordinates):
    return CellCoordinates(*int_coordinates)


@pytest.fixture
def test_cell_range_factory(test_cell_coordinates_factory):
    return lambda: CellRange.with_end(test_cell_coordinates_factory(), test_cell_coordinates_factory())


@pytest.fixture
def test_cell_range(test_cell_coordinates):
    return CellRange.with_end(test_cell_coordinates, test_cell_coordinates)


@pytest.fixture
def source_table_coordinates_factory(source_id_factory, test_cell_range_factory):
    return lambda: SourceTableCoordinates(source_id_factory(), [test_cell_range_factory()])


@pytest.fixture
def source_table_coordinates(test_source_id, test_cell_range):
    return SourceTableCoordinates(test_source_id, [test_cell_range])


@pytest.fixture
def test_char_range_factory():
    return lambda: CharRange(randint(0, 100), randint(0, 100))


@pytest.fixture
def test_char_range():
    begin = randint(0, 100)
    end = randint(begin, 100)
    return CharRange(begin, end)


@pytest.fixture
def source_text_coordinates_factory(source_id_factory, char_range_factory):
    return lambda: SourceTextCoordinates(source_id_factory(), [char_range_factory()])


@pytest.fixture
def source_text_coordinates(test_source_id, test_char_range):
    return SourceTextCoordinates(test_source_id, [test_char_range])


@pytest.fixture
def value():
    return uuid4().hex


@pytest.fixture
def value_factory():
    return lambda: uuid4().hex


@pytest.fixture
def checkbox_value():
    return CheckboxValue.CHECKED


@pytest.fixture
def checkbox_value_factory():
    return lambda: choice(list(CheckboxValue))


@pytest.fixture
def confidence():
    return uniform(0.0, 1.0)


@pytest.fixture
def confidence_factory():
    return lambda: uniform(0.0, 1.0)


@pytest.fixture
def fd_factory():
    return FieldDataFactory()


@pytest.fixture
def field_code():
    return uuid4().hex


@pytest.fixture
def field_code_factory():
    return lambda: uuid4().hex


@pytest.fixture
def ef_factory():
    return ExtractedFieldFactory()


@pytest.fixture
def extracted_string(ef_factory: ExtractedFieldFactory, source_bbox_coordinates):
    return ef_factory.create_string(uuid4().hex, uuid4().hex, [source_bbox_coordinates], uniform(0.1, 0.9))


@pytest.fixture
def extracted_string_factory(
    ef_factory: ExtractedFieldFactory,
    source_bbox_coordinates_factory,
    field_code_factory,
    value_factory,
    confidence_factory,
):
    def build_fixture(**kwargs):
        build_args = {
            "field_code": field_code_factory(),
            "value": value_factory(),
            "coordinates": [source_bbox_coordinates_factory()],
            "confidence": confidence_factory(),
        }
        build_args.update(kwargs)
        return ef_factory.create_string(**build_args)

    return build_fixture


@pytest.fixture
def extracted_checkbox(ef_factory: ExtractedFieldFactory, source_bbox_coordinates):
    return ef_factory.create_checkbox(
        uuid4().hex,
        choice(list(CheckboxValue)),
        [source_bbox_coordinates],
        uniform(0.1, 0.9),
    )


@pytest.fixture
def extracted_checkbox_factory(
    ef_factory: ExtractedFieldFactory,
    source_bbox_coordinates_factory,
    field_code_factory,
    checkbox_value_factory,
    confidence_factory,
):
    def build_fixture(**kwargs):
        build_args = {
            "field_code": field_code_factory(),
            "value": checkbox_value_factory(),
            "coordinates": [source_bbox_coordinates_factory()],
            "confidence": confidence_factory(),
        }
        build_args.update(kwargs)
        return ef_factory.create_checkbox(**build_args)

    return build_fixture


@pytest.fixture
def extracted_key_value_pair(
    ef_factory: ExtractedFieldFactory,
    fd_factory: FieldDataFactory,
    source_bbox_coordinates,
):
    return ef_factory.create_key_value_pair(
        uuid4().hex,
        fd_factory.create_string(uuid4().hex, [source_bbox_coordinates], uniform(0.1, 0.9)),
        fd_factory.create_checkbox(choice(list(CheckboxValue)), [source_bbox_coordinates], uniform(0.1, 0.9)),
    )


@pytest.fixture
def extracted_key_value_pair_factory(
    ef_factory: ExtractedFieldFactory,
    fd_factory: FieldDataFactory,
    source_bbox_coordinates_factory,
    field_code_factory,
    value_factory,
    confidence_factory,
    extracted_string_factory,
    extracted_checkbox_factory,
):
    def build_fixture(**kwargs):
        field_code = kwargs.get("field_code", None) or field_code_factory()
        key = extracted_string_factory(**kwargs.get("key", {})).data
        value = extracted_checkbox_factory(**kwargs.get("value", {})).data

        return ef_factory.create_key_value_pair(field_code=field_code, key=key, value=value)

    return build_fixture


@pytest.fixture
def extracted_table(ef_factory: ExtractedFieldFactory, test_table_cell_coordinates, source_bbox_coordinates):
    return ef_factory.create_table(
        uuid4().hex,
        [uniform(0.1, 0.5)],
        [uniform(0.1, 0.5)],
        [(uuid4().hex, uniform(0.1, 0.5), test_table_cell_coordinates, [source_bbox_coordinates], None)],
        source_bbox_coordinates,
    )


@pytest.fixture
def extracted_table_factory(
    ef_factory: ExtractedFieldFactory,
    source_bbox_coordinates_factory,
    field_code_factory,
    value_factory,
    confidence_factory,
    extracted_string_factory,
    extracted_checkbox_factory,
    test_table_cell_coordinates,
):
    def build_fixture(**kwargs):
        field_code = kwargs.get("field_code") or field_code_factory()
        return ef_factory.create_table(
            field_code,
            [uniform(0.1, 0.5)],
            [uniform(0.1, 0.5)],
            [(uuid4().hex, uniform(0.1, 0.5), test_table_cell_coordinates, [source_bbox_coordinates_factory()], None)],
            source_bbox_coordinates_factory(),
        )

    return build_fixture


@pytest.fixture
def build_cols_rows():
    def _builder(n_cols: int = 3, n_rows: int = 3):
        cols = [TableColumn(x=i / n_cols) for i in range(n_cols)]
        rows = [TableRow(y=i / n_rows) for i in range(n_rows)]
        return cols, rows

    return _builder


@pytest.fixture
def make_cell():
    def _builder(
        value: str,
        col: int,
        row: int,
        cs: int = 1,
        rs: int = 1,
        conf: float = 0.9,
    ):
        return TableCell(
            value=value,
            confidence=conf,
            table_cell_coordinates=TableCellCoordinates(
                column=col,
                row=row,
                column_span=cs,
                row_span=rs,
            ),
        )

    return _builder


@pytest.fixture
def extracted_string_list(ef_factory: ExtractedFieldFactory, extracted_string):
    return ef_factory.create_string_list(uuid4().hex, [extracted_string.data])


@pytest.fixture
def aliases_factory():
    def build_fixture(list_of_fields, **kwargs):
        return {field.id: uuid4().hex for field in list_of_fields}

    return build_fixture


@pytest.fixture
def extracted_string_list_factory(
    ef_factory: ExtractedFieldFactory,
    extracted_string_factory,
    field_code_factory,
    aliases_factory,
):
    def build_fixture(**kwargs):
        field_code = kwargs.get("field_code") or field_code_factory()
        elements = [extracted_string_factory(field_code=field_code).data]
        aliases = aliases_factory(elements) if kwargs.get("with_aliases") else None

        return ef_factory.create_string_list(field_code=field_code, elements=elements, aliases=aliases)

    return build_fixture


@pytest.fixture
def extracted_checkbox_list(ef_factory: ExtractedFieldFactory, extracted_checkbox):
    return ef_factory.create_checkbox_list(uuid4().hex, [extracted_checkbox.data])


@pytest.fixture
def extracted_checkbox_list_factory(
    ef_factory: ExtractedFieldFactory, extracted_checkbox_factory, field_code_factory, aliases_factory
):
    def build_fixture(**kwargs):
        field_code = kwargs.get("field_code") or field_code_factory()
        elements = [extracted_checkbox_factory(field_code=field_code).data]
        aliases = aliases_factory(elements) if kwargs.get("with_aliases") else None
        return ef_factory.create_checkbox_list(
            field_code=field_code,
            elements=elements,
            aliases=aliases,
        )

    return build_fixture


@pytest.fixture
def extracted_key_value_pair_list(ef_factory: ExtractedFieldFactory, extracted_key_value_pair):
    return ef_factory.create_key_value_pair_list(uuid4().hex, [extracted_key_value_pair.data])


@pytest.fixture
def extracted_key_value_pair_list_factory(
    ef_factory: ExtractedFieldFactory,
    extracted_key_value_pair_factory,
    field_code_factory,
    aliases_factory,
):
    def build_fixture(**kwargs):
        field_code = kwargs.get("field_code") or field_code_factory()
        elements = [extracted_key_value_pair_factory(field_code=field_code).data]
        aliases = aliases_factory(elements) if kwargs.get("with_aliases") else None
        return ef_factory.create_key_value_pair_list(
            field_code=field_code,
            elements=elements,
            aliases=aliases,
        )

    return build_fixture


@pytest.fixture
def extracted_table_list(ef_factory: ExtractedFieldFactory, extracted_table):
    return ef_factory.create_table_list(uuid4().hex, [extracted_table.data])


@pytest.fixture
def extracted_table_list_factory(
    ef_factory: ExtractedFieldFactory, extracted_table_factory, field_code_factory, aliases_factory
):
    def build_fixture(**kwargs):
        field_code = kwargs.get("field_code") or field_code_factory()
        elements = [extracted_table_factory(field_code=field_code).data]
        aliases = aliases_factory(elements) if kwargs.get("with_aliases") else None
        return ef_factory.create_key_value_pair_list(
            field_code=field_code,
            elements=elements,
            aliases=aliases,
        )

    return build_fixture


@pytest.fixture
def document_id():
    return randint(0, 100)


@pytest.fixture
def test_extracted_data(document_id) -> ExtractedData:
    return ExtractedDataFactory.make_extracted_data(document_id)


@pytest.fixture
def test_extracted_data_with_fields(
    document_id,
    extracted_table,
    extracted_checkbox,
    extracted_key_value_pair,
    extracted_string,
    extracted_table_list,
    extracted_key_value_pair_list,
    extracted_checkbox_list,
    extracted_string_list,
):
    return ExtractedData(
        document_id=document_id,
        table_fields=[extracted_table],
        checkbox_fields=[extracted_checkbox],
        key_value_pair_fields=[extracted_key_value_pair],
        string_fields=[extracted_string],
        table_list_fields=[extracted_table_list],
        key_value_pair_list_fields=[extracted_key_value_pair_list],
        checkbox_list_fields=[extracted_checkbox_list],
        string_list_fields=[extracted_string_list],
    )


@pytest.fixture
def test_extracted_data_with_fields_and_aliases(
    test_extracted_data,
    extracted_string,
    extracted_string_list_factory,
) -> ExtractedData:
    test_extracted_data.add_string(extracted_string)
    test_extracted_data.add_string_list(extracted_string_list_factory(with_aliases=True))
    return test_extracted_data


@pytest.fixture
def enum_description():
    return EnumDescription(options=["a", "b", "c"])


@pytest.fixture
def string_description():
    return StringDescription(
        char_type=CharType.ALPHANUMERIC,
        char_whitelist="asdf",
        char_blacklist="276",
        display_char_limit=3,
    )


@pytest.fixture
def date_description():
    return DateDescription(
        format="%m/%d/%Y",
        display_char_limit=3,
    )


@pytest.fixture
def checkbox_description():
    return CheckboxDescription()


@pytest.fixture
def string_column_description(string_description):
    return TableColumnDescription("Test column", type_description=string_description)


@pytest.fixture
def table_description_with_string_column(string_column_description):
    return TableDescription(column_descriptions=[string_column_description, string_column_description])


@pytest.fixture
def key_value_pair_description(string_description):
    return KeyValuePairDescription(key_description=string_description, value_description=string_description)


@pytest.fixture
def string_plugin_field(string_description):
    return StringField(
        code="string_field",
        name="String field",
        required=True,
        confidential=True,
        read_only=True,
        description=string_description,
    )


@pytest.fixture
def string_list_plugin_field(string_description):
    return StringListField(
        code="string_list_field",
        name="String list field",
        required=True,
        confidential=True,
        read_only=True,
        description=string_description,
    )


@pytest.fixture
def enum_plugin_field(enum_description):
    return EnumField(
        code="enum_field",
        name="Enum field",
        required=True,
        confidential=True,
        read_only=True,
        description=enum_description,
    )


@pytest.fixture
def enum_list_plugin_field(enum_description):
    return EnumListField(
        code="enum_list_field",
        name="Enum list field",
        required=True,
        confidential=True,
        read_only=True,
        description=enum_description,
    )


@pytest.fixture
def checkbox_plugin_field():
    return CheckboxField(
        code="checkbox_field",
        name="Checkbox field",
        required=True,
        confidential=True,
        read_only=True,
    )


@pytest.fixture
def checkbox_list_plugin_field():
    return CheckboxListField(
        code="checkbox_list_field",
        name="Checkbox list field",
        required=True,
        confidential=True,
        read_only=True,
    )


@pytest.fixture
def table_plugin_field(table_description_with_string_column):
    return TableField(
        code="table_field",
        name="Table field",
        required=True,
        confidential=True,
        read_only=True,
        description=table_description_with_string_column,
    )


@pytest.fixture
def table_list_plugin_field(table_description_with_string_column):
    return TableListField(
        code="table_list_field",
        name="Table list field",
        required=True,
        confidential=True,
        read_only=True,
        description=table_description_with_string_column,
    )


@pytest.fixture
def key_value_pair_plugin_field(key_value_pair_description):
    return KeyValuePairField(
        code="kvp_field",
        name="Key-value pair field",
        required=True,
        confidential=True,
        read_only=True,
        description=key_value_pair_description,
    )


@pytest.fixture
def key_value_pair_list_plugin_field(key_value_pair_description):
    return KeyValuePairListField(
        code="kvp_list_field",
        name="Key-value pair list field",
        required=True,
        confidential=True,
        read_only=True,
        description=key_value_pair_description,
    )


@pytest.fixture
def plugin_fields(
    string_plugin_field,
    string_list_plugin_field,
    enum_plugin_field,
    enum_list_plugin_field,
    checkbox_plugin_field,
    checkbox_list_plugin_field,
    key_value_pair_plugin_field,
    key_value_pair_list_plugin_field,
    table_plugin_field,
    table_list_plugin_field,
):
    return [
        string_plugin_field,
        string_list_plugin_field,
        enum_plugin_field,
        enum_list_plugin_field,
        checkbox_plugin_field,
        checkbox_list_plugin_field,
        key_value_pair_plugin_field,
        key_value_pair_list_plugin_field,
        table_plugin_field,
        table_list_plugin_field,
    ]


@pytest.fixture
def image_transformations():
    return ["rotation", "blurring"]


@pytest.fixture
def plugin(plugin_fields, image_transformations):
    return (
        PluginBuilder.with_name("TestPlugin")
        .with_engine("TESSERACT")
        .with_language("en")
        .with_image_transformations(image_transformations)
        .with_fields(plugin_fields)
        .build()
    )
