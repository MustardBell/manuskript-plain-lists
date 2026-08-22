# Plain Lists

A Manuskript plugin. Lists you typed as

```
Intro.
1) First
2) Second
```

become real lists when the page is rendered.

## Why it is needed

Markdown has two rules about lists that nobody writing prose knows, and both
fail silently:

1. A list must have a blank line before it.
2. `1)` is not a list marker. Only `1.` is.

Miss either and you get one run-on paragraph. Miss both — which is what
typing naturally does — and there is no hint anything went wrong until you
look at the exported page.

This plugin supplies the blank line and rewrites the marker, before the
parser sees the text. Everything downstream then treats the result as the
ordinary list it is: the HTML export, the preview beside it, a page type's
reading view, and any stylesheet.

## What it does not touch

A marker only counts at the start of a line, with text after it. These stay
prose:

- `She counted to 3) and stopped.`
- `A year (1999) went by.`
- `See 1) above and 2) below.`
- `1)` on its own
- `1)First`, with no space
- anything inside an indented or fenced code block

Markdown's own `1.` and `-` lists are left exactly as Markdown renders them.
The tests assert that by comparing against unaugmented output rather than
against an expectation, so "unchanged" means what Markdown says it means.

## What it cannot do

Lettered lists — `a)`, `b)` — are left alone. Python-Markdown has no lettered
ordered list to rewrite them into: it makes a paragraph of `a. Stay` exactly
as it does of `a) Stay`. Supporting those means emitting `<ol type="a">`
directly, which is a block processor rather than a preprocessor, and a
different piece of work.

## Compatibility

The plugin targets stable Manuskript Plugin API 1 and project formats 0–2;
later project formats are tentatively allowed until they can be tested. It
uses the `conversion_augmentation` contribution kind. No capabilities are
requested: the plugin reads nothing, writes nothing, and holds no state.

The route it augments — `text/markdown` to `text/html` — is declared in the
contribution, not implied by the kind. The same mechanism would serve
Markdown to BBCode or anything else; this addition simply only makes sense
where python-markdown does the converting.

## Tests

```
python3 -m pytest
```

## Licence

GPL-3.0-or-later. See `LICENSE`.
