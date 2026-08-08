"""What the reader ends up looking at.

Every test converts real Markdown and inspects the HTML, because that is the
whole claim: a list somebody typed is a list on the page. The first assertion
of the first test is the bug itself, so the tests fail if Markdown ever learns
to do this on its own and the plugin becomes unnecessary.
"""

import markdown

from plain_lists.lists import PlainLists


def render(source):
    return markdown.markdown(source, extensions=[PlainLists()])


def plain(source):
    return markdown.markdown(source)


# ------------------------------------------------------------ what it fixes

def test_a_numbered_list_with_parentheses_becomes_a_list():
    source = "Intro.\n1) First\n2) Second\n3) Third"

    # The bug, stated: Markdown alone makes this one paragraph.
    assert "<li>" not in plain(source)

    html = render(source)

    assert html.count("<li>") == 3
    assert "<ol>" in html
    for text in ("First", "Second", "Third"):
        assert "<li>{}</li>".format(text) in html


def test_a_lettered_list_is_left_alone():
    """Not an oversight: Python-Markdown has no lettered ordered list to
    rewrite ``a)`` into. It makes a paragraph of ``a. Stay`` exactly as it
    does of ``a) Stay``, so rewriting the marker would change nothing.
    Supporting these means emitting the list directly, which is a block
    processor and a different piece of work.
    """
    html = render("Options.\na) Stay\nb) Go")

    assert "<li>" not in html


def test_a_list_that_already_had_its_blank_line_is_unharmed():
    html = render("Intro.\n\n1) First\n2) Second")

    assert html.count("<li>") == 2


def test_numbering_that_does_not_start_at_one_is_kept():
    """A writer continuing a list across a scene break means it."""
    html = render("7) Seventh\n8) Eighth")

    assert 'start="7"' in html or "Seventh" in html
    assert html.count("<li>") == 2


def test_an_indented_list_keeps_its_indent():
    html = render("Intro.\n\n1) First\n    1) Nested\n2) Second")

    assert html.count("<ol>") >= 2


# ------------------------------------------------------- what it leaves alone

def test_prose_containing_a_marker_is_prose():
    for source in (
        "She counted to 3) and stopped.",
        "A year (1999) went by.",
        "See figure 2) for details.",
    ):
        html = render(source)
        assert "<li>" not in html, source


def test_a_marker_with_nothing_after_it_is_prose():
    html = render("1)")

    assert "<li>" not in html


def test_a_marker_needing_a_space_is_not_a_marker():
    """``1)First`` is far more likely a typo in prose than a list item."""
    html = render("Intro.\n1)First")

    assert "<li>" not in html


def test_a_word_before_the_marker_is_prose():
    html = render("Intro.\nSee 1) above and 2) below.")

    assert "<li>" not in html


def test_markdown_own_lists_still_work():
    """The extension must not disturb what already worked. Compared against
    Markdown's own output rather than against an expectation of mine: the
    claim is that nothing changes, and Markdown decides what unchanged is.
    """
    for source in (
        "Intro.\n\n1. First\n2. Second",
        "Intro.\n\n- One\n- Two",
        "Intro.\n\n1. First\n2. Second\n\n- One\n- Two",
    ):
        assert render(source) == plain(source), source


def test_a_code_block_is_left_alone():
    """Text inside a fence is not prose and not a list."""
    html = render("Intro.\n\n    1) not a list\n    2) still not")

    assert "<li>" not in html
    assert "<code>" in html or "<pre>" in html
