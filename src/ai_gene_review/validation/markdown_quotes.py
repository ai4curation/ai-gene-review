"""Find the quotes in a markdown page.

A quote is written with the marker that linkml-reference-validator (LRV) uses for
markdown reports, on one line and without a double quote inside the excerpt::

    PTEN lowers AKT signalling [source: PMID:12345 "the exact words of the paper"].

``quote_check`` checks each marker like any ``supporting_text``. LRV can check a page on
its own with the same pattern (``MARKER``)::

    linkml-reference-validator validate text-file PAGE.md --ref-group 1 --text-group 2 \\
      --regex '\\[source:[ \\t]*(\\S+)[ \\t]+["“]([^"“”\\n]+)["”]\\]'

LRV passes over a marker its pattern does not match, so ``malformed_markers`` reports
those, together with every other quotation in square brackets, such as the older
``[PMID:12345 "words"]`` form.
"""

import re
from typing import Iterator, List, Tuple

#: Group 1 is the source, group 2 the excerpt.
MARKER = re.compile(r'\[source:[ \t]*(\S+)[ \t]+["“]([^"“”\n]+)["”]\]')

_MARKER_START = re.compile(r"\[source:")
_NO_QUOTE = re.compile(r"\[source:[ \t]*([^\s\]\"“]+)[ \t]*\]")
#: A square bracket with a quotation in it that is not a marker, whatever it names as its
#: source, if anything. It may run over lines but not over a blank one, and hold one level
#: of brackets. Not matched: JSON, and link text unless it names a source (``_SOURCE``).
_QUOTED_BRACKET = re.compile(
    r"""(?<!":)(?<!":\ )\[(?!source:|\{)
        ((?:[^\]\["“\n]|\n(?!\s*\n))*)
        (?<![\w=])["“]
        (?:[^\]\[\n]|\n(?!\s*\n)|\[[^\]\[\n]*\])*
        \](\(?)""",
    re.VERBOSE,
)
_SOURCE = re.compile(r"(?:PMID|DOI|PMC|Reactome|file|url):[^\s,;\"“\]]+", re.IGNORECASE)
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


def _quoted_brackets(body: str) -> Iterator[Tuple[int, str]]:
    """Yield the position and the leading words of each quotation that is not a marker.

    >>> [lead for _, lead in _quoted_brackets('[SGD:"a b"], ["c d"] and ["e f" PMID:1]')]
    ['SGD:', '', '']
    >>> list(_quoted_brackets('["A title"](x.md) [{"id": "x"}] {"k": ["v w"]} [alt="x"]'))
    []
    """
    for m in _QUOTED_BRACKET.finditer(body):
        if not m.group(2) or _SOURCE.search(m.group(1)):
            yield m.start(), m.group(1)


def holds_markers(text: str) -> bool:
    """Whether a page has a marker, or another quotation in square brackets.

    >>> holds_markers('[source: PMID:1 "words"]'), holds_markers('[PMID:1 "words"]')
    (True, True)
    >>> holds_markers("A claim [PMID:1].")
    False
    """
    return bool(_MARKER_START.search(text)) or any(_quoted_brackets(text))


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
    >>> malformed_markers('[source: PMID:1 "2-[5-amino-4-"] and [source: PMID:2 "words"]')
    []
    >>> malformed_markers('[source: PMID:1]')
    ['line 1: this marker has no quote; add the exact words, or cite the source as [PMID:1]']
    >>> malformed_markers('\\n[PMID:1 "words"]')
    ['line 2: write [source: PMID:1 "..."], not [PMID:1 "..."]']
    >>> malformed_markers('[UniProt FUNCTION; PMID:1,\\n  "words"]')
    ['line 1: write [source: PMID:1 "..."], not [PMID:1 "..."]']
    >>> malformed_markers('[UniProt FUNCTION: "words"]')[0][:66]
    'line 1: a quotation in square brackets must name a source the chec'
    >>> malformed_markers('[Superseded, see section 2] and (see "section 2")')
    []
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
    for at, lead in _quoted_brackets(MARKER.sub(_blank, body)):
        named = _SOURCE.search(lead)
        if named:
            problem = (
                f'write [source: {named.group()} "..."], not [{named.group()} "..."]'
            )
        else:
            problem = (
                "a quotation in square brackets must name a source the check can read, as "
                '[source: ID "exact words"]; cite a cached UniProt record as '
                "file:<ORG>/<GENE>/<GENE>-uniprot.txt"
            )
        problems.append((at, problem))
    return [
        f"line {body.count(chr(10), 0, at) + 1}: {problem}"
        for at, problem in sorted(problems)
    ]
