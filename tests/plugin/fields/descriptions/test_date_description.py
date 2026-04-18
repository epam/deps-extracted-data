from deps_extracted_data.model.plugin.fields.descriptions import DateDescription


def test__date_description__default_values():
    empty_description = DateDescription()

    assert empty_description.display_char_limit is None
    assert empty_description.format == "%m/%d/%Y"


def test__date_description__creation_and_comparison():
    description_1 = DateDescription(format="%m/%d/%YYYY")
    description_2 = DateDescription(format="%m/%d/%YYYY")
    description_3 = DateDescription(format="%m/%d/%Y", display_char_limit=10)
    description_4 = DateDescription(format="%m/%d/%Y", display_char_limit=10)

    assert description_1 == description_2
    assert description_1 != description_3

    assert description_1 != description_4
    assert description_3 == description_4
