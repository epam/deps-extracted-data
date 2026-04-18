from pydantic import BaseModel

from deps_extracted_data.model.plugin.fields.descriptions import CheckboxDescription

__all__ = ["SerializedCheckboxDescription"]


class SerializedCheckboxDescription(BaseModel):
    def to_model(self) -> CheckboxDescription:
        return CheckboxDescription()

    @classmethod
    def from_model(cls, checkbox_description: CheckboxDescription) -> "SerializedCheckboxDescription":
        return cls()
