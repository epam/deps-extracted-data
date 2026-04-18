from deps_extracted_data import *


def test_factory(document_id):
    test_output = ExtractedDataFactory.make_extracted_data(document_id)

    assert document_id == test_output.document_id
    assert ExtractedDataCreated(document_id) in test_output.events
