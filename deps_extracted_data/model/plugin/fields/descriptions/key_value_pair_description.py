from typing import Optional

from deps_extracted_data.guards import Guard, ImmutableCheck

from .abstract_description import AbstractDescription
from .checkbox_description import CheckboxDescription
from .enum_description import EnumDescription
from .string_description import StringDescription

ALLOWED_KEY_DESCRIPTION_TYPES = (StringDescription, EnumDescription)
ALLOWED_VALUE_DESCRIPTION_TYPES = (
    StringDescription,
    EnumDescription,
    CheckboxDescription,
)


__all__ = ["KeyValuePairDescription"]


class KeyValuePairDescription(AbstractDescription):
    key_description = Guard[AbstractDescription](AbstractDescription, ImmutableCheck())
    value_description = Guard[AbstractDescription](AbstractDescription, ImmutableCheck())

    def __init__(
        self,
        key_description: Optional[AbstractDescription] = None,
        value_description: Optional[AbstractDescription] = None,
    ) -> None:
        if key_description:
            self._check_key_description_type(key_description)

        if value_description:
            self._check_value_description_type(value_description)

        self.key_description = key_description if key_description else StringDescription()
        self.value_description = value_description if value_description else StringDescription()

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, KeyValuePairDescription)
            and other.key_description == self.key_description
            and other.value_description == self.value_description
        )

    @staticmethod
    def _check_key_description_type(key_description: AbstractDescription) -> None:
        if not isinstance(key_description, ALLOWED_KEY_DESCRIPTION_TYPES):
            raise TypeError(
                f"Wrong key description type ({type(key_description)}). "
                + f"Allowed description types - {ALLOWED_KEY_DESCRIPTION_TYPES}"
            )

    @staticmethod
    def _check_value_description_type(value_description: AbstractDescription) -> None:
        if not isinstance(value_description, ALLOWED_VALUE_DESCRIPTION_TYPES):
            raise TypeError(
                f"Wrong value description type ({type(value_description)}). "
                + f"Allowed description types - {ALLOWED_KEY_DESCRIPTION_TYPES}"
            )
