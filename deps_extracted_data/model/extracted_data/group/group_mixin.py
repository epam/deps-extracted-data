from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from ..group import Group

if TYPE_CHECKING:
    from ..extracted_data import ExtractedData

__all__ = ["GroupMixin"]


class GroupMixin:
    @property
    def group(self) -> Optional[Group]:
        if hasattr(self, "_group"):
            return self._group
        return None

    @group.setter
    def group(self, group: Group) -> None:
        self._group = group

    def with_group(self, order: int, name: str) -> "GroupMixin":
        self.group = Group(order, name)
        return self

    def _add_group(self, id_: str, *, parent: Any) -> None:
        if self.group is not None:
            edata = self._find_extracted_data(parent)
            self._add_group_to_extracted_data(id_, edata)

    def _find_extracted_data(self, parent: Any) -> ExtractedData:
        if hasattr(parent, "extracted_data"):
            return parent.extracted_data
        elif hasattr(parent, "_parent") and hasattr(parent._parent, "extracted_data"):
            return parent._parent.extracted_data

        raise RuntimeError("Can't find extracted_data for adding group.")

    def _add_group_to_extracted_data(self, id_: str, extracted_data: ExtractedData) -> None:
        if self.group:
            self.group.add_element(id_)
            extracted_data.add_group(self.group)
