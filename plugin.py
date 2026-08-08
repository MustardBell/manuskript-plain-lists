"""Registration. One contribution, no state, nothing to activate."""

from manuskript.plugins import (
    ConversionAugmentationContribution,
    ExtensionDescriptor,
)

from .lists import PlainLists


def register(api):
    api.register_conversion_augmentation(
        ConversionAugmentationContribution(
            descriptor=ExtensionDescriptor(
                id="manuskript.plain-lists.markers",
                name="Plain list markers",
                description=(
                    "Lists written 1) become real lists, as Markdown's "
                    "own 1. already does."
                ),
            ),
            # The route this addition understands, declared as data. The
            # rewrite it performs is only meaningful where python-markdown
            # does the converting, which is this route and no other.
            source_format="text/markdown",
            target_format="text/html",
            augmentation_factory=PlainLists,
            # Every document: a list typed this way means a list wherever it
            # is typed, and narrowing it to page types would make the rule
            # depend on which document somebody happened to be in.
            page_types=(),
        )
    )
