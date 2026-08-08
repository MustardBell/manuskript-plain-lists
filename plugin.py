"""Registration. One contribution, no state, nothing to activate."""

from manuskript.plugins import (
    ExtensionDescriptor,
    HtmlAugmentationContribution,
)

from .lists import PlainLists


def register(api):
    api.register_html_augmentation(HtmlAugmentationContribution(
        descriptor=ExtensionDescriptor(
            id="manuskript.plain-lists.markers",
            name="Plain list markers",
            description=(
                "Lists written 1) become real lists, as Markdown's own "
                "1. already does."
            ),
        ),
        extension_factory=PlainLists,
        # Every document: a list typed this way means a list wherever it is
        # typed, and narrowing it to page types would make the rule depend
        # on which document somebody happened to be in.
        page_types=(),
    ))
