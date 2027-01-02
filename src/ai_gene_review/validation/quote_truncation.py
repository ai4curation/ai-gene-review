"""Find ``supporting_text`` quotes that were cut in the middle of a word.

Quotes are copied out of line-wrapped sources -- cached abstracts, UniProt flat
files, deep-research reports -- and a quote taken across a wrap is easy to stop
at the hyphen the wrap left behind. The result still passes ``validate-quotes``,
because :mod:`ai_gene_review.validation.supporting_text` collapses whitespace
before matching, so the quote genuinely *is* a verbatim substring of its source.
What it is not is a complete one, and the term it loses is usually the term the
quote was adduced for::

    supporting_text: "Catalyzes the NADPH-dependent formation of L-aspartate-"

The product of aspartate-semialdehyde dehydrogenase is L-aspartate-4-semialdehyde.
Cut at the hyphen, the quote reads as though the enzyme made aspartate itself,
which is the one thing it does not do.

This module only *detects and completes* such cuts; it decides nothing about
whether the surrounding claim is right. Two kinds are reported, and they are not
equally strong:

:attr:`CutKind.MID_WORD`
    The source continues with a word character, so a word was broken in half.
    There is no reading on which the quote is complete.

:attr:`CutKind.TOKEN_BOUNDARY`
    The source continues after a space, so the quote ends on a real token --
    ``from both (R)-`` where the source reads ``both (R)- and (S)-isomers``. The
    quote is verbatim and ends where a token ends; whether it is *enough* is a
    judgement about the argument it supports, not a mechanical defect.

A clean result is weak evidence. A quote can be truncated at a comma, a word, or
a sentence boundary and this check will never see it; it finds the one case that
leaves a syntactic trace.

    >>> cut = find_truncation(
    ...     "formation of L-aspartate-",
    ...     "Catalyzes the formation of L-aspartate-4-semialdehyde from L-aspartyl.",
    ... )
    >>> cut.kind is CutKind.MID_WORD
    True
    >>> cut.continuation
    '4-semialdehyde'
    >>> cut.completed
    'formation of L-aspartate-4-semialdehyde'

Quotes that do not end on a hyphen, and quotes their source does not contain,
are not this check's business:

    >>> find_truncation("formation of L-aspartate-4-semialdehyde", "irrelevant") is None
    True
    >>> find_truncation("absent from the source-", "an unrelated sentence") is None
    True
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Sequence

import yaml

from ai_gene_review.validation.local_source_text import (
    PROJECT_ROOT,
    local_prefix,
    resolve_local_source,
    source_renderings,
)
from ai_gene_review.validation.quote_check import (
    EXCLUDED_PARTS,
    default_files,
    iter_quotes,
    literature_prefix,
)
from ai_gene_review.validation.supporting_text import _cached_text

__all__ = [
    "CutKind",
    "Truncation",
    "Finding",
    "audit_files",
    "find_truncation",
    "scan_document",
    "source_renderings_for",
]

#: A word that may itself be hyphenated (``4-semialdehyde``, ``N-acetylglutaminyl``).
#: The trailing group is deliberately not optional-greedy past a final hyphen, so a
#: completion never ends on one.
_TOKEN = re.compile(r"[^\W_][\w]*(?:-[^\W_][\w]*)*")

#: Whitespace between any two tokens of the quote, however the source wraps.
_GAP = r"\s+"

#: The two-letter line code that opens every line of a UniProt flat file. A quote
#: that copied its own margin in matches only the raw rendering, so the de-prefixed
#: rendering is out of reach and the continuation has to be de-prefixed here.
#: Mirrors ``local_source_text._UNIPROT_LINE_CODE``.
_LINE_CODE_MARGIN = re.compile(r"^[A-Z]{2} {3,}")

#: Math minuses, which are not dashes. ``_fold`` normalises dashes so a re-typed
#: quote still matches its source, which also makes a trailing charge sign look like a
#: wrap hyphen -- ``HCO3-``, ``O 2 -``, ``Psen1-/-``. A wrap hyphen in a flat file or a
#: cached paper is always ASCII, and Unicode already separates the two: these are
#: category ``Sm``, where the dash punctuation U+2010 and friends are ``Pd``.
#:
#: Only U+2212 reaches the check today: ``_FOLD`` maps it to a hyphen, so a quote
#: ending in one clears the candidate gate. U+207B is absent from ``_FOLD``, so such a
#: quote never folds to a hyphen and the gate rejects it first. It is kept here so the
#: set states the category rather than the current fold table.
_CHARGE_SIGNS = frozenset({"\u2212", "\u207b"})


#: Opening delimiters a chemical name may begin with, and their closers. A ChEBI name
#: routinely starts on one -- ``(5-phospho-D-ribosyl)glycinamide``, ``[cytochrome c]``
#: -- so a continuation beginning here is a name, not punctuation to step over. ``{``
#: is deliberately absent: in a UniProt record it opens an evidence tag, never a
#: metabolite, and offering ``{ECO:0000255|HAMAP-Rule:MF_00001}`` as the completion
#: would dress an annotation artefact as the chemistry the cut removed.
_DELIMITERS = {"(": ")", "[": "]"}

#: What may follow the closing delimiter and still belong to the same name. Like
#: ``_TOKEN`` but allowing the leading hyphen, because the closer is often mid-name
#: on a hyphen: ``(S)-isomers``, ``(3R)-hydroxyacyl``.
_DELIMITED_TAIL = re.compile(r"-?[^\W_][\w]*(?:-[^\W_][\w]*)*")


#: Conjunctions that can coordinate a suspended hyphen ("CTP- and Mg2+-dependent").
#: Necessary but not sufficient: see ``_is_suspension``.
_SUSPENDING = frozenset({"and", "or", "nor"})

#: A hyphen inside a word, attaching to what follows it. Matched against the whole
#: whitespace-delimited word rather than a token, because the coordinate often carries
#: punctuation a tokeniser stops at: "Mg2+-dependent" tokenises as "Mg2", and its
#: hyphen is preceded by "+" rather than by a word character.
_INNER_HYPHEN = re.compile(r"(?<=[^\s])-\w")


def _is_suspension(continuation: str, rest_after: str) -> bool:
    """True when the hyphen is suspended rather than a word broken by a wrap.

    A conjunction alone is not evidence. ``comm-`` followed by ``and`` is the word
    "command" split across lines, and reading that as punctuation is the mirror of
    letting "andro-" read as "and". The construction that *is* punctuation coordinates
    two hyphen-attributive terms, so the token after the conjunction must carry its own
    hyphen.

    >>> _is_suspension("and", " Mg2+-dependent manner")
    True
    >>> _is_suspension("and", " to the server")
    False
    >>> _is_suspension("semialdehyde", " (L-ASA)")
    False
    """
    if _fold(continuation) not in _SUSPENDING:
        return False
    words = rest_after.split()
    return bool(words) and _INNER_HYPHEN.search(words[0]) is not None


#: Characters folded before matching. Every entry is one character mapped to one
#: character, so an offset into the folded text indexes the original -- which is
#: what lets the continuation be extracted from the source as it is really written.
_FOLD = str.maketrans(
    {
        "\u2010": "-",
        "\u2011": "-",
        "\u2012": "-",
        "\u2013": "-",
        "\u2014": "-",
        "\u2015": "-",
        "\u2212": "-",
        "\u00ad": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u02bc": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u00a0": " ",
        # The one character whose ``str.lower()`` expands, so folding it here -- before
        # ``.lower()`` runs -- is what keeps ``_fold`` length-preserving. It also
        # widens matching, like the dash entries above, and symmetrically: a quote
        # typed with a dotless ``I`` finds an ``İ`` source and a quote carrying ``İ``
        # finds a plain-``I`` source.
        #
        # Why one entry is enough: Unicode gives ``str.lower()`` exactly one
        # context-sensitive rule, Final_Sigma, and both of its outputs are single code
        # points (``σ`` and ``ς``), so no context can change a length. U+0130 is then
        # the only length-changer left, which a sweep of every code point confirms.
        # The other way the offsets break is nearer to hand: this table is edited here,
        # so a one-to-many entry added later would do it, which is what
        # ``test_every_fold_entry_maps_one_character_to_one`` exists to catch.
        # A second sweep inside a two-character string agrees, though it fixes the
        # leading character rather than exhausting contexts -- all pairs would be
        # ~1.2e12 strings -- so it corroborates the rule above rather than proving it.
        "\u0130": "I",
    }
)


def _fold(text: str) -> str:
    """Fold *text* for matching without changing its length.

    Length preservation is what lets an offset found in the fold index the original,
    and it is not free: ``str.lower()`` expands U+0130 to two code points, so the
    table maps that character first, and that one entry is enough for a reason rather
    than a sample: Unicode gives ``str.lower()`` exactly one context-sensitive rule,
    Final_Sigma, whose two outputs are both single code points, so no context can
    change a length. U+0130 is then the only length-changer, which a sweep of every
    code point confirms; a second sweep inside a two-character string agrees but fixes
    the leading character rather than exhausting contexts, so it corroborates the rule
    rather than establishing it. ``find_truncation`` still checks the two lengths, as
    a backstop against a future Python widening the set -- or, likelier, against a
    one-to-many entry being added to the table above.

    >>> len(_fold("don\u2019t \u2014 L\u2010aspartate")) == len("don\u2019t \u2014 L\u2010aspartate")
    True
    >>> _fold("L\u2010Aspartate\u2014X")
    'l-aspartate-x'

    The premise the argument above rests on, pinned because nothing else exercises it:
    Final_Sigma changes *which* sigma is produced, never how many code points it takes.

    >>> "\u03a3".lower(), "\u0391\u03a3".lower()[-1]
    ('σ', 'ς')
    >>> len("\u03a3".lower()), len("\u0391\u03a3".lower())
    (1, 2)

    The expansion that would otherwise break the offsets, pinned so a regression in
    the fold table shows up here:

    >>> len(_fold("\u0130stanbul")) == len("\u0130stanbul")
    True
    >>> _fold("\u0130stanbul")
    'istanbul'
    """
    return text.translate(_FOLD).lower()


class CutKind(str, Enum):
    """How certainly a hyphen-terminal quote is incomplete."""

    MID_WORD = "mid_word"
    """The source continues with a word character: a word broken in half."""

    TOKEN_BOUNDARY = "token_boundary"
    """The source continues after a space: the quote ends on a whole token."""


@dataclass(frozen=True)
class Truncation:
    """A hyphen-terminal quote and the text that completes it.

    Attributes:
        quote: The quote as stored, with surrounding whitespace stripped.
        continuation: The next whole token in the source, which the cut removed.
        kind: Which of the two cases this is; see :class:`CutKind`.
    """

    quote: str
    continuation: str
    kind: CutKind

    @property
    def completed(self) -> str:
        """The quote with its cut word made whole again.

        A mid-word cut is repaired by joining directly; a token-boundary cut needs
        the space the source has::

            >>> Truncation("both (R)-", "and", CutKind.TOKEN_BOUNDARY).completed
            'both (R)- and'
            >>> Truncation("of L-aspartate-", "4-semialdehyde", CutKind.MID_WORD).completed
            'of L-aspartate-4-semialdehyde'

        This is a *proposal*, not a verified quote: it extends to one token, which
        is enough to make the word whole and rarely enough to make the sentence so.
        Re-check any edit with ``just validate-quotes``.
        """
        joiner = "" if self.kind is CutKind.MID_WORD else " "
        return f"{self.quote}{joiner}{self.continuation}"


def _delimited_token(text: str) -> str | None:
    """The whole delimited name at the start of *text*, or ``None``.

    ``_TOKEN`` needs a word character first, so it cannot see a continuation that
    opens on a bracket. Those are not punctuation to be skipped: they carry the part
    of the metabolite name the cut removed. The span runs to the matching closer,
    counting nesting, plus any word characters that follow it, because the closer is
    usually mid-name:

        >>> _delimited_token("(5-phospho-D-ribosyl)glycinamide from PRPP")
        '(5-phospho-D-ribosyl)glycinamide'

    A closer may enclose a space, so the span is not whitespace-delimited:

        >>> _delimited_token("[cytochrome c] + 2 H2O")
        '[cytochrome c]'

    The closer is often mid-name on a hyphen, so the tail may start with one:

        >>> _delimited_token("(S)-isomers of the substrate")
        '(S)-isomers'

    Nesting is counted rather than assumed absent:

        >>> _delimited_token("(N(1)-methyl)adenine and more")
        '(N(1)-methyl)adenine'

    The scan covers one line. A closer further down the record is not this name's
    closer, and a span reaching it would carry the next line's margin, so an opener
    unbalanced *within the line* falls back to the whitespace-delimited token:

        >>> _delimited_token("(unclosed and then more text")
        '(unclosed'
        >>> _delimited_token("(unclosed text\\nCC   a closer) later")
        '(unclosed'

    The fallback clears the same bar as a ``_TOKEN`` completion, which never ends on a
    hyphen, so a first token that is itself wrap-cut offers nothing rather than another
    hyphen-terminal string -- while a charge sign, which ``_fold`` also maps to a
    hyphen, is not a wrap and is kept:

        >>> _delimited_token("(5-phospho- and more text") is None
        True
        >>> _delimited_token("(HCO3\u2212 and more text")
        '(HCO3\u2212'

    A bare opener names nothing:

        >>> _delimited_token("( and more text") is None
        True

    A brace is not a delimiter here, so an evidence tag is not offered as chemistry:

        >>> _delimited_token("{ECO:0000255|HAMAP-Rule:MF_00001} rest") is None
        True

    Text that does not open on a delimiter is not this function's business:

        >>> _delimited_token("glycinamide") is None
        True
    """
    if not text or text[0] not in _DELIMITERS:
        return None
    # One line only. The caller has already consumed the wrap and stripped the margin
    # at position 0, so a span crossing a line break would embed the next line's
    # margin -- the defect the margin fix closed. It also makes the fallback below
    # reachable: scanning the whole remainder nearly always finds *some* closer.
    line = text.split("\n", 1)[0]
    opener = line[0]
    closer = _DELIMITERS[opener]
    depth = 0
    for i, ch in enumerate(line):
        if ch == opener:
            depth += 1
        elif ch == closer:
            depth -= 1
            if depth == 0:
                tail = _DELIMITED_TAIL.match(line[i + 1 :])
                return line[: i + 1] + (tail.group(0) if tail else "")
    # Unbalanced within the line: the whitespace-delimited token, not the remainder.
    # It has to clear the same bar as a ``_TOKEN`` completion, which never ends on a
    # hyphen -- that is what makes a completed quote complete. A first token that is
    # itself wrap-cut (``(5-phospho-``) would leave the completion hyphen-terminal: a
    # repair that repairs nothing, so offer none.
    fallback = line.split()[0]
    if not any(ch.isalnum() for ch in fallback):
        # Nothing nameable: a bare opener, and also `(+` or `([`. Conversely
        # ``isalnum`` admits superscript digits, so `(²` passes -- both edges are
        # vanishingly rare and the check errs towards offering nothing.
        return None
    if _fold(fallback).endswith("-") and fallback[-1] not in _CHARGE_SIGNS:
        # A wrap hyphen, so the completion would still be hyphen-terminal. The charge
        # signs are excluded because ``_fold`` maps them to a hyphen too, and a charge
        # is not a wrap -- that is the distinction the charge rule turns on, and
        # testing the folded form alone would lose it one level down.
        return None
    return fallback


def find_truncation(quote_text: str, source_text: str) -> Truncation | None:
    """Return the completion of *quote_text* in *source_text*, or ``None``.

    ``None`` means the check has nothing to say: the quote does not end on a
    hyphen, the source does not contain it, or the quote runs to the end of the
    source so there is nothing to complete it with.

    Args:
        quote_text: A ``supporting_text`` value.
        source_text: The raw source, line breaks intact. Breaks are significant --
            they are what distinguishes a wrapped word from two words -- so do not
            pass pre-collapsed text.

    Returns:
        The :class:`Truncation`, or ``None``.
    """
    quote = quote_text.strip()
    folded_quote = _fold(quote)
    if not folded_quote.endswith("-"):
        return None

    folded_source = _fold(source_text)
    if len(folded_source) != len(source_text):
        # A backstop that should never fire: ``_FOLD`` maps U+0130, the only character
        # whose ``str.lower()`` expands, so the fold is length-preserving. It is kept
        # because every offset below indexes the ORIGINAL by a position found in the
        # fold, and the charge rule *decides* on one of those characters rather than
        # merely slicing at it. Equality is sufficient and not merely necessary: no
        # code point's lowercase is shorter, so a grower cannot be cancelled out by a
        # shrinker and equal totals force a 1:1 correspondence at every position.
        return None

    tokens = folded_quote.split()
    if not tokens:
        return None
    match = re.search(_GAP.join(re.escape(t) for t in tokens), folded_source)
    if match is None:
        return None

    if source_text[match.end() - 1] in _CHARGE_SIGNS:
        # A charge or a genotype superscript in the *source*, not a word a wrap broke
        # in half. What follows is apparatus -- a citation, a measurement, a reference
        # marker -- so completing it would assert a defect that is not there. Keyed on
        # the source because that is what the claim is about: a wrap hyphen in a flat
        # file or a cached paper is always ASCII, while the quote is the one string an
        # agent typed or copied, and PDF extraction yields U+2212 over an ASCII hyphen.
        return None

    # The fold is length-preserving, so this offset is valid in the original.
    rest = source_text[match.end() :]
    if not rest or not rest.strip():
        return None

    gap = rest[: len(rest) - len(rest.lstrip())]
    # A space (and only a space) makes the hyphen a real token boundary; a line
    # break is how a wrapped word looks, so it stays a mid-word cut.
    kind = (
        CutKind.TOKEN_BOUNDARY
        if gap and "\n" not in gap and "\r" not in gap
        else CutKind.MID_WORD
    )

    # The gap above decided the kind; the margin itself is not part of the record's
    # text, so it must not become the completion.
    stripped = _LINE_CODE_MARGIN.sub("", rest.lstrip())
    token = _TOKEN.match(stripped)
    if token is None:
        # A continuation opening on a bracket is a chemical name, not punctuation to
        # skip: dropping the finding loses exactly the moiety the cut removed.
        continuation = _delimited_token(stripped)
        if continuation is None:
            return None
        consumed = len(continuation)
    else:
        continuation = token.group(0)
        consumed = token.end()
    if _is_suspension(continuation, stripped[consumed:]):
        # A suspended hyphen: real punctuation, so the quote ends on a whole token
        # however the source wraps there.
        kind = CutKind.TOKEN_BOUNDARY
    return Truncation(quote=quote, continuation=continuation, kind=kind)


# --------------------------------------------------------------------------- #
# Corpus scan
# --------------------------------------------------------------------------- #


#: Gene reviews, which ``quote_check.DEFAULT_GLOBS`` deliberately omits.
GENE_REVIEW_GLOB = "genes/*/*/*-ai-review.yaml"


def audit_files(project_root: Path = PROJECT_ROOT) -> list[Path]:
    """Every file this audit scans: ``quote_check``'s default scope plus gene reviews.

    ``quote_check`` leaves ``*-ai-review.yaml`` out of its defaults on the grounds that
    ``validator.py`` already checks those quotes. That rationale does not carry over
    here: ``validator.py`` checks whether a gene-review quote *matches* its source, and
    nothing checks whether it was *cut*. Inheriting the narrower scope would silently
    exclude the largest holder of ``supporting_text`` in the repository while reporting
    a count as if it covered everything.
    """
    files = set(default_files(project_root))
    files.update(
        path
        for path in project_root.glob(GENE_REVIEW_GLOB)
        if not any(part in EXCLUDED_PARTS for part in path.parts)
    )
    return sorted(files)


def source_renderings_for(
    reference_id: str, project_root: Path = PROJECT_ROOT
) -> tuple[str, ...]:
    """Every rendering of *reference_id*'s source that a quote may match.

    A UniProt flat file is also offered with its two-letter line codes removed,
    exactly as ``validate-quotes`` offers it. Without that rendering a quote
    wrapped inside a ``CC`` block appears to be completed by the token ``CC``,
    which is the file's left margin rather than anything the record says.
    """
    if local_prefix(reference_id) is not None:
        path = resolve_local_source(reference_id, project_root)
        if path is None or not path.exists():
            return ()
        return source_renderings(path, path.read_text(errors="replace"))
    if literature_prefix(reference_id) is not None:
        text = _cached_text(reference_id, project_root / "publications")
        return (text,) if text is not None else ()
    return ()


@dataclass(frozen=True)
class Finding:
    """One truncated quote, located in the corpus."""

    file: Path
    yaml_path: str
    reference_id: str
    truncation: Truncation


def scan_document(path: Path, project_root: Path = PROJECT_ROOT) -> list[Finding]:
    """Return every truncated quote in the YAML document at *path*.

    A file that does not parse yields no findings rather than aborting the run:
    ``quote_check`` counts such files and carries on, and an audit that died on the
    first one would report a partial count as though it were complete.
    """
    try:
        data = yaml.safe_load(path.read_text())
    except yaml.YAMLError:
        return []
    findings: list[Finding] = []
    for quote in iter_quotes(data):
        if not quote.reference_id or not _fold(quote.text.strip()).endswith("-"):
            continue
        cut = None
        # Most-processed rendering first: for a UniProt flat file the de-prefixed
        # one is the only rendering whose next token is the record's own text.
        for rendering in reversed(
            source_renderings_for(quote.reference_id, project_root)
        ):
            cut = find_truncation(quote.text, rendering)
            if cut is not None:
                break
        if cut is not None:
            findings.append(
                Finding(
                    file=path,
                    yaml_path=quote.path,
                    reference_id=quote.reference_id,
                    truncation=cut,
                )
            )
    return findings


def _display_path(path: Path) -> Path | str:
    """*path* relative to the repository when it is inside it, else as given.

    A file passed by absolute path from outside the checkout must not crash the run,
    which ``Path.relative_to`` would do.
    """
    if not path.is_absolute():
        return path
    try:
        return path.relative_to(PROJECT_ROOT)
    except ValueError:
        return path


def main(argv: Sequence[str] | None = None) -> int:
    """Report truncated quotes across the corpus.

    Exits 0 whatever it finds: the mid-word cases are defects, but repairing them
    edits curated prose, so this reports rather than gates.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "files", nargs="*", type=Path, help="YAML files (default: the corpus)"
    )
    parser.add_argument(
        "--kind",
        choices=[k.value for k in CutKind],
        help="report only this kind of cut",
    )
    args = parser.parse_args(argv)

    paths = args.files or audit_files()
    counts: dict[CutKind, int] = {k: 0 for k in CutKind}
    for path in paths:
        for finding in scan_document(path):
            if args.kind and finding.truncation.kind.value != args.kind:
                continue
            counts[finding.truncation.kind] += 1
            rel = _display_path(path)
            print(f"{rel}: {finding.yaml_path} [{finding.truncation.kind.value}]")
            print(f"    quote:     ...{finding.truncation.quote[-70:]}")
            print(f"    completed: ...{finding.truncation.completed[-70:]}")
    total = sum(counts.values())
    print(
        f"\n{total} truncated quote(s): "
        f"{counts[CutKind.MID_WORD]} mid-word, {counts[CutKind.TOKEN_BOUNDARY]} at a token boundary"
    )
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
