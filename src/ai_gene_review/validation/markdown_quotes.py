"""Find the quotes in a markdown page.

A quote is written with the marker that linkml-reference-validator (LRV) uses for
markdown reports, on one line and without a double quote inside the excerpt::

    PTEN lowers AKT signalling [source: PMID:12345 "the exact words of the paper"].

``quote_check`` checks each marker like any ``supporting_text``. LRV can check a page on
its own with the same pattern (``MARKER``)::

    linkml-reference-validator validate text-file PAGE.md --ref-group 1 --text-group 2 \\
      --regex '\\[source:[ \\t]*(\\S+)[ \\t]+["“]([^"“”\\n]+)["”]\\]'

LRV passes over a marker its pattern does not match, so ``malformed_markers`` reports
those, together with a source and quote written in the older ``[PMID:12345 "words"]`` form.
"""

import re
from typing import Iterator, List, Tuple

#: Group 1 is the source, group 2 the excerpt.
MARKER = re.compile(r'\[source:[ \t]*(\S+)[ \t]+["“]([^"“”\n]+)["”]\]')

_MARKER_START = re.compile(r"\[source:")
_NO_QUOTE = re.compile(r"\[source:[ \t]*([^\s\]\"“]+)[ \t]*\]")
#: A bracket that names a source and then opens a quote, with or without a label first; it
#: may run over lines but not over a blank one. Group 1 is the source.
_IN_BRACKET = r'(?:[^\]\["“\n]|\n(?!\s*\n))*?'
_OLD_FORM = re.compile(
    r"\[(?!source:)"
    + _IN_BRACKET
    + r"(?<![\w/])((?:PMID|DOI|PMC|Reactome|file|url):[^\s,;\"“\]]+"
    + r"|[\w./()'-]+\.(?:md|txt|tsv|yaml)\b"
    + r"|UniProt(?:KB)?\b(?![^\]\[\"“]*(?:PMID|DOI|PMC|Reactome|file|url):))"
    + _IN_BRACKET
    + r'\s["“]',
    re.IGNORECASE,
)
#: Fenced blocks and inline code show syntax; they do not quote anything.
_CODE = re.compile(r"^[ \t]*(```|~~~).*?^[ \t]*\1|(`+)[^`\n]+?\2", re.M | re.S)


def _without_code(text: str) -> str:
    """Blank out code, keeping every line number.

    >>> _without_code("a `b` c")
    'a     c'
    >>> _without_code("```\\nx\\n```\\nd").count("\\n")
    3
    """
    return _CODE.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), text)


def holds_markers(text: str) -> bool:
    """Whether a page has a marker, or a quote in the older form.

    >>> holds_markers('[source: PMID:1 "words"]'), holds_markers('[PMID:1 "words"]')
    (True, True)
    >>> holds_markers("A claim [PMID:1].")
    False
    """
    return bool(_MARKER_START.search(text) or _OLD_FORM.search(text))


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
    """Say where a source and quote are written in a form the check cannot read.

    >>> malformed_markers('ok [source: PMID:1 "words"] and [PMID:1] and [a link](x)')
    []
    >>> malformed_markers('[source: PMID:1 "two\\nlines"]')
    ['line 1: write the marker on one line, as [source: ID "exact words"], with no double quote inside the excerpt']
    >>> malformed_markers('[source: PMID:1]')
    ['line 1: this marker has no quote; add the exact words, or cite the source as [PMID:1]']
    >>> malformed_markers('\\n[PMID:1 "words"]')
    ['line 2: write [source: PMID:1 "..."], not [PMID:1 "..."]']
    >>> malformed_markers('[UniProt FUNCTION; PMID:1,\\n  "words"]')
    ['line 1: write [source: PMID:1 "..."], not [PMID:1 "..."]']
    >>> malformed_markers('[RESULTS.md "words"]')
    ['line 1: write [source: file:PATH "..."] with the full path of RESULTS.md']
    >>> malformed_markers('[UniProt FUNCTION: "words"]')
    ['line 1: cite the cached record: [source: file:<ORG>/<GENE>/<GENE>-uniprot.txt "exact words"]']
    """
    body = _without_code(text)
    good = {m.start() for m in MARKER.finditer(body)}
    problems = []
    for m in _MARKER_START.finditer(body):
        if m.start() in good:
            continue
        bare = _NO_QUOTE.match(body, m.start())
        if bare:
            problem = (
                "this marker has no quote; add the exact words, or cite the source "
                f"as [{bare.group(1)}]"
            )
        else:
            problem = (
                'write the marker on one line, as [source: ID "exact words"], '
                "with no double quote inside the excerpt"
            )
        problems.append((m.start(), problem))
    for m in _OLD_FORM.finditer(body):
        source = m.group(1)
        problem = f'write [source: {source} "..."], not [{source} "..."]'
        if ":" not in source:
            problem = f'write [source: file:PATH "..."] with the full path of {source}'
        if source.lower().startswith("uniprot"):
            problem = (
                "cite the cached record: "
                '[source: file:<ORG>/<GENE>/<GENE>-uniprot.txt "exact words"]'
            )
        problems.append((m.start(), problem))
    return [
        f"line {body.count(chr(10), 0, at) + 1}: {problem}"
        for at, problem in sorted(problems)
    ]
