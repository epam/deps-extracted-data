# type: ignore

import logging
from typing import Iterable, Optional

from ..default_confidence import NULL_CONFIDENCE
from .entity_id import EntityId
from .generic_data import *
from .generic_list import *
from .key_value_pair import *
from .source_coordinates import *
from .table import *

__all__ = ["FieldDataFactory"]


class FieldDataFactory:
    def __init__(self) -> None:
        self._logger = logging.getLogger(self.__class__.__name__)

    def create_string(
        self,
        value: str,
        coordinates: Optional[Coordinates] = None,
        confidence: float = NULL_CONFIDENCE,
    ) -> GenericData[str]:
        if not isinstance(value, str):
            self._logger.debug("Wrong value type for string (%s)", type(value))
            raise RuntimeError(f"Wrong value type for string ({type(value)})")

        builder = GenericDataBuilder[str](value_types=(str,)).with_value(value).with_confidence(confidence)

        if coordinates is not None:
            builder.with_coordinates(coordinates)

        return builder.build()

    def create_checkbox(
        self,
        value: CheckboxValue,
        coordinates: Optional[Coordinates] = None,
        confidence: float = NULL_CONFIDENCE,
    ) -> GenericData[CheckboxValue]:
        if not isinstance(value, CheckboxValue):
            self._logger.debug("Wrong value type for checkbox (%s)", type(value))
            raise RuntimeError(f"Wrong value type for checkbox ({type(value)})")

        builder = (
            GenericDataBuilder[CheckboxValue](value_types=(CheckboxValue,))
            .with_value(value)
            .with_confidence(confidence)
        )

        if coordinates is not None:
            builder.with_coordinates(coordinates)

        return builder.build()

    def create_key_value_pair(
        self,
        key: GenericData,
        value: GenericData,
        id_: Optional[EntityId] = None,
    ) -> KeyValuePair:
        return KeyValuePair(id_=id_, key=key, value=value)

    def create_table_meta(self, chunks_total: int, rows_total: int, list_index: int) -> TableMeta:
        return TableMeta(chunks_total, rows_total, list_index)

    def create_table(
        self,
        columns: Iterable[float],
        rows: Iterable[float],
        cells: Iterable[RawCell],
        coordinates: Optional[TableCoordinates] = None,
        meta: Optional[TableMeta] = None,
        paginated_rows: Optional[list[list[float]]] = None,
        id_: Optional[EntityId] = None,
    ) -> Table:
        builder = (
            TableBuilder()  # noqa: WPS221
            ._with_id(id_)
            .with_columns(columns)
            .with_rows(rows)
            .with_cells(cells)
            .with_meta(meta)
            .with_paginated_rows(paginated_rows)
        )

        if coordinates is not None:
            builder.with_coordinates(coordinates)

        return builder.build()

    def create_generic_list(
        self,
        elements: Iterable[ElementType],
        aliases: Optional[dict[EntityId, str]] = None,
    ) -> GenericList[ElementType]:
        gl = GenericList()
        for element in elements:
            gl.add_element(element, alias=aliases.get(element.id) if aliases else None)

        return gl
