from typing import Optional

from pydantic import Field

from deps_extracted_data.model.plugin import Plugin, PluginBuilder

from ..base.configured_base_serializer import ConfiguredBaseSerializer
from .field import SerializedPluginField

__all__ = ["SerializedPlugin"]


class SerializedPlugin(ConfiguredBaseSerializer):
    name: str
    engine: str
    language: str
    fields: list[SerializedPluginField] = Field(default_factory=list)
    image_transformations: Optional[list[str]] = Field(None, alias="imageTransformations")
    description: Optional[str] = Field(None, max_length=100)

    def to_model(self) -> Plugin:
        builder = (
            PluginBuilder.with_name(self.name)
            .with_engine(self.engine)
            .with_language(self.language)
            .with_fields([field.to_model() for field in self.fields])
        )

        if self.image_transformations:
            builder.with_image_transformations(self.image_transformations)

        if self.description:
            builder.with_description(self.description)

        return builder.build()

    @classmethod
    def from_model(cls, plugin: Plugin) -> "SerializedPlugin":
        return cls(
            name=plugin.name,
            engine=plugin.engine,
            language=plugin.language,
            fields=[SerializedPluginField.from_model(field) for field in plugin.fields],
            image_transformations=plugin.image_transformations,
            description=plugin.description,
        )
