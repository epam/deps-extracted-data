import pytest

from deps_extracted_data.constants import CharType
from deps_extracted_data.exceptions import IllegalArgument
from deps_extracted_data.model.plugin.fields.descriptions import StringDescription


def test_string_description():
    string_description_1 = StringDescription(char_type=CharType.NUMERIC)
    string_description_2 = StringDescription(char_type=CharType.NUMERIC)

    assert string_description_1 == string_description_2

    char_type = CharType.BOOLEAN
    char_whitelist = "12345"
    char_blacklist = "qwerty"
    display_char_limit = 23

    string_description_3 = StringDescription(
        char_type=char_type,
        char_whitelist=char_whitelist,
        char_blacklist=char_blacklist,
        display_char_limit=display_char_limit,
    )

    assert string_description_3.char_type == char_type
    assert string_description_3.char_whitelist == char_whitelist
    assert string_description_3.char_blacklist == char_blacklist
    assert string_description_3.display_char_limit == display_char_limit


def test_string_description__invalid_display_char_limit():
    with pytest.raises(IllegalArgument):
        _ = StringDescription(display_char_limit=-1)
