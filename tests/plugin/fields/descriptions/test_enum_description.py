from deps_extracted_data.model.plugin.fields.descriptions import EnumDescription


def test_enum_description():
    enum_description_1 = EnumDescription(options=["a", "b", "c"])

    assert enum_description_1.options == ["a", "b", "c"]

    enum_description_2 = EnumDescription(options=["b", "a", "c"])
    enum_description_3 = EnumDescription(options=["b", "a", "l"])

    assert enum_description_1 == enum_description_2
    assert enum_description_1 != enum_description_3
