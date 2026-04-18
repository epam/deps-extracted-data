from .abstract_description import AbstractDescription

__all__ = ["CheckboxDescription"]


class CheckboxDescription(AbstractDescription):
    def __eq__(self, other: object) -> bool:
        return isinstance(other, CheckboxDescription)
