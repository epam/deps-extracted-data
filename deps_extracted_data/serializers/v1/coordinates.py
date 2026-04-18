from typing import Optional

from ..base import ConfiguredBaseSerializer


class SerializedCoordinates(ConfiguredBaseSerializer):
    y: float
    x: float
    w: float
    h: float
    page: Optional[int] = 1
