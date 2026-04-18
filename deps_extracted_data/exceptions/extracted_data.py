from .base import BaseExtractedDataException

__all__ = ["FieldNotFoundError"]


class FieldNotFoundError(BaseExtractedDataException):
    code = "field_not_found"
