"""Lists written the way people write them.

Python-Markdown accepts ``1.`` and nothing else, and insists on a blank line
before a list. A writer types neither: they type

    Intro.
    1) First
    2) Second

and get one run-on paragraph, silently. Both rules are invisible while
writing and only show up in the rendered page.

This is a preprocessor because the fix belongs before the parser: rewrite the
marker into one the parser knows and insert the blank line it wants. Nothing
downstream has to be taught anything -- the parser then produces an ordinary
list, so every renderer, stylesheet and export path treats it as one.

What it deliberately does not do is guess. A marker only counts when the line
begins with it and something follows: "she counted to 3) and stopped" is
prose, "(1999) went by" is prose, and a line that is only a marker is prose
too.
"""

import re

from markdown import Extension
from markdown.preprocessors import Preprocessor


#: A number at the start of a line, followed by text: 1), 12).
#:
#: Numbers only. Lettered lists -- a), b) -- cannot be fixed this way,
#: because Python-Markdown has no lettered ordered list to rewrite them
#: into: it makes a paragraph of ``a. Stay`` exactly as it does of
#: ``a) Stay``. Supporting those means generating ``<ol type="a">``
#: directly, which is a block processor and a different piece of work.
MARKER = re.compile(
    r"^(?P<indent>[ \t]*)(?P<marker>\d+)\)[ \t]+(?P<text>\S.*)$"
)

#: What the parser accepts instead.
NUMBERED = "{indent}{marker}. {text}"


class PlainLists(Extension):
    """Ordered lists with ``1)`` markers, rendered as lists."""

    def extendMarkdown(self, md):
        # Before Markdown's own block parsing, and after anything that
        # normalises whitespace: this reads lines and returns lines.
        md.preprocessors.register(_PlainListPreprocessor(md), "plain-lists", 30)


class _PlainListPreprocessor(Preprocessor):
    def run(self, lines):
        out = []
        in_list = False
        for line in lines:
            match = MARKER.match(line)
            if match is None:
                # A blank line does not end a list: a writer may put one
                # between items, and the parser handles that itself.
                if line.strip():
                    in_list = False
                out.append(line)
                continue
            if not in_list and out and out[-1].strip():
                # The parser wants a blank line before a list. Nobody types
                # one, so it is supplied here rather than demanded of them.
                out.append("")
            out.append(NUMBERED.format(**match.groupdict()))
            in_list = True
        return out
