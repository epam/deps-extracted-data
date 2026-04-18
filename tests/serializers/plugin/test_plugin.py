from deps_extracted_data.serializers.plugin import SerializedPlugin


def test_serialized_plugin(plugin):
    serialized_plugin = SerializedPlugin.from_model(plugin)

    assert serialized_plugin.to_model() == plugin
