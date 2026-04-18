from typing import Any

from pydantic import Field

from deps_extracted_data.model.extracted_data import Group

from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedGroup"]


class SerializedGroup(ConfiguredBaseSerializer):
    order: int
    name: str
    elements: list[str] = Field(default_factory=list)

    def to_model(self) -> Group:
        group = Group(self.order, self.name)
        group.merge_elements(self.elements)
        return group

    def to_dict(self) -> dict[str, Any]:
        return {"order": self.order, "name": self.name, "elements": self.elements}
