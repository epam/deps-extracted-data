import logging
from typing import Any, Union

from ..data_types import (
    Bbox,
    GenericData,
    GenericList,
    KeyValuePair,
    SourceBboxCoordinates,
    Table,
)
from .generic_data import SimplifiedCoordinates, SimplifiedGenericData
from .key_value_pair import SimplifiedKeyValue
from .list_field import SimplifiedList
from .source_coordinates import SimplifiedBbox, SimplifiedSourceBboxCoordinates

AnyDict = dict[str, Any]


class SimplifiedDataFactory:
    def __init__(self):
        self.simplifiers = {
            GenericData: self._simplify_generic_data,
            KeyValuePair: self._simplify_key_value_pair,
            Table: self._simplify_table,
            GenericList: self._simplify_generic_list,
            Bbox: self._simplify_bbox,
            SourceBboxCoordinates: self._simplify_source_bbox_coordinates,
            type(None): self._none_simplifier,
            list: self._simplify_list,
        }
        self._logger = logging.getLogger(self.__class__.__name__)

    def simplify(self, field: Any) -> Union[AnyDict, list[AnyDict]]:
        for field_class, simplifier in self.simplifiers.items():
            if isinstance(field, field_class):
                return simplifier(field)
        return self._unknown_simplifier(field)

    def _simplify_generic_data(self, field: GenericData) -> SimplifiedGenericData:
        coordinates: SimplifiedCoordinates = {
            "source_bbox": self.simplify(field.source_bbox_coordinates),  # type: ignore
            "source_text": self.simplify(field.source_text_coordinates),  # type: ignore
            "source_table": self.simplify(field.source_table_coordinates),  # type: ignore
        }
        for coordinate_name in list(coordinates):
            if not coordinates[coordinate_name]:  # type: ignore
                coordinates.pop(coordinate_name)  # type: ignore
        return {"value": str(field.value), "coordinates": coordinates}

    def _simplify_key_value_pair(self, field: KeyValuePair) -> SimplifiedKeyValue:
        return {"key": self.simplify(field.key), "value": self.simplify(field.value)}  # type: ignore

    def _simplify_table(self, field: Table) -> AnyDict:
        return {}

    def _simplify_generic_list(self, field: GenericList) -> SimplifiedList:
        return self.simplify(field.elements)  # type: ignore

    def _unknown_simplifier(self, field: Any) -> AnyDict:
        self._logger.warning(f"Can't simplify {field}")
        return {}

    def _none_simplifier(self, field: None) -> None:
        pass

    @staticmethod
    def _simplify_bbox(bbox: Bbox) -> SimplifiedBbox:
        return {"x": bbox.x, "y": bbox.y, "h": bbox.h, "w": bbox.w}

    def _simplify_source_bbox_coordinates(self, source_bbox: SourceBboxCoordinates) -> SimplifiedSourceBboxCoordinates:
        return {
            "source_id": source_bbox.source_id.value,
            "bboxes": [self.simplify(bbox) for bbox in source_bbox.bboxes],  # type: ignore
        }

    def _simplify_list(self, field: list[Any]) -> list[AnyDict]:
        return [self.simplify(f) for f in field]  # type: ignore
