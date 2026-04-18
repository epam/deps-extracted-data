from pydantic import Field

from ..base import ConfiguredBaseSerializer

__all__ = ["SerializedSourceCoordinates"]


class SerializedSourceCoordinates(ConfiguredBaseSerializer):
    source_id: str = Field(..., alias="sourceId")
