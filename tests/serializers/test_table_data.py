from deps_extracted_data.model import TableCell, TableColumn, TableMeta, TableRow
from deps_extracted_data.serializers import (
    SerializedTableCell,
    SerializedTableColumn,
    SerializedTableFieldData,
    SerializedTableMeta,
    SerializedTableRow,
)


def test_serialized_table_row():
    table_row = TableRow(y=0.12)
    serialized_table_row = SerializedTableRow.from_model(table_row)
    deserialized_table_row = serialized_table_row.to_model()

    assert deserialized_table_row == table_row


def test_serialized_table_column():
    table_column = TableColumn(x=0.23)
    serialized_table_column = SerializedTableColumn.from_model(table_column)
    deserialized_table_column = serialized_table_column.to_model()

    assert deserialized_table_column == table_column


def test_serialized_table_meta():
    table_meta = TableMeta(chunks_total=12, rows_total=13)
    serialized_table_meta = SerializedTableMeta.from_model(table_meta)
    deserialized_table_meta = serialized_table_meta.to_model()

    assert deserialized_table_meta == table_meta


def test_serialized_table_cell(source_bbox_coordinates, test_table_cell_coordinates):
    table_cell = TableCell.with_bbox_coordinates(
        value="abc", table_cell_coordinates=test_table_cell_coordinates, coordinates=[source_bbox_coordinates]
    )
    serialized_table_cell = SerializedTableCell.from_model(table_cell)
    deserialized_table_cell = serialized_table_cell.to_model()

    assert deserialized_table_cell == table_cell


def test_serialized_table_data(extracted_table):
    serialized_table_data = SerializedTableFieldData.from_model(extracted_table.data)
    deserialized_table_data = serialized_table_data.to_model()

    assert deserialized_table_data == extracted_table.data
