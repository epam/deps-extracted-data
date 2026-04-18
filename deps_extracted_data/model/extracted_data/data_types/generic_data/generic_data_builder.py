# type: ignore

from ...group import GroupMixin
from .abstract_generic_data_builder import *
from .generic_data import *

__all__ = ["GenericDataBuilder"]


class GenericDataBuilder(AbstractGenericDataBuilder[Data], GroupMixin):
    def build(self) -> GenericData[Data]:
        data = super().build()
        if self._parent:
            self._add_group(self._id(), parent=self._parent)
        return data

    def _add_generic_data(self) -> None:
        pass
