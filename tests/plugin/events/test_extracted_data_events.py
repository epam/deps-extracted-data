from itertools import chain, combinations

import pytest

from deps_extracted_data import ExtractedFieldMissed
from tests.plugin.events.conftest import plugin

FIELD_FIXTURE_NAMES = {
    "string_list_1",
    "checkbox_list_1",
    "enum_list_1",
    "kv_pair_list_1",
    "table_list_1",
    "string_1",
    "enum_1",
    "kv_pair_1",
    "checkbox_1",
    "table_1",
    "date_1",
}
MAX_FIELDS_EXTRACTED = 2  # set len(fixtures) if you want to test every combination possible


ALL_FIXTURES_COMBINATIONS = chain(*(combinations(FIELD_FIXTURE_NAMES, i) for i in range(MAX_FIELDS_EXTRACTED + 1)))
DOCUMENT_ID = 1


@pytest.mark.parametrize("fixtures_to_be_used", ALL_FIXTURES_COMBINATIONS)
def test_extraction_events__not_all_fields_extracted__events_created(plugin, fixtures_to_be_used, request):

    plugin_fields_number = len(plugin.fields)
    for fixture in fixtures_to_be_used:
        request.getfixturevalue(fixture)

    edata = plugin.make_extracted_data(DOCUMENT_ID)
    assert len(edata.events) == plugin_fields_number - len(
        fixtures_to_be_used
    ), f"Unexpected number of events for {fixtures_to_be_used}"
    fixtures_to_be_used = set(fixtures_to_be_used)
    for fixture in FIELD_FIXTURE_NAMES.difference(fixtures_to_be_used):
        expected_event = ExtractedFieldMissed(
            field_code=fixture, document_type_code=plugin.name, document_id=DOCUMENT_ID
        )
        assert expected_event in edata.events
