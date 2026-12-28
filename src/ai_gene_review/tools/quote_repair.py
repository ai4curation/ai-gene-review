"""Classify ``supporting_text`` quotes that are not verifiable evidence, and how to repair each.

The rule (issue 10425): a quote is verbatim in a cached, re-fetchable source, or it is not
evidence. This tool ignores every baseline file and sorts each offending quote into one
:class:`RepairClass`. It never writes prose: a repaired quote is a slice of its source.

Quotes looked at:

- those listed in ``conf/local_quote_baseline.yaml`` / ``conf/lrv_upgrade_baseline.yaml``
  that still fail (the files named there are re-checked with the lists ignored);
- ``file:`` / ``Reactome:`` quotes outside ``supported_by`` and ``findings`` (such as
  ``knowledge_gaps[].provenance[]``) that fail: the gene-review check never reads them;
- every quote citing ``GO_REF:``, which describes a method and not the gene;
- every quote citing ``UniProt:`` / ``UniProtKB:``, which no check reads. It is matched
  against the cached flat file of that accession, by the rule used for ``file:`` quotes.

Matching rule for a failing quote, applied to each ``...``-separated part:

1. *Exact*: the part occurs in the source once whitespace, dashes, quote marks and Unicode
   compatibility forms are folded. A part cut inside a word is completed from the source.
2. *Best match*: the source passage with the smallest word-level edit distance to the part
   (words as the reference validator normalises them). Accepted when all of these hold:

   - similarity, ``1 - distance / max(words)``, is at least :data:`THRESHOLD`;
   - the part has at least :data:`MIN_WORDS` words;
   - no different passage elsewhere in the source scores within :data:`MARGIN`;
   - every number-bearing word of the part is in the passage;
   - the words that set direction or negation (:data:`POLARITY`) are the same in both;
   - no content word of the part is replaced by a different one ("cytosol" by "nucleus").

3. Otherwise there is no clear match. If another cached file of the same gene holds the
   quote verbatim, the citation is wrong and is pointed at that file. If not, a passage
   chosen by a curator from the *same* cited source may replace it (``--requotes``, a YAML
   list of ``file``, ``reference_id``, ``text`` and ``passage``). Failing both, the quote is
   removed.

Every replacement must pass the repository's own check, or the quote is removed; a chosen
passage that does not is an error. A claim left with nothing but UniProt labels loses those
quotes too, since validation rejects them as support.

``prune`` then drops what no longer fails from the baselines. ``dry-run`` reports; ``apply`` edits the YAML text in place, touching only the affected
values, and refuses a file whose result is not exactly the intended data.
"""

from __future__ import annotations

import copy
import difflib
import random
import re
import unicodedata
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from enum import Enum
from functools import lru_cache, partial
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

import numpy as np
import typer
import yaml

from ai_gene_review.tools.review_row_edit import (
    RowEditError,
    _apply,
    _Change,
    _content_end,
    _line,
    _scalar_change,
    _scalar_text,
)
from ai_gene_review.validation.local_source_text import (
    BASELINE_PATH as LOCAL_BASELINE,
    PROJECT_ROOT,
    find_local_quote_failures,
    iter_local_quote_items,
    local_prefix,
    quote_digest,
    resolve_local_source,
    source_renderings,
)
from ai_gene_review.validation.lrv_upgrade_baseline import (
    BASELINE_PATH as LITERATURE_BASELINE,
    iter_failures,
    iter_quote_check_failures,
    read_baseline_file,
    write_baseline,
)
from ai_gene_review.validation.quote_check import (
    FAILURES,
    Outcome,
    Quote,
    check_quote,
    default_files,
    iter_quotes,
)
from ai_gene_review.validation.supporting_text import build_supporting_text_validator
from ai_gene_review.validation.uniprot_quote_source import (
    DR_GO_CHECK,
    label_only_support_findings,
    quote_source_findings,
)

THRESHOLD = 0.8
MARGIN = 0.1
MIN_WORDS = 5

#: Word stems that set the direction or sign of a statement.
POLARITY = re.compile(
    r"^(not|no|non|never|neither|nor|none|without|cannot|unlike|except|fail|lack|absen|"
    r"unable|independent|increas|decreas|reduc|enhanc|elevat|lower|higher|promot|inhibit|"
    r"activat|inactivat|repress|suppress|stimulat|block|prevent|positive|negative|"
    r"upregulat|downregulat|up|down|gain|loss|lost)"
)
#: Two adjacent characters inside one word or number ("ce|ll", "2.|4", "0|.6").
_WORD_EDGE = re.compile(r"[^\W_]{2}|\.\d|\d\.")
#: Names of a gene folder's source files, as opposed to our own prose: notes, analysis results, and
#: research files written by an agent or by hand when provider research failed.
_SOURCE_FILE = re.compile(r"research(?!.*(?:manual|claude-?code|codex)).*\.md$|-uniprot\.txt$")
_UNIPROT_REF = re.compile(r"^uniprot(?:kb)?:([A-Z0-9]+)", re.I)
_ACCESSIONS = re.compile(r"^AC   (.*)$", re.M)
_PATH_STEP = re.compile(r"([^.\[\]]+)|\[(\d+)\]")
_FOLD = {ord(c): "-" for c in "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"} | {
    ord("“"): '"', ord("”"): '"', ord("‘"): "'", ord("’"): "'", ord("′"): "'",
    ord("\u200b"): "", ord("\ufeff"): "", ord("\u00ad"): "",
}


class RepairClass(str, Enum):
    """What to do with an offending quote."""

    EXACT = "exact"
    BEST_MATCH = "best_match"
    REPOINT = "repoint_to_other_file"
    REQUOTE = "requote_from_same_source"
    NO_MATCH = "no_match_remove"
    DR_GO_ONLY = "dr_go_only_remove"
    GO_REF = "go_ref_remove"
    UNIPROT_TO_FILE = "uniprot_to_file"
    UNIPROT_NO_MATCH = "uniprot_no_match_remove"
    LABEL_ONLY = "label_only_remove"


REMOVALS = frozenset(
    {RepairClass.NO_MATCH, RepairClass.DR_GO_ONLY, RepairClass.GO_REF, RepairClass.UNIPROT_NO_MATCH,
     RepairClass.LABEL_ONLY}
)


@dataclass(frozen=True)
class Match:
    """The source passage found for a quote, or why none was accepted."""

    repair: RepairClass
    passage: str = ""
    similarity: float = 0.0
    reason: str = ""


@dataclass(frozen=True)
class Decision:
    """The repair decided for one quote at one place in one file."""

    file: str
    path: str
    reference_id: str
    text: str
    repair: RepairClass
    new_text: str = ""
    new_reference_id: str = ""
    similarity: float = 0.0
    reason: str = ""


#: Passages a curator chose from the cited source, by ``(file, reference id, squashed quote)``.
Requotes = Dict[Tuple[str, str, str], str]


@dataclass(frozen=True)
class Listed:
    """The files each baseline names.

    A failing quote the gene-review check reads is either in one of these files or already
    blocks validation, so other files need no re-check for those quotes.
    """

    local: frozenset = frozenset()
    literature: frozenset = frozenset()


@dataclass(frozen=True)
class Claim:
    """An annotation row or core function whose evidence is gone after the repair."""

    file: str
    path: str
    term_id: str
    label: str
    evidence_type: str
    action: str
    cause: str


# --- Matching ---


def fold(text: str) -> Tuple[str, List[int]]:
    """Fold whitespace and Unicode forms; return the text and each character's source offset.

    Characters are folded one at a time to keep the offsets, so a letter followed by a
    combining accent does not fold to the single accented character.

    >>> fold("a\\u2011b  \\n c")
    ('a-b c', [0, 1, 2, 3, 7])
    """
    chars: List[str] = []
    offsets: List[int] = []
    for i, ch in enumerate(text):
        for out in unicodedata.normalize("NFKC", ch.translate(_FOLD)).translate(_FOLD):
            if out.isspace():
                if chars and chars[-1] == " ":
                    continue
                out = " "
            chars.append(out)
            offsets.append(i)
    return "".join(chars), offsets


_folded_source = lru_cache(maxsize=16)(fold)


def _squash(text: str) -> str:
    return " ".join(text.split())


def find_exact(part: str, source: str) -> Optional[str]:
    """The source text of *part*, matched after folding and completed to whole words.

    >>> find_exact("binds  the recep", "It binds the\\nreceptor.")
    'binds the receptor.'
    >>> find_exact("binds a", "It binds the receptor.") is None
    True
    """
    needle = fold(part)[0].strip()
    text, offsets = _folded_source(source)
    at = text.find(needle) if needle else -1
    if at < 0:
        return None
    start, end = offsets[at], offsets[at + len(needle) - 1] + 1
    if start and _WORD_EDGE.fullmatch(source[start - 1:start + 1]):
        while start and not source[start - 1].isspace():
            start -= 1
    if _WORD_EDGE.fullmatch(source[end - 1:end + 1]):
        while end < len(source) and not source[end].isspace():
            end += 1
    return _squash(source[start:end])


@lru_cache(maxsize=200_000)
def _normal_words(word: str) -> Tuple[str, ...]:
    validator, _ = build_supporting_text_validator()
    return tuple(validator.normalize_text(word).split())


@lru_cache(maxsize=16)
def words(text: str) -> Tuple[Tuple[str, int, int], ...]:
    """Normalised words of *text*, each with the source span of the token it came from.

    >>> words("Binds IL-6.")
    (('binds', 0, 5), ('il', 6, 11), ('6', 6, 11))
    """
    return tuple(
        (w, m.start(), m.end()) for m in re.finditer(r"\S+", text) for w in _normal_words(m.group())
    )


def _end_distances(query: np.ndarray, source: np.ndarray) -> np.ndarray:
    """Edit distance from *query* to the best source span ending at each position."""
    index = np.arange(len(source) + 1)
    row = np.zeros(len(source) + 1)
    for i, word in enumerate(query, 1):
        step = np.empty(len(source) + 1)
        step[0] = i
        step[1:] = np.minimum(row[:-1] + (source != word), row[1:] + 1)
        row = np.minimum.accumulate(step - index) + index
    return row


def best_span(query: Sequence[str], source: Sequence[str]) -> Tuple[float, int, int]:
    """``(similarity, start, end)`` of the source span nearest to *query*, by word edit distance.

    >>> best_span(["a", "b", "c", "d"], ["x", "a", "b", "z", "c", "d", "y"])
    (0.8, 1, 6)
    """
    ids: Dict[str, int] = {}
    q = np.array([ids.setdefault(w, len(ids)) for w in query])
    s = np.array([ids.get(w, -1) for w in source], dtype=int)
    if not len(s):
        return 0.0, 0, 0
    ends = _end_distances(q, s)
    end = int(ends.argmin())
    starts = _end_distances(q[::-1], s[:end][::-1])
    start = end - int(starts.argmin())
    return float(1 - ends[end] / max(len(q), end - start)), start, end


def _polarity(tokens: Sequence[str]) -> Counter:
    return Counter(m.group(1) for t in tokens if (m := POLARITY.match(t)))


def substituted_words(query: Sequence[str], found: Sequence[str]) -> List[str]:
    """Content words of *query* that *found* has a different word in place of.

    Words left out, short words and inflections of the same word do not count.

    >>> substituted_words("found in the cytosol of cells".split(), "found in the nucleus of cells".split())
    ['cytosol']
    >>> substituted_words("cells show an increase in size".split(), "cells show increases in size".split())
    []
    """
    replaced = []
    matcher = difflib.SequenceMatcher(None, query, found, autojunk=False)
    for tag, a, b, c, d in matcher.get_opcodes():
        if tag == "replace":
            others = found[c:d]
            replaced += [
                w for w in query[a:b]
                if len(w) > 3 and w.isalpha() and not any(o[:4] == w[:4] for o in others)
            ]
    return replaced


def _match_part(part: str, source: str) -> Match:
    """Match one ``...``-free part of a quote against one text."""
    exact = find_exact(part, source)
    if exact is not None:
        return Match(RepairClass.EXACT, exact, 1.0)
    query = [w for w, _, _ in words(part)]
    if len(query) < MIN_WORDS:
        return Match(RepairClass.NO_MATCH, reason="too_short")
    tokens = words(source)
    similarity, start, end = best_span(query, [w for w, _, _ in tokens])
    if end <= start:
        return Match(RepairClass.NO_MATCH, reason="below_threshold")
    found = [w for w, _, _ in tokens[start:end]]
    passage = _squash(source[tokens[start][1]:tokens[end - 1][2]]).rstrip(",;:")
    # A record sentence reads "text. {evidence}.", so without its evidence tag it ends in two stops.
    passage = re.sub(r"(?<!\.)\.\.$", ".", passage)

    def reject(reason: str) -> Match:
        return Match(RepairClass.NO_MATCH, passage, similarity, reason)

    if similarity < THRESHOLD:
        return reject("below_threshold")
    if not {w for w in query if re.search(r"\d", w)} <= set(found):
        return reject("number")
    if _polarity(query) != _polarity(found):
        return reject("polarity")
    if substituted_words(query, found):
        return reject("substitution")
    for rest in (tokens[:start], tokens[end:]):
        other = [w for w, _, _ in rest]
        rival, a, b = best_span(query, other)
        if rival > similarity - MARGIN and other[a:b] != found:
            return reject("ambiguous")
    return Match(RepairClass.BEST_MATCH, passage, similarity)


def _match_in(parts: Sequence[str], source: str) -> Match:
    """Match every part in one text; a quote is only as good as its worst part."""
    matches = [_match_part(p, source) for p in parts]
    failed = [m for m in matches if m.repair is RepairClass.NO_MATCH]
    if failed:
        return min(failed, key=lambda m: m.similarity)
    best = any(m.repair is RepairClass.BEST_MATCH for m in matches)
    return Match(
        RepairClass.BEST_MATCH if best else RepairClass.EXACT,
        " ... ".join(m.passage for m in matches),
        min(m.similarity for m in matches),
    )


def match_quote(quote: str, sources: Sequence[str]) -> Match:
    """Find the source passage for *quote* in whichever of *sources* holds it best."""
    validator, _ = build_supporting_text_validator()
    parts = [p for p in validator._split_query(quote) if _normal_words(p)] or [quote.strip(" []")]
    return max(
        (_match_in(parts, source) for source in sources),
        key=lambda m: (m.repair is not RepairClass.NO_MATCH, m.similarity),
        default=Match(RepairClass.NO_MATCH, reason="no_source"),
    )


# --- Reading quotes and their sources ---


def source_texts(reference_id: str, root: Path = PROJECT_ROOT) -> Tuple[str, ...]:
    """The cached texts a quote of *reference_id* may come from (none when it is not cached)."""
    if local_prefix(reference_id) is not None:
        source = resolve_local_source(reference_id, root)
        return () if source is None else source_renderings(source, source.read_text(encoding="utf-8"))
    validator, _ = build_supporting_text_validator()
    reference = validator.fetcher.fetch(reference_id)
    return tuple(validator.searchable_texts(reference)) if reference else ()


def accessions(record: Path) -> List[str]:
    """Accessions of a UniProt flat file.

    >>> accessions(PROJECT_ROOT / "genes/human/TP53/TP53-uniprot.txt")[0]
    'P04637'
    """
    with record.open(encoding="utf-8") as handle:
        head = handle.read(4000)
    return [a.strip() for line in _ACCESSIONS.findall(head) for a in line.split(";") if a.strip()]


def index_records(root: Path) -> Dict[str, str]:
    """``{accession: file id}`` for the cached record of every gene; the primary accession wins."""
    primary: Dict[str, str] = {}
    secondary: Dict[str, str] = {}
    for record in sorted(root.glob("genes/*/*/*-uniprot.txt")):
        if record.name != f"{record.parent.name}-uniprot.txt":
            continue
        file_id = f"file:{record.relative_to(root / 'genes').as_posix()}"
        # A gene without a UniProt entry (a non-coding RNA) has a note here and no accession.
        for rank, accession in enumerate(accessions(record)):
            (secondary if rank else primary).setdefault(accession, file_id)
    return secondary | primary


def sibling_source(quote: str, review: Path, root: Path) -> str:
    """Another source file of the same gene that holds *quote* verbatim, as a ``file:`` id, or ``""``.

    Only provider research and the UniProt record count. Notes, manual research and analysis
    results do not: a quote found there is usually our prose quoting the very source that does
    not contain it. The record
    comes first, because research files paste its text into their prompts.
    """
    if len(words(quote)) < MIN_WORDS:
        return ""
    for path in sorted(review.parent.rglob("*"), key=lambda p: (not p.name.endswith("-uniprot.txt"), p)):
        if _SOURCE_FILE.search(path.name) and path.is_file():
            file_id = f"file:{path.relative_to(root / 'genes').as_posix()}"
            if check_quote(Quote("", file_id, quote), root).outcome is Outcome.VERIFIED:
                return file_id
    return ""


def cached_record(accession: str, review: Path, root: Path, records: Dict[str, str]) -> Optional[str]:
    """The ``file:`` id of the cached record for *accession*: the gene's own, else any gene's."""
    own = review.parent / f"{review.parent.name}-uniprot.txt"
    if own.is_file() and accession in accessions(own):
        return f"file:{own.relative_to(root / 'genes').as_posix()}"
    return records.get(accession)


def _load(path: Path) -> Any:
    return yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)


def _literature_failures(path: Path) -> Iterator[Quote]:
    find = iter_failures if path.name.endswith("-ai-review.yaml") else iter_quote_check_failures
    for failure in find([path]):
        yield Quote(failure.path, failure.reference_id, failure.text)


def _repair(quote: Quote, file: str, reference_id: str, root: Path, requotes: Requotes) -> Decision:
    """Decide the repair of a failing quote whose source should hold it."""
    assert quote.reference_id is not None
    chosen = requotes.get((file, quote.reference_id, _squash(quote.text)))
    match = (
        Match(RepairClass.NO_MATCH) if chosen is not None
        else match_quote(quote.text, source_texts(reference_id, root))
    )
    if match.repair is not RepairClass.NO_MATCH:
        outcome = check_quote(Quote(quote.path, reference_id, match.passage), root).outcome
        if outcome is Outcome.DR_GO_ONLY:
            match = Match(RepairClass.DR_GO_ONLY)
        elif outcome is not Outcome.VERIFIED:
            match = Match(RepairClass.NO_MATCH, match.passage, match.similarity, "fails_check")
    other = ""
    if match.repair is RepairClass.NO_MATCH:
        # A finding's source is the reference it sits under, so its quote cannot cite another file.
        if chosen is None and file.startswith("genes/") and not quote.path.startswith("references["):
            other = sibling_source(quote.text, root / file, root)
        if other:
            match = Match(RepairClass.REPOINT, quote.text, 1.0)
        elif chosen is not None:
            outcome = check_quote(Quote(quote.path, reference_id, chosen), root).outcome
            if outcome is not Outcome.VERIFIED:
                raise ValueError(f"{file}: chosen passage is {outcome.value} in {reference_id}: {chosen!r}")
            match = Match(RepairClass.REQUOTE, _squash(chosen))
    return Decision(
        file, quote.path, quote.reference_id, quote.text, match.repair,
        new_text=match.passage, new_reference_id=other, similarity=match.similarity, reason=match.reason,
    )


def _uniprot(
    quote: Quote, path: Path, file: str, root: Path, records: Dict[str, str], requotes: Requotes
) -> Decision:
    """Decide the repair of a quote citing a UniProt accession.

    A quote that is not verbatim in the cached record goes through the same repairs as a
    failing ``file:`` quote of that record, and is cited to the record either way.
    """
    assert quote.reference_id is not None
    accession = _UNIPROT_REF.match(quote.reference_id)
    target = cached_record(accession.group(1).upper(), path, root, records) if accession else None
    if target is None:
        return Decision(file, quote.path, quote.reference_id, quote.text,
                        RepairClass.UNIPROT_NO_MATCH, reason="no_cached_record")
    outcome = check_quote(Quote(quote.path, target, quote.text), root).outcome
    if outcome is Outcome.VERIFIED:
        return Decision(file, quote.path, quote.reference_id, quote.text,
                        RepairClass.UNIPROT_TO_FILE, quote.text, target, 1.0)
    if outcome is Outcome.DR_GO_ONLY:
        return Decision(file, quote.path, quote.reference_id, quote.text,
                        RepairClass.DR_GO_ONLY, new_reference_id=target)
    decision = _repair(quote, file, target, root, requotes)
    if decision.repair is RepairClass.NO_MATCH:
        return replace(decision, repair=RepairClass.UNIPROT_NO_MATCH)
    return replace(decision, new_reference_id=decision.new_reference_id or target)


def scan_file(
    path: Path, root: Path, records: Dict[str, str], listed: Listed = Listed(), requotes: Optional[Requotes] = None
) -> List[Decision]:
    """Decide the repair of every offending quote in one file."""
    data = _load(path)
    requotes = requotes or {}
    file = path.relative_to(root).as_posix()
    seen_by_check = {f"{p}.supporting_text" for p, _, _ in iter_local_quote_items(data)}
    decisions = []
    for quote in iter_quotes(data):
        ref = quote.reference_id or ""
        if ref.startswith("GO_REF:"):
            decisions.append(Decision(file, quote.path, ref, quote.text, RepairClass.GO_REF))
        elif _UNIPROT_REF.match(ref):
            decisions.append(_uniprot(quote, path, file, root, records, requotes))
        elif local_prefix(ref) is not None and (file in listed.local or quote.path not in seen_by_check):
            outcome = check_quote(quote, root).outcome
            if outcome is Outcome.DR_GO_ONLY:
                decisions.append(Decision(file, quote.path, ref, quote.text, RepairClass.DR_GO_ONLY))
            elif outcome in FAILURES:
                decisions.append(_repair(quote, file, ref, root, requotes))
    if file in listed.literature:
        decisions += [
            _repair(q, file, q.reference_id or "", root, requotes) for q in _literature_failures(path)
        ]
    # An unused passage is an error: the quote it was chosen for would be removed without a word.
    used = {(file, d.reference_id, _squash(d.text)) for d in decisions if d.repair is RepairClass.REQUOTE}
    unused = {k for k in requotes if k[0] == file} - used
    if unused:
        raise ValueError(f"{file}: chosen passages that were not used: {sorted(k[1:] for k in unused)}")
    return _drop_label_only(data, decisions, root, file) if path.name.endswith("-ai-review.yaml") else decisions


def _drop_label_only(data: Any, decisions: List[Decision], root: Path, file: str) -> List[Decision]:
    """Turn the surviving quotes of each claim that is left with only labels into removals."""
    after = apply_to_data(data, decisions)
    by_path = {d.path: d for d in decisions}
    for claim in label_only_support_findings(after, quote_source_findings(after, root)):
        holder, _ = _node(data, claim)
        for i, item in enumerate(holder["supported_by"]):
            path = f"{claim}[{i}].supporting_text"
            old = by_path.get(path)
            if old is None or old.repair not in REMOVALS:
                by_path[path] = Decision(
                    file, path, item["reference_id"], item["supporting_text"], RepairClass.LABEL_ONLY
                )
    return list(by_path.values())


# --- Applying decisions to loaded data ---


def _node(data: Any, path: str) -> Tuple[Dict[str, Any], Optional[Dict[str, Any]]]:
    """The mapping holding the quote at *path*, and its enclosing ``references[]`` entry."""
    node, reference, previous = data, None, None
    for key, number in _PATH_STEP.findall(path)[:-1]:
        node = node[int(number)] if number else node[key]
        if number and previous == "references":
            reference = node
        previous = key
    return node, reference


def _drops_item(path: str, keys: Iterable[str]) -> bool:
    """Whether removing the quote at *path* removes the whole item, which has these *keys*.

    >>> _drops_item("a.supported_by[0].supporting_text", ["reference_id", "supporting_text"])
    True
    >>> _drops_item("references[0].findings[0].supporting_text", ["statement", "supporting_text"])
    False
    >>> _drops_item("references[0].findings[0].supporting_text", ["supporting_text"])
    True
    """
    return "supported_by[" in path.rsplit(".", 2)[-2] or set(keys) == {"supporting_text"}


def apply_to_data(data: Any, decisions: Sequence[Decision]) -> Any:
    """A copy of *data* with *decisions* applied.

    A removed quote takes its ``supported_by`` item with it, and the list when nothing is
    left in it; elsewhere (a finding, a provenance entry) only the ``supporting_text`` goes, unless
    it is all the item has. Items are found by identity, so a
    list shared through a YAML alias is edited once.
    """
    data = copy.deepcopy(data)
    dropped: set = set()
    emptied: set = set()
    kept: Dict[int, Dict[str, Any]] = {}
    for d in decisions:
        item, reference = _node(data, d.path)
        if d.repair in REMOVALS:
            if _drops_item(d.path, item):
                dropped.add(id(item))
            else:
                item.pop("supporting_text", None)
            continue
        if _squash(d.new_text) != _squash(d.text):
            item["supporting_text"] = _squash(d.new_text)
        if d.new_reference_id:
            key = next((k for k in ("reference_id", "source_id", "reference") if k in item), None)
            if key:
                item[key] = d.new_reference_id
            elif reference is not None:
                if reference["id"] in _original_references(data):
                    kept[id(reference)] = _entry_without_findings(reference)
                    for key in set(reference) - _MOVED_KEYS:
                        del reference[key]
                reference["id"] = d.new_reference_id
    if kept:
        data["references"] = [e for r in data["references"] for e in ([kept[id(r)]] if id(r) in kept else []) + [r]]

    def prune(node: Any) -> None:
        if isinstance(node, dict):
            for key, value in list(node.items()):
                if isinstance(value, list) and any(id(v) in dropped for v in value):
                    value[:] = [v for v in value if id(v) not in dropped]
                    emptied.update({id(value)} if not value else ())
                if id(value) in emptied:
                    del node[key]
        for value in node.values() if isinstance(node, dict) else node:
            if isinstance(value, (dict, list)):
                prune(value)

    prune(data)
    return data


def _original_references(data: Any) -> set:
    """The references that annotation rows name as their ``original_reference_id``.

    >>> _original_references({"existing_annotations": [{"original_reference_id": "PMID:1"}, {}]})
    {'PMID:1'}
    """
    rows = data.get("existing_annotations") or []
    return {row["original_reference_id"] for row in rows if "original_reference_id" in row}


#: What the cached record's entry takes over from an entry that an annotation still names. Anything
#: else, such as ``reference_review``, stays with the old entry and is not said twice.
_MOVED_KEYS = {"id", "title", "findings"}


def _entry_without_findings(reference: Dict[str, Any]) -> Dict[str, Any]:
    """The entry an annotation still names, when its findings move to the cached record's entry."""
    return {key: value for key, value in reference.items() if key != "findings"}


def _yaml_child(node: yaml.Node, step: Tuple[str, str]) -> yaml.Node:
    """The node one path step below *node*."""
    name, number = step
    if number:
        return node.value[int(number)]
    return next(value for key, value in node.value if key.value == name)


def _block_end(text: str, end: int) -> int:
    """Where the line block of a value the parser ends at *end* stops, comments after it excluded."""
    start, line_end = _line(text, end)
    # A block value ends at the next token, which may be indented; a one-line value ends in its line.
    return _content_end(text, start if not text[start:end].strip() else min(line_end + 1, len(text)))


def _entry_span(text: str, mapping: yaml.MappingNode, name: str) -> Tuple[int, int]:
    """The span whose removal deletes the key *name* and its value from a block mapping."""
    position = next(i for i, (key, _) in enumerate(mapping.value) if key.value == name)
    key, value = mapping.value[position]
    start, line_end = _line(text, key.start_mark.index)
    # An alias's value node is the anchored one, written elsewhere: the entry is then one line.
    aliased = value.start_mark.index < key.start_mark.index
    end = line_end + 1 if aliased else _block_end(text, value.end_mark.index)
    if not text[start:key.start_mark.index].strip():
        return start, min(end, len(text))
    # The key shares its line with the item's dash, which the next key takes over.
    if mapping.flow_style or position + 1 == len(mapping.value):
        raise RowEditError(f"{name} at offset {start} is in a flow mapping or is its item's only key")
    following = mapping.value[position + 1][0].start_mark.index
    if text[end:following].strip():
        raise RowEditError(f"a comment follows {name} at offset {start}")
    return key.start_mark.index, following


def _item_span(text: str, sequence: yaml.SequenceNode, position: int) -> Tuple[int, int]:
    """The span whose removal deletes one item of a block sequence."""
    item = sequence.value[position]
    start, _ = _line(text, item.start_mark.index)
    if text[start:item.start_mark.index].strip() != "-":
        raise RowEditError(f"item at offset {start} is not on a line of its own")
    return start, _block_end(text, item.end_mark.index)


def apply_to_text(text: str, decisions: Sequence[Decision]) -> str:
    r"""*text* with *decisions* applied, every other byte unchanged.

    Raises ``RowEditError`` unless the result loads as :func:`apply_to_data` says it should.

    >>> yml = "a:\n- why: y\n  supported_by:\n  - reference_id: GO_REF:1\n    supporting_text: x\n  # kept\n  z: 1\n"
    >>> d = Decision("f", "a[0].supported_by[0].supporting_text", "GO_REF:1", "x", RepairClass.GO_REF)
    >>> print(apply_to_text(yml, [d]), end="")
    a:
    - why: y
      # kept
      z: 1
    """
    root = yaml.compose(text, Loader=yaml.CSafeLoader)
    changes: Dict[Tuple[int, int], _Change] = {}
    removed: Dict[int, set] = {}
    lists: Dict[int, yaml.SequenceNode] = {}

    def change(start: int, end: int, new: str) -> None:
        changes[start, end] = _Change(start, end, new)

    def rewrite(mapping: yaml.MappingNode, name: str, value: str) -> None:
        key, node = next((k, v) for k, v in mapping.value if k.value == name)
        done = _scalar_change(text, node, key.start_mark.column, value, name)
        if name != "supporting_text":
            done = _Change(done.start, done.end, _scalar_text(value))
        changes[done.start, done.end] = done

    original = _original_references(yaml.load(text, Loader=yaml.CSafeLoader))
    for d in decisions:
        trail = [root]
        steps = _PATH_STEP.findall(d.path)[:-1]
        for step in steps:
            trail.append(_yaml_child(trail[-1], step))
        item = trail[-1]
        names = [k.value for k, _ in item.value]
        if d.repair in REMOVALS:
            if _drops_item(d.path, names):
                removed.setdefault(id(trail[-2]), set()).add(int(steps[-1][1]))
                lists[id(trail[-2])] = trail[-2]
            else:
                change(*_entry_span(text, item, "supporting_text"), "")
            continue
        if _squash(d.new_text) != _squash(d.text):
            rewrite(item, "supporting_text", d.new_text)
        if d.new_reference_id:
            name = next((k for k in ("reference_id", "source_id", "reference") if k in names), None)
            enclosing = next(i for i, s in enumerate(steps) if s[0] == "references") + 2 if name is None else -1
            entry = trail[enclosing]
            if name is None:
                old = yaml.load(yaml.serialize(entry), Loader=yaml.CSafeLoader)
                if old["id"] in original:
                    line = text.rindex("\n", 0, entry.start_mark.index) + 1
                    pad = text[line:entry.start_mark.index]
                    lines = yaml.safe_dump(_entry_without_findings(old), sort_keys=False, allow_unicode=True, width=100)
                    body = lines.replace("\n", "\n" + " " * len(pad)).rstrip(" ")
                    change(line, line, pad + body)
                    for key in set(old) - _MOVED_KEYS:
                        change(*_entry_span(text, entry, key), "")
            rewrite(entry, name or "id", d.new_reference_id)

    emptied = {key for key, gone in removed.items() if len(gone) == len(lists[key].value)}
    for key, gone in removed.items():
        for position in gone if key not in emptied else ():
            change(*_item_span(text, lists[key], position), "")
    stack, seen = [root], set()
    while stack:
        node = stack.pop()
        if id(node) in seen or isinstance(node, yaml.ScalarNode):
            continue
        seen.add(id(node))
        if isinstance(node, yaml.SequenceNode):
            stack += node.value
            continue
        for key_node, value in node.value:
            stack.append(value)
            if id(value) in emptied:
                change(*_entry_span(text, node, key_node.value), "")
    result = _apply(text, list(changes.values()))
    if yaml.load(result, Loader=yaml.CSafeLoader) != apply_to_data(yaml.load(text, Loader=yaml.CSafeLoader), decisions):
        raise RowEditError("the edited text does not load as the intended data")
    return result


def _claims(data: Any) -> Iterator[Tuple[str, Dict[str, Any], Dict[str, Any], List[Dict[str, Any]]]]:
    """``(path, claim, review, supported_by)`` for each annotation row and core function."""
    for i, row in enumerate(data.get("existing_annotations") or []):
        review = row.get("review") or {}
        yield f"existing_annotations[{i}]", row, review, review.get("supported_by") or []
    for i, function in enumerate(data.get("core_functions") or []):
        yield f"core_functions[{i}]", function, {}, function.get("supported_by") or []


def unsupported_claims(before: Any, after: Any, root: Path = PROJECT_ROOT, file: str = "") -> List[Claim]:
    """Claims that had a quote in *before* and have no evidence in *after*.

    ``no_quote_left``: every quote was removed. ``label_only``: quotes remain, but now that
    they can be read they are all UniProt labels or unvetted predictions, which validation
    already rejects as support (``uniprot_quote_label_only_support``).
    """
    label_only = {
        p.split(".review")[0].split(".supported_by")[0]
        for p in label_only_support_findings(after, quote_source_findings(after, root))
    }
    result = []
    for (path, claim, review, old), (_, _, _, new) in zip(_claims(before), _claims(after)):
        if not any(item.get("supporting_text") for item in old):
            continue
        cause = (
            "no_quote_left" if not any(item.get("supporting_text") for item in new)
            else "label_only" if path in label_only else None
        )
        if cause:
            term = claim.get("term") or claim.get("molecular_function") or {}
            result.append(Claim(
                file, path, str(term.get("id", "")),
                str(term.get("label") or claim.get("description") or "")[:120],
                str(claim.get("evidence_type", "")), str(review.get("action", "")), cause,
            ))
    return result


# --- Reporting ---


def source_type(reference_id: str) -> str:
    """The kind of source a reference id names.

    >>> [source_type(r) for r in ("file:a/B/B-deep-research-falcon.md", "file:a/B/B-uniprot.txt",
    ...     "UniProtKB:P1", "PMID:1", "file:a/B/B-bioinformatics/RESULTS.md")]
    ['deep-research file', 'UniProt record file', 'UniProtKB', 'PMID', 'bioinformatics file']
    """
    if local_prefix(reference_id) != "file":
        return reference_id.split(":", 1)[0]
    for marker, name in (("bioinformatics", "bioinformatics file"), ("deep-research", "deep-research file"),
                         ("-uniprot", "UniProt record file"), ("-notes.md", "notes file")):
        if marker in reference_id:
            return name
    return "other local file"


def species(file: str) -> str:
    """The species directory of a gene file, or the top-level directory of another file.

    >>> species("genes/human/TP53/TP53-ai-review.yaml"), species("modules/x.yaml")
    ('human', 'modules')
    """
    parts = file.split("/")
    return parts[1] if parts[0] == "genes" else parts[0]


def _scan(
    path: Path, root: Path, records: Dict[str, str], listed: Listed, requotes: Requotes
) -> Tuple[List[Decision], List[Claim], int]:
    """Decisions for one file, the claims they leave bare, and local quotes still failing after."""
    decisions = scan_file(path, root, records, listed, requotes)
    if not decisions:
        return [], [], 0
    before = _load(path)
    after = apply_to_data(before, decisions)
    file = path.relative_to(root).as_posix()
    checked = iter_quotes(after) if file in listed.local else ()
    left = sum(check_quote(q, root).outcome in FAILURES for q in checked if local_prefix(q.reference_id or ""))
    is_review = path.name.endswith("-ai-review.yaml")
    return decisions, unsupported_claims(before, after, root, file) if is_review else [], left


def candidate_files(root: Path) -> Tuple[List[Path], Listed]:
    """Files that may hold an offending quote, and the files the baselines name."""
    local, literature = root / "conf/local_quote_baseline.yaml", root / "conf/lrv_upgrade_baseline.yaml"
    listed = Listed(
        frozenset(_load(local)["entries"]) if local.exists() else frozenset(),
        frozenset(e["file"] for e in _load(literature)["entries"]) if literature.exists() else frozenset(),
    )
    files = [*root.glob("genes/*/*/*-ai-review.yaml"), *default_files(root)]
    cites = re.compile(
        r"\b(?:id|reference_id|source_id|reference): *['\"]?(?:GO_REF|uniprot(?:kb)?):|\bprovenance:", re.I
    )
    chosen = []
    for file in files:
        if file.relative_to(root).as_posix() in listed.local | listed.literature:
            chosen.append(file)
            continue
        text = file.read_text(encoding="utf-8")
        if "supporting_text" in text and cites.search(text):
            chosen.append(file)
    return sorted(set(chosen)), listed


def _record(item: Any) -> Dict[str, Any]:
    """A dataclass as a plain mapping without empty fields."""
    values = {k: v.value if isinstance(v, Enum) else v for k, v in vars(item).items()}
    return {k: round(v, 3) if isinstance(v, float) else v for k, v in values.items() if v not in ("", 0.0)}


def _table(decisions: Sequence[Decision], key: Any) -> Dict[str, Dict[str, int]]:
    table: Dict[str, Counter] = {}
    for d in decisions:
        table.setdefault(key(d), Counter())[d.repair.value] += 1
    return {k: dict(v) for k, v in sorted(table.items(), key=lambda kv: -sum(kv[1].values()))}


def _dump(value: Any, path: Path) -> None:
    path.write_text(yaml.dump(value, Dumper=yaml.CSafeDumper, sort_keys=False, allow_unicode=True, width=100))


def load_requotes(path: Optional[Path], files: Optional[Sequence[str]] = None, root: Path = PROJECT_ROOT) -> Requotes:
    """Read the passages a curator chose, keyed by file, reference and squashed quote.

    A passage for a file that does not exist, or is not among *files* when given, is an error:
    it would never be used, and the quote it was chosen for would be removed instead.
    """
    if path is None:
        return {}
    requotes = {(e["file"], e["reference_id"], _squash(e["text"])): e["passage"] for e in _load(path) or []}
    known = None if files is None else set(files)
    unknown = sorted({f for f, _, _ in requotes if (f not in known if known is not None else not (root / f).is_file())})
    if unknown:
        raise ValueError(f"passages chosen for files with nothing to repair: {unknown}")
    return requotes


app = typer.Typer(pretty_exceptions_show_locals=False, help=__doc__.splitlines()[0])


@app.command()
def dry_run(
    root: Path = typer.Option(PROJECT_ROOT, help="Repository root"),
    output_dir: Path = typer.Option(PROJECT_ROOT / "reports/quote-repair", help="Where to write the report"),
    jobs: int = typer.Option(4, help="Worker processes"),
    requotes: Optional[Path] = typer.Option(None, help="Passages chosen from the cited sources"),
    examples: int = typer.Option(20, help="Best-match examples to sample, and how many of the least similar to list"),
    seed: int = typer.Option(10425, help="Sampling seed"),
) -> None:
    """Classify every offending quote and write the report. No review is changed."""
    files, listed = candidate_files(root)
    chosen = load_requotes(requotes, [f.relative_to(root).as_posix() for f in files], root)
    scan = partial(_scan, root=root, records=index_records(root), listed=listed, requotes=chosen)
    with ProcessPoolExecutor(jobs) as pool:
        results = list(pool.map(scan, files, chunksize=8))
    decisions = [d for r in results for d in r[0]]
    claims = [c for r in results for c in r[1]]
    distinct = {(d.file, d.reference_id, _squash(d.text)): d for d in decisions}
    matched = {d.text: d for d in decisions if d.repair is RepairClass.BEST_MATCH}
    sample = random.Random(seed).sample(sorted(matched.values(), key=lambda d: (d.file, d.path)), min(examples, len(matched)))
    summary = {
        "files_scanned": len(files),
        "files_with_offending_quotes": len({d.file for d in decisions}),
        "places_by_class": dict(Counter(d.repair.value for d in decisions)),
        "distinct_by_class": dict(Counter(d.repair.value for d in distinct.values())),
        "distinct_by_reason": dict(Counter(f"{d.repair.value}: {d.reason}" for d in distinct.values() if d.reason)),
        "distinct_by_source_type": _table(list(distinct.values()), lambda d: source_type(d.reference_id)),
        "distinct_by_species": _table(list(distinct.values()), lambda d: species(d.file)),
        "claims_without_evidence": dict(Counter(f"{c.path.split('[')[0]}: {c.cause}" for c in claims)),
        "local_quotes_still_failing_after": sum(r[2] for r in results),
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    _dump(summary, output_dir / "summary.yaml")
    _dump([_record(d) for d in decisions], output_dir / "decisions.yaml")
    _dump([_record(c) for c in claims], output_dir / "claims-without-evidence.yaml")
    _dump([_record(d) for d in sample], output_dir / "best-match-examples.yaml")
    riskiest = sorted(matched.values(), key=lambda d: (d.similarity, len(d.text.split())))[:examples]
    _dump([_record(d) for d in riskiest], output_dir / "best-match-riskiest.yaml")
    typer.echo(yaml.safe_dump(summary, sort_keys=False, width=120))


def _apply_file(file: Path, root: Path, records: Dict[str, str], listed: Listed, requotes: Requotes) -> List[Decision]:
    """Repair one file on disk and return what was done."""
    decisions = scan_file(file, root, records, listed, requotes)
    if decisions:
        text = file.read_bytes().decode("utf-8")
        file.write_bytes(apply_to_text(text, decisions).encode("utf-8"))
    return decisions


@app.command()
def apply(
    files: List[Path] = typer.Argument(..., help="Files to repair"),
    root: Path = typer.Option(PROJECT_ROOT, help="Repository root"),
    requotes: Optional[Path] = typer.Option(None, help="Passages chosen from the cited sources"),
    jobs: int = typer.Option(4, help="Worker processes"),
) -> None:
    """Repair the given files in place. Prune the baselines and backfill record sections afterwards."""
    _, listed = candidate_files(root)
    repair = partial(
        _apply_file, root=root, records=index_records(root), listed=listed, requotes=load_requotes(requotes, root=root)
    )
    with ProcessPoolExecutor(jobs) as pool:
        done = [d for ds in pool.map(repair, [f.resolve() for f in files]) for d in ds]
    for name, count in sorted(Counter(d.repair.value for d in done).items()):
        typer.echo(f"{name}: {count}")


def _listed_failures(file: str, local: bool, root: Path) -> set:
    """Keys of the quotes in one listed file that still fail: digests, or ``(path, digest)``."""
    path = root / file
    if not path.exists():
        return set()
    if not local:
        return {(q.path, quote_digest(q.reference_id or "", q.text)) for q in _literature_failures(path)}
    data = _load(path)
    failing = [(ref, text) for _, ref, text, _ in find_local_quote_failures(data, root)]
    failing += [(f.reference_id, f.quote) for f in quote_source_findings(data, root) if f.check_type == DR_GO_CHECK]
    return {quote_digest(ref, text) for ref, text in failing}


@app.command()
def prune(
    root: Path = typer.Option(PROJECT_ROOT, help="Repository root"),
    jobs: int = typer.Option(4, help="Worker processes"),
) -> None:
    """Drop entries that no longer fail from the two baselines, reading only the files they name.

    Same result as ``local-quote-baseline --prune`` and ``lrv-upgrade-baseline prune``, which
    scan the whole corpus. Never adds an entry.
    """
    local_file = root / LOCAL_BASELINE.relative_to(PROJECT_ROOT)
    literature_file = root / LITERATURE_BASELINE.relative_to(PROJECT_ROOT)
    entries = _load(local_file)["entries"]
    stored = read_baseline_file(literature_file)
    files = sorted({e["file"] for e in stored["entries"]})
    with ProcessPoolExecutor(jobs) as pool:
        failures = partial(_listed_failures, local=True, root=root)
        local = dict(zip(entries, pool.map(failures, entries, chunksize=8)))
        literature = set().union(*pool.map(partial(_listed_failures, local=False, root=root), files))
    kept = {file: sorted(set(digests) & local[file]) for file, digests in entries.items()}
    header = "".join(line for line in local_file.read_text().splitlines(True) if line.startswith("#"))
    body = {"entries": {file: digests for file, digests in sorted(kept.items()) if digests}}
    local_file.write_text(header + yaml.safe_dump(body, sort_keys=False, width=100))
    remaining = [e for e in stored["entries"] if (e["path"], e["digest"]) in literature]
    write_baseline(remaining, literature_file, stored["added"], stored["empty_by"], stored["initial_count"])
    typer.echo(f"local: {sum(map(len, entries.values()))} -> {sum(map(len, kept.values()))}")
    typer.echo(f"literature: {len(stored['entries'])} -> {len(remaining)}")


if __name__ == "__main__":
    app()
