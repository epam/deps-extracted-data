# type: ignore

from ..events import *
from .extracted_data import *

__all__ = ["ExtractedDataFactory"]


class ExtractedDataFactory:
    @staticmethod
    def make_extracted_data(document_id: int) -> ExtractedData:
        return ExtractedData(
            document_id=document_id,
            events=[ExtractedDataCreated(document_id=document_id)],
        )
