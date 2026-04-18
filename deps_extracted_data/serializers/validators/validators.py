from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from deps_extracted_data.serializers.base import SerializedTableCell

__all__ = ["check_unique_cell_table_coordinates"]


def check_unique_cell_table_coordinates(cells: list["SerializedTableCell"]) -> list["SerializedTableCell"]:
    unique_table_cell_coordinates = {
        tuple(el for _, el in cell.table_cell_coordinates.model_dump().items()) for cell in cells  # noqa: WPS221
    }
    if len(cells) == len(unique_table_cell_coordinates):
        return cells
    raise ValueError(
        "Some table_cell_coordinates in cells field are the same. Cells must containt unique table_cell_coordinates."
    )
