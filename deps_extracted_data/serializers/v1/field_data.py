from typing import Optional

from pydantic import Field

from deps_extracted_data.model.extracted_data.data_types import (
    GenericData,
    KeyValuePair,
)

from ..base import SerializedDictFieldData as BaseSerializedDictFieldData
from ..base import SerializedGenericData as BaseSerializedGenericData
from ..source_coordinates import (
    SerializedSourceBboxCoordinates,
    SerializedSourceTableCoordinates,
    SerializedSourceTextCoordinates,
)
from .coordinates import SerializedCoordinates

__all__ = [
    "SerializedDictFieldData",
    "SerializedGenericData",
]

NULL_CONFIDENCE = 1.0


class SerializedGenericData(BaseSerializedGenericData):
    source_id: Optional[str] = Field(
        None,
        alias="sourceId",
        description="Deprecated. Use sourceBboxCoordinates, sourceTableCoordinates or sourceTextCoordinates.",
    )
    coordinates: Optional[SerializedCoordinates] = Field(
        None, description="Deprecated. Use sourceBboxCoordinates, sourceTableCoordinates or sourceTextCoordinates."
    )
    table_coordinates: Optional[list] = Field(
        default_factory=list,
        alias="tableCoordinates",
        description="Deprecated. Use sourceBboxCoordinates, sourceTableCoordinates or sourceTextCoordinates.",
    )
    set_index: Optional[int] = Field(None, alias="setIndex")

    @classmethod
    def from_model(cls, data: GenericData) -> "SerializedGenericData":
        coordinates = {}
        if data.source_bbox_coordinates:
            coordinates["source_bbox_coordinates"] = [
                SerializedSourceBboxCoordinates.from_model(c) for c in data.source_bbox_coordinates
            ]
            if coordinates["source_bbox_coordinates"][0].bboxes:
                coordinates.update(
                    {
                        "coordinates": SerializedCoordinates(
                            **coordinates["source_bbox_coordinates"][0].bboxes[0].dict(),  # noqa: WPS219
                        )
                    }
                )
        elif data.source_table_coordinates:
            coordinates["source_table_coordinates"] = [
                SerializedSourceTableCoordinates.from_model(c) for c in data.source_table_coordinates
            ]
        elif data.source_text_coordinates:
            coordinates["source_text_coordinates"] = [
                SerializedSourceTextCoordinates.from_model(c) for c in data.source_text_coordinates
            ]
        return cls(
            id=data.id(),
            value=data.value,
            confidence=data.confidence,
            **coordinates,
        )


class SerializedDictFieldData(BaseSerializedDictFieldData):
    key: SerializedGenericData
    value: SerializedGenericData

    @classmethod
    def from_model(cls, kv_pair: KeyValuePair) -> "SerializedDictFieldData":
        return cls(
            id=kv_pair.id(),
            key=SerializedGenericData.from_model(kv_pair.key),
            value=SerializedGenericData.from_model(kv_pair.value),
        )
