from dataclasses import dataclass

__all__ = ["ExtractedDataCreated", "ExtractedFieldMissed", "ExtractedFieldCorrected"]


@dataclass
class ExtractedDataCreated:
    document_id: int


@dataclass(frozen=True)
class ExtractedFieldMissed:
    document_id: int
    document_type_code: str
    field_code: str


@dataclass(frozen=True)
class ExtractedFieldCorrected:
    document_id: int
    field_code: str
    old_value: dict
    new_value: dict
