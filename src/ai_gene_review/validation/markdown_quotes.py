"""Find the quotes in a markdown page.

A quote is written with the marker that linkml-reference-validator (LRV) uses for
markdown reports, on one line and without a double quote inside the excerpt::

    PTEN lowers AKT signalling [source: PMID:12345 "the exact words of the paper"].

``quote_check`` checks each marker like any ``supporting_text``. LRV can check a page on
its own with the same pattern (``MARKER``)::

    linkml-reference-validator validate text-file PAGE.md --ref-group 1 --text-group 2 \\
      --regex '\\[source:[ \\t]*(\\S+)[ \\t]+["“]([^"“”\\n]+)["”]\\]'

LRV passes over a marker its pattern does not match, so ``malformed_markers`` reports
those. Only markers are checked: any other way of citing a source, with or without a
quotation, is left alone.
"""

import re
from typing import Iterator, List, Tuple

#: Group 1 is the source, group 2 the excerpt.
MARKER = re.compile(r'\[source:[ \t]*(\S+)[ \t]+["“]([^"“”\n]+)["”]\]')

_MARKER_START = re.compile(r"\[source:")
#: A marker with no quotation marks reads as a plain citation: there is no quote to check,
#: even if its author meant the words after the source as one.
_CITATION = re.compile(r"\[source:[^\[\]\"“]*\]")
_FRONT_MATTER = re.compile(r"\A---\n.*?^---$", re.M | re.S)
#: Fenced blocks and inline code show syntax; they do not quote anything.
_CODE = re.compile(r"^[ \t]*(```|~~~).*?^[ \t]*\1|(`+)[^`\n]+?\2", re.M | re.S)


def _blank(match: "re.Match[str]") -> str:
    return re.sub(r"[^\n]", " ", match.group())


def _without_code(text: str) -> str:
    """Blank out code and front matter, keeping every line number.

    >>> _without_code("a `b` c")
    'a     c'
    >>> _without_code("```\\nx\\n```\\nd").count("\\n")
    3
    """
    return _CODE.sub(_blank, _FRONT_MATTER.sub(_blank, text))


def holds_markers(text: str) -> bool:
    """Whether a page uses the marker at all.

    >>> holds_markers('[source: PMID:1 "words"]'), holds_markers('[PMID:1 "words"]')
    (True, False)
    """
    return bool(_MARKER_START.search(text))


def iter_markdown_quotes(text: str) -> Iterator[Tuple[int, str, str]]:
    """Yield ``(line, source, excerpt)`` for every marker.

    >>> list(iter_markdown_quotes('One.\\nTwo [source: PMID:1 "exact words"].'))
    [(2, 'PMID:1', 'exact words')]
    >>> list(iter_markdown_quotes('Write `[source: PMID:1 "words"]`.'))
    []

    Code inside an excerpt is part of the quote:

    >>> list(iter_markdown_quotes('[source: file:a/R.md "the motif reads `HGG`"]'))
    [(1, 'file:a/R.md', 'the motif reads `HGG`')]
    """
    body = _without_code(text)
    for m in MARKER.finditer(body):
        yield (
            body.count("\n", 0, m.start()) + 1,
            m.group(1),
            text[m.start(2) : m.end(2)],
        )


def malformed_markers(text: str) -> List[str]:
    """Report each marker whose quote is written in a form the check cannot read.

    >>> malformed_markers('ok [source: PMID:1 "words"] and [PMID:1] and [a link](x)')
    []
    >>> malformed_markers('[source: PMID:1 "two\\nlines"]')
    ['line 1: write the marker on one line, as [source: ID "exact words"], with the source first and no double quote inside the excerpt']
    >>> malformed_markers('[source: PMID:1 "2-[5-amino-4-"] and [source: PMID:2 "words"]')
    []

    A plain citation is not an error, whether or not it has a quotation:

    >>> malformed_markers('[source: PMID:1], [PMID:1 "words"] and [UniProt FUNCTION: "words"]')
    []
    """
    body = _without_code(text)
    good = {m.start() for m in MARKER.finditer(body)}
    return [
        f"line {body.count(chr(10), 0, m.start()) + 1}: write the marker on one line, "
        'as [source: ID "exact words"], with the source first and no double quote inside the excerpt'
        for m in _MARKER_START.finditer(body)
        if m.start() not in good and not _CITATION.match(body, m.start())
    ]
