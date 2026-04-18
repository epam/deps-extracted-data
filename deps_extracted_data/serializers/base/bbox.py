from typing import Any

from pydantic import Field, model_validator

from deps_extracted_data.model import Bbox

from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedBbox"]

MIN_POS = 0.0  # noqa: WPS358
MAX_POS = 1.0  # noqa: WPS358


class SerializedBbox(ConfiguredBaseSerializer):  # noqa: WPS338
    x: float = Field(..., ge=MIN_POS, le=MAX_POS, alias="x")
    y: float = Field(..., ge=MIN_POS, le=MAX_POS, alias="y")
    w: float = Field(..., ge=MIN_POS, le=MAX_POS, alias="w")
    h: float = Field(..., ge=MIN_POS, le=MAX_POS, alias="h")

    @model_validator(mode="after")
    def _check_extent(cls, model: "SerializedBbox") -> "SerializedBbox":  # noqa: N805
        x, y = model.x, model.y
        w, h = model.w, model.h

        if (x + w > MAX_POS) or (y + h > MAX_POS):  # noqa: WPS459
            raise ValueError("x + w and y + h must not exceed 1.0")

        return model

    @classmethod
    def from_model(cls, bbox: Bbox) -> "SerializedBbox":
        return cls(y=bbox.y, x=bbox.x, w=bbox.w, h=bbox.h)

    def to_model(self) -> Bbox:
        return Bbox(
            y=self.y,
            x=self.x,
            w=self.w,
            h=self.h,
        )

    def to_dict(self) -> dict[str, Any]:
        return {"x": self.x, "y": self.y, "h": self.h, "w": self.w}
