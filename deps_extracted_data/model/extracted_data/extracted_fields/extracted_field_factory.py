# type: ignore

import logging
from typing import Iterable, Optional

from ..data_types import *
from ..default_confidence import NULL_CONFIDENCE
from .extracted_field import *

__all__ = ["ExtractedFieldFactory"]


class ExtractedFieldFactory:
    def __init__(self) -> None:
        self._logger = logging.getLogger(self.__class__.__name__)

        self._field_data_factory = FieldDataFactory()

    def create_string(
        self,
        field_code: str,
        value: str,
        coordinates: Optional[Coordinates] = None,
        confidence: float = NULL_CONFIDENCE,
    ) -> ExtractedField[GenericData[str]]:
        self._logger.debug("Creating string with code: %s and value: %s", field_code, value)

        return ExtractedField[GenericData[str]](
            field_code,
            self._field_data_factory.create_string(value, coordinates, confidence),
        )

    def create_checkbox(
        self,
        field_code: str,
        value: CheckboxValue,
        coordinates: Coordinates,
        confidence: float = NULL_CONFIDENCE,
    ) -> ExtractedField[GenericData[CheckboxValue]]:
        self._logger.debug("Creating checkbox with code: %s and value: %s", field_code, value)

        return ExtractedField[GenericData[CheckboxValue]](
            field_code,
            self._field_data_factory.create_checkbox(value, coordinates, confidence),
        )

    def create_key_value_pair(
        self, field_code: str, key: GenericData, value: GenericData
    ) -> ExtractedField[KeyValuePair]:
        self._logger.debug("Creating key value pair with key: %s and value: %s", key.value, value.value)
        return ExtractedField(field_code, self._field_data_factory.create_key_value_pair(key, value))

    def create_table(
        self,
        field_code: str,
        columns: Iterable[float],
        rows: Iterable[float],
        cells: Iterable[RawCell],
        coordinates: TableCoordinates,
        meta: Optional[TableMeta] = None,
        paginated_rows: Optional[list[list[float]]] = None,
    ) -> ExtractedField[Table]:
        self._logger.debug("Creating table")

        return ExtractedField(
            field_code,
            self._field_data_factory.create_table(
                columns,
                rows,
                cells,
                coordinates,
                meta,
                paginated_rows,
            ),
        )

    def create_string_list(
        self,
        field_code: str,
        elements: Iterable[GenericData[str]],
        aliases: Optional[dict[EntityId, str]] = None,
    ) -> ExtractedField[GenericList[GenericData[str]]]:
        self._logger.debug("Creating string list")

        return ExtractedField(
            field_code,
            self._field_data_factory.create_generic_list(elements=elements, aliases=aliases),
        )

    def create_checkbox_list(
        self,
        field_code: str,
        elements: Iterable[GenericData[bool]],
        aliases: Optional[dict[EntityId, str]] = None,
    ) -> ExtractedField[GenericList[GenericData[bool]]]:
        self._logger.debug("Creating checkbox list")

        return ExtractedField(
            field_code,
            self._field_data_factory.create_generic_list(elements=elements, aliases=aliases),
        )

    def create_key_value_pair_list(
        self,
        field_code: str,
        elements: Iterable[KeyValuePair],
        aliases: Optional[dict[EntityId, str]] = None,
    ) -> ExtractedField[GenericList[KeyValuePair]]:
        self._logger.debug("Creating key value pair list")

        return ExtractedField(
            field_code,
            self._field_data_factory.create_generic_list(elements=elements, aliases=aliases),
        )

    def create_table_list(
        self,
        field_code: str,
        elements: Iterable[Table],
        aliases: Optional[dict[EntityId, str]] = None,
    ) -> ExtractedField[GenericList[Table]]:
        self._logger.debug("Creating table list")

        return ExtractedField(
            field_code,
            self._field_data_factory.create_generic_list(elements=elements, aliases=aliases),
        )
