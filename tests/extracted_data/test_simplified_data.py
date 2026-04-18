import pytest

from deps_extracted_data.model.extracted_data.simplified_data import (
    SimplifiedDataFactory,
)


def simplify_generic_data(gd):
    sbc = gd.source_bbox_coordinates
    return {
        "value": str(gd.value),
        "coordinates": {
            "source_bbox": [
                {
                    "source_id": sb.source_id.value,
                    "bboxes": [{"x": bbox.x, "y": bbox.y, "h": bbox.h, "w": bbox.w} for bbox in sb.bboxes],
                }
                for sb in sbc
            ]
        },
    }


def simplify_key_value(key_value):
    return {"key": simplify_generic_data(key_value.key), "value": simplify_generic_data(key_value.value)}


def simplify_table(table):
    return {}


def simplify_generic_data_list(sl):
    return [simplify_generic_data(gd) for gd in sl.elements]


def simplify_kv_list(kvl):
    return [simplify_key_value(kv) for kv in kvl.elements]


def simplify_table_list(tbls):
    return [simplify_table(t) for t in tbls.elements]


@pytest.mark.parametrize(
    "input_type, simplifier",
    [
        ("extracted_string", simplify_generic_data),
        ("extracted_checkbox", simplify_generic_data),
        ("extracted_key_value_pair", simplify_key_value),
        ("extracted_table", simplify_table),
        ("extracted_string_list", simplify_generic_data_list),
        ("extracted_checkbox_list", simplify_generic_data_list),
        ("extracted_key_value_pair_list", simplify_kv_list),
        ("extracted_table_list", simplify_table_list),
    ],
)
def test_simplified_data__valid_output(input_type, simplifier, request):
    field = request.getfixturevalue(input_type)
    assert SimplifiedDataFactory().simplify(field.data) == simplifier(field.data), f"Failed to simplify {input_type}"
