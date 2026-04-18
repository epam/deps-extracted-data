from typing import Optional, Union

from pydantic import (
    Field,
    StrictStr,
    field_serializer,
    field_validator,
    model_validator,
)

from deps_extracted_data.model.extracted_data.data_types import (
    CheckboxValue,
    EntityId,
    FieldDataFactory,
    GenericData,
    GenericDataBuilder,
    KeyValuePair,
)

from ..source_coordinates import (
    SerializedSourceBboxCoordinates,
    SerializedSourceTableCoordinates,
    SerializedSourceTextCoordinates,
)
from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = [
    "SerializedDictFieldData",
    "SerializedGenericData",
]

NULL_CONFIDENCE = -1.0


class SerializedGenericData(ConfiguredBaseSerializer):  # noqa: WPS338
    id: Optional[str] = None
    value: Union[CheckboxValue, StrictStr]
    confidence: Optional[float] = Field(NULL_CONFIDENCE, le=1.0)
    source_bbox_coordinates: Optional[list[SerializedSourceBboxCoordinates]] = Field(
        None,
        alias="sourceBboxCoordinates",
    )
    source_table_coordinates: Optional[list[SerializedSourceTableCoordinates]] = Field(
        None,
        alias="sourceTableCoordinates",
    )
    source_text_coordinates: Optional[list[SerializedSourceTextCoordinates]] = Field(
        None,
        alias="sourceTextCoordinates",
    )
    coordinates: Optional[dict] = None
    table_coordinates: Optional[list] = Field(default_factory=list, alias="tableCoordinates")

    @field_validator("value", mode="before")
    def map_value(cls, value):
        if isinstance(value, CheckboxValue):
            return value

        try:
            return CheckboxValue.create(value)
        except ValueError:
            pass
        return value

    @field_validator("confidence")
    def _check_confidence(cls, v: float) -> float:
        if v is None or v == NULL_CONFIDENCE or v >= 0:
            return v

        raise ValueError("confidence must be 0 ≤ confidence ≤ 1 or exactly -1")

    @field_serializer("value")
    def serialize_value(self, value, _info):
        if isinstance(value, CheckboxValue):
            return value.mapped_value
        return value

    @model_validator(mode="after")
    def check_coordinates(cls, model: "SerializedGenericData") -> "SerializedGenericData":  # noqa: N805
        if (  # noqa: WPS337
            len(
                list(
                    filter(
                        lambda x: x is not None,
                        (
                            model.source_bbox_coordinates,
                            model.source_table_coordinates,
                            model.source_text_coordinates,
                        ),
                    ),
                ),
            )
            > 1
        ):
            raise ValueError("Coordinates are containing more than 1 type.")
        return model

    def to_model(self) -> GenericData:
        if self.source_bbox_coordinates:
            coordinates = [c.to_model() for c in self.source_bbox_coordinates]
        elif self.source_table_coordinates:
            coordinates = [c.to_model() for c in self.source_table_coordinates]
        elif self.source_text_coordinates:
            coordinates = [c.to_model() for c in self.source_text_coordinates]
        else:
            return (
                GenericDataBuilder(type(self.value))
                ._with_id(self.id)
                .with_value(self.value)
                .with_confidence(self.confidence if self.confidence is not None else NULL_CONFIDENCE)
                .build()
            )
        return (
            GenericDataBuilder(type(self.value))
            ._with_id(self.id)
            .with_value(self.value)
            .with_coordinates(coordinates)
            .with_confidence(self.confidence if self.confidence is not None else NULL_CONFIDENCE)
            .build()
        )

    @classmethod
    def from_model(cls, data: GenericData) -> "SerializedGenericData":
        coordinates = {}
        source_coordinates = {}
        if data.source_bbox_coordinates:
            source_coordinates["source_bbox_coordinates"] = [
                SerializedSourceBboxCoordinates.from_model(c) for c in data.source_bbox_coordinates
            ]
            if source_coordinates["source_bbox_coordinates"][0].bboxes:
                coordinates.update(source_coordinates["source_bbox_coordinates"][0].bboxes[0])
                coordinates.update({"page": 0})
        elif data.source_table_coordinates:
            source_coordinates["source_table_coordinates"] = [
                SerializedSourceTableCoordinates.from_model(c) for c in data.source_table_coordinates
            ]
        elif data.source_text_coordinates:
            source_coordinates["source_text_coordinates"] = [
                SerializedSourceTextCoordinates.from_model(c) for c in data.source_text_coordinates
            ]
        return cls(
            id=data.id(),
            value=data.value,
            confidence=data.confidence,
            coordinates=coordinates,
            **source_coordinates,
        )


class SerializedDictFieldData(ConfiguredBaseSerializer):
    id: Optional[str] = None
    key: SerializedGenericData
    value: SerializedGenericData

    def to_model(self) -> KeyValuePair:
        return FieldDataFactory().create_key_value_pair(
            key=self.key.to_model(),
            value=self.value.to_model(),
            id_=EntityId(self.id),
        )

    @classmethod
    def from_model(cls, kv_pair: KeyValuePair) -> "SerializedDictFieldData":
        return cls(
            id=kv_pair.id(),
            key=SerializedGenericData.from_model(kv_pair.key),
            value=SerializedGenericData.from_model(kv_pair.value),
        )
