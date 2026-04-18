from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck, LengthCheck

from ..extracted_data import ExtractedData
from .fields import AbstractField

__all__ = ["Plugin"]

from deps_extracted_data.model.events import ExtractedFieldMissed


class Plugin:
    engine = Guard[str](str, ImmutableCheck())
    language = Guard[str](str, ImmutableCheck())
    fields = Guard[list[AbstractField]](list, ImmutableCheck())
    image_transformations = Guard[list[str]](list, ImmutableCheck())

    not_extracted_fields: set[str] = None

    description = Guard[str](str, ImmutableCheck(), LengthCheck(max_length=100))

    def __new__(cls, *args, **kwargs):
        cls.fields = [
            cls.__dict__[field_code]
            for field_code in cls.__dict__
            if not field_code.startswith("__") and not field_code.endswith("__")
        ]
        return super().__new__(cls)

    def __init__(
        self,
        engine: str,
        language: str,
        image_transformations: Optional[list[str]] = None,
        description: Optional[str] = None,
    ) -> None:
        self.engine = engine
        self.language = language

        if image_transformations:
            self.image_transformations = image_transformations

        if description:
            self.description = description

        self._reset_unextracted_fields()
        self._init_extracted_data()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, Plugin)
            and self.name == other.name
            and self.fields == other.fields
            and self.language == other.language
            and self.engine == other.engine
            and self.image_transformations == other.image_transformations
        )

    @property
    def name(self) -> str:
        return self.__class__.__name__

    def make_extracted_data(self, document_id: int) -> ExtractedData:
        extracted_data = self.extracted_data
        extracted_data.attach_document_id(document_id)
        self._attach_events(document_id)

        self._init_extracted_data()
        self._reset_unextracted_fields()
        return extracted_data

    def for_field(self, field_code: str) -> AbstractField:
        field = getattr(self, field_code, None)

        if field and isinstance(field, AbstractField):
            return field

        raise AttributeError(f"Plugin doesn't have field with code {field_code}.")

    def finalize(self) -> None:
        self._init_extracted_data()
        self._reset_unextracted_fields()

    def _init_extracted_data(self) -> None:
        self.extracted_data = ExtractedData()

    def _reset_unextracted_fields(self) -> None:
        self.not_extracted_fields = {field.code for field in self.fields}

    def _attach_events(self, document_id: int) -> None:
        self.extracted_data.events.extend(
            ExtractedFieldMissed(field_code=field_code, document_type_code=self.name, document_id=document_id)
            for field_code in self.not_extracted_fields
        )
