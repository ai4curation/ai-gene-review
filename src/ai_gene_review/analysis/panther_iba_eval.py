"""Score reviewed IBA rows against what PAINT later did to them.

Between two PAINT snapshots (for example ``19.0/2025-10-01`` and ``19.0/2026-08-28``,
or the last 19.0 snapshot and the first 20.0 one with an ``IBD.gaf``), PAINT curators
remove, move and negate annotations. When a gene review had already judged an IBA row,
the later PAINT outcome is a weak, partly independent check on that judgement: rows we
said to REMOVE should lose their IBA more often than rows we ACCEPTed.

The unit is one positive IBA row in a gene review (``existing_annotations`` with
``evidence_type: IBA``), keyed ``(accession, GO term)``. Its outcome is read from PAINT's
leaf GAF (``gene_association.paint_uniprot.gaf.gz``) of each snapshot, so it does not
depend on when GOA ingests a PAINT release:

- ``NOT_IN_OLD``: the old snapshot does not give the gene this IBA (our ``GENE-goa.tsv``
  is older or newer than the snapshot); not scored.
- ``KEPT``: the new snapshot still gives the gene the term, from at least one of the
  same PTN nodes.
- ``KEPT_MOVED``: still given, but only from other PTN nodes.
- ``NEGATED``: the new snapshot has a ``NOT`` IBA for the term (a PAINT loss).
- ``REMOVED``: the term no longer reaches the gene, and the term is live in GO.
- ``TERM_OBSOLETE``: the term is absent from the whole new leaf GAF and GO marks it
  obsolete (GO sqlite snapshot or corpus GOA labels); not scored.
- ``TERM_GONE_UNRESOLVED``: absent from the whole new leaf GAF, and no offline source
  could say whether it is obsolete; not scored, and counted per action so the size of
  the exclusion is visible.

``NEGATED`` and ``REMOVED`` count as "PAINT dropped the row". Two filters separate
evidence from echo:

- **dependence**: a row is *dependent* if our own feedback could have reached PAINT:
  its PTN or accession is named in a mirrored go-annotation PAINT issue that cites this
  project (``issues/go-annotation``), its PTN is the node or target of a family-review
  ``paint_action``, or its review row records a PANTHER ``source_defects`` entry;
- **timing**: a row is a *prediction* only if its gene review was first committed
  before the new snapshot date (needs full git history; a shallow clone is refused).

"Independent" means *not detectably* dependent: feedback can reach PAINT by other
routes (meetings, PAINT curators reading our pages, issues not mirrored here).

Rows are not independent trials. One PAINT node change drops the same term from every
gene below the node, so the report gives, beside each drop count, the number of
distinct ``(term, PTN nodes)`` drop events behind it, and the Katz intervals on the
relative risks overstate precision. Read the ordering of the actions, not the
intervals.

Run with ``ai-gene-review panther-iba-eval OLD NEW`` (``just panther-iba-eval``).
"""

from __future__ import annotations

import gzip
import math
import re
import subprocess
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import (
    Any,
    Callable,
    Dict,
    FrozenSet,
    Iterable,
    List,
    Mapping,
    Optional,
    Set,
    Tuple,
)

import yaml

from ai_gene_review.etl.panther_families import PAINT_ROOT

LEAF_GAF = "gene_association.paint_uniprot.gaf.gz"

try:
    _Loader: type = yaml.CSafeLoader
except AttributeError:  # pragma: no cover - libyaml missing
    _Loader = yaml.SafeLoader

ACTION_GROUPS: Dict[str, str] = {
    "ACCEPT": "ACCEPT",
    "KEEP_AS_NON_CORE": "KEEP_AS_NON_CORE",
    "MODIFY": "MODIFY",
    "TOO_GENERAL": "TOO_GENERAL",
    "MARK_AS_OVER_ANNOTATED": "MARK_AS_OVER_ANNOTATED",
    "REMOVE": "REMOVE",
}
DROPPED = ("REMOVED", "NEGATED")
SCORED = ("KEPT", "KEPT_MOVED", "REMOVED", "NEGATED")
EXCLUDED = ("TERM_OBSOLETE", "TERM_GONE_UNRESOLVED")
# term -> True (obsolete), False (live), None (no source could tell)
ObsoleteCheck = Callable[[str], Optional[bool]]
NOTES = [
    "Rows cluster by PANTHER node: one node change drops a term from every gene below "
    "it. drop_events counts distinct (term, PTN nodes) drops; the relative-risk "
    "intervals treat rows as independent and overstate precision.",
    "independent means not detectably dependent: only mirrored go-annotation PAINT "
    "issues citing this project, family-review paint_action nodes and PANTHER "
    "source_defects are checked.",
    "reviewed_on is the date a review file was first committed; its actions may have "
    "changed later.",
    "A row PAINT kept after we flagged it is no evidence either way.",
    "REMOVED includes terms absent from the whole new GAF that GO reports live; a merged "
    "GO id that resolves to its successor's live label lands there too.",
    "drop_events keys on the full set of old PTN nodes, so it is an upper bound on the "
    "number of PAINT changes.",
]
BASELINE_GROUP = "ACCEPT"
FLAG_GROUPS = ("REMOVE", "MARK_AS_OVER_ANNOTATED")
KEEP_GROUPS = ("ACCEPT", "KEEP_AS_NON_CORE")
# Mirrored go-annotation issues that cite this project or were filed for it.
AIGR_PATTERN = re.compile(r"ai-gene-review|ai4curation|\baigr\b", re.IGNORECASE)
AIGR_AUTHORS = frozenset({"cmungall"})
PTN_RE = re.compile(r"PTN\d{9}")
ACC_RE = re.compile(
    r"\b(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})\b"
)


@dataclass(frozen=True)
class Snapshot:
    """One dated PAINT snapshot folder, ``<release>/<date>``."""

    release: str
    date: str

    @classmethod
    def parse(cls, spec: str) -> "Snapshot":
        """Parse ``RELEASE/DATE``.

        >>> Snapshot.parse("19.0/2026-08-28")
        Snapshot(release='19.0', date='2026-08-28')
        >>> Snapshot.parse("2026-08-28")
        Traceback (most recent call last):
        ...
        ValueError: snapshot must be RELEASE/YYYY-MM-DD, e.g. 19.0/2026-08-28: '2026-08-28'
        """
        match = re.fullmatch(r"(\d+\.\d+)/(\d{4}-\d{2}-\d{2})", spec.strip())
        if not match:
            raise ValueError(
                f"snapshot must be RELEASE/YYYY-MM-DD, e.g. 19.0/2026-08-28: {spec!r}"
            )
        return cls(match.group(1), match.group(2))

    @property
    def label(self) -> str:
        """File-name-safe label.

        >>> Snapshot("19.0", "2026-08-28").label
        '19.0-2026-08-28'
        """
        return f"{self.release}-{self.date}"

    def url(self, filename: str = LEAF_GAF) -> str:
        """URL of a file in this snapshot folder.

        >>> Snapshot("19.0", "2026-08-28").url().endswith("paint/19.0/2026-08-28/gene_association.paint_uniprot.gaf.gz")
        True
        """
        return f"{PAINT_ROOT}/{self.release}/{self.date}/{filename}"

    def cache_dir(self, cache_root: Path) -> Path:
        """Cache folder, named like ``panther_families.paint_cache_dir``.

        >>> Snapshot("19.0", "2025-10-01").cache_dir(Path("c")).as_posix()
        'c/paint-19.0-2025-10-01'
        """
        return Path(cache_root) / f"paint-{self.label}"


@dataclass
class ReviewedRow:
    """One positive IBA row of a gene review."""

    review_path: str
    accession: str
    term: str
    action: str
    has_panther_defect: bool = False
    outcome: str = ""
    old_nodes: FrozenSet[str] = frozenset()
    new_nodes: FrozenSet[str] = frozenset()
    dependent_reasons: List[str] = field(default_factory=list)
    reviewed_on: Optional[str] = None

    @property
    def group(self) -> str:
        return ACTION_GROUPS.get(self.action, "OTHER")


@dataclass
class LeafState:
    """The IBA rows of one leaf GAF, restricted to the accessions of interest."""

    positive: Dict[Tuple[str, str], FrozenSet[str]]
    negated: Set[Tuple[str, str]]
    terms: Set[str]


def load_reviewed_rows(repo_root: Path) -> List[ReviewedRow]:
    """Positive IBA rows of every gene review under ``genes/``."""
    rows: List[ReviewedRow] = []
    for path in sorted(Path(repo_root).glob("genes/*/*/*-ai-review.yaml")):
        rows.extend(
            reviewed_rows_from_doc(
                yaml.load(path.read_text(), Loader=_Loader) or {},
                path.relative_to(repo_root).as_posix(),
            )
        )
    return rows


def reviewed_rows_from_doc(doc: Mapping, review_path: str) -> List[ReviewedRow]:
    """Positive IBA rows of one parsed gene review, one per GO term.

    A review can carry the same IBA term on several rows (different qualifier or
    reference); the leaf GAF key ignores both, so only the first row is kept.

    >>> doc = {"id": "Q1", "existing_annotations": [
    ...   {"term": {"id": "GO:1"}, "evidence_type": "IBA", "review": {"action": "REMOVE",
    ...    "source_defects": [{"resource": "PANTHER"}]}},
    ...   {"term": {"id": "GO:1"}, "evidence_type": "IBA", "review": {"action": "ACCEPT"}},
    ...   {"term": {"id": "GO:2"}, "evidence_type": "IBA", "negated": True, "review": {"action": "ACCEPT"}},
    ...   {"term": {"id": "GO:3"}, "evidence_type": "IDA", "review": {"action": "ACCEPT"}}]}
    >>> [(r.accession, r.term, r.action, r.has_panther_defect) for r in reviewed_rows_from_doc(doc, "x")]
    [('Q1', 'GO:1', 'REMOVE', True)]
    """
    accession = str(doc.get("id") or "").split(":")[-1]
    rows = []
    seen: Set[str] = set()
    for ann in doc.get("existing_annotations") or []:
        if ann.get("evidence_type") != "IBA" or ann.get("negated"):
            continue
        term = (ann.get("term") or {}).get("id")
        review = ann.get("review") or {}
        if not term or term in seen:
            continue
        seen.add(term)
        defects = review.get("source_defects") or []
        rows.append(
            ReviewedRow(
                review_path=review_path,
                accession=accession,
                term=term,
                action=str(review.get("action") or ""),
                has_panther_defect=any(
                    str(d.get("resource", "")).upper() in {"PANTHER", "PAINT"}
                    for d in defects
                ),
            )
        )
    return rows


def parse_leaf_gaf(lines: Iterable[str], accessions: Set[str]) -> LeafState:
    """Read IBA rows of a PAINT leaf GAF for ``accessions``; ``terms`` covers all rows.

    >>> gaf = [
    ...   "!gaf-version: 2.2",
    ...   "UniProtKB\\tQ1\\tA\\tenables\\tGO:1\\tGO_REF:0000033\\tIBA\\tPANTHER:PTN000000001|UniProtKB:P1\\tF",
    ...   "UniProtKB\\tQ1\\tA\\tNOT|enables\\tGO:2\\tGO_REF:0000033\\tIBA\\tPANTHER:PTN000000002\\tF",
    ...   "UniProtKB\\tQ9\\tB\\tenables\\tGO:3\\tGO_REF:0000033\\tIBA\\tPANTHER:PTN000000003\\tF",
    ... ]
    >>> state = parse_leaf_gaf(gaf, {"Q1"})
    >>> state.positive, sorted(state.negated), sorted(state.terms)
    ({('Q1', 'GO:1'): frozenset({'PTN000000001'})}, [('Q1', 'GO:2')], ['GO:1', 'GO:2', 'GO:3'])
    """
    positive: Dict[Tuple[str, str], Set[str]] = {}
    negated: Set[Tuple[str, str]] = set()
    terms: Set[str] = set()
    for line in lines:
        if line.startswith("!"):
            continue
        cols = line.rstrip("\n").split("\t")
        if len(cols) < 8 or cols[6] != "IBA":
            continue
        terms.add(cols[4])
        if cols[1] not in accessions:
            continue
        key = (cols[1], cols[4])
        if "NOT" in cols[3].split("|"):
            negated.add(key)
        else:
            positive.setdefault(key, set()).update(PTN_RE.findall(cols[7]))
    return LeafState({k: frozenset(v) for k, v in positive.items()}, negated, terms)


def load_leaf_state(path: Path, accessions: Set[str]) -> LeafState:
    """Stream a (gzipped) leaf GAF from disk."""
    with gzip.open(path, "rt") as handle:
        return parse_leaf_gaf(handle, accessions)


def classify(
    row: ReviewedRow, old: LeafState, new: LeafState, is_obsolete: ObsoleteCheck
) -> str:
    """The PAINT outcome of one reviewed row between two snapshots.

    A term absent from the whole new GAF is either obsolete or dropped by PAINT
    everywhere; ``is_obsolete`` tells them apart.

    >>> old = LeafState({("Q1", "GO:1"): frozenset({"PTN1"}), ("Q1", "GO:2"): frozenset({"PTN1"}),
    ...                  ("Q1", "GO:3"): frozenset({"PTN1"}), ("Q1", "GO:4"): frozenset({"PTN1"}),
    ...                  ("Q1", "GO:5"): frozenset({"PTN1"}), ("Q1", "GO:7"): frozenset({"PTN1"}),
    ...                  ("Q1", "GO:8"): frozenset({"PTN1"}), ("Q1", "GO:9"): frozenset({"PTN1", "PTN3"})},
    ...                 set(), set())
    >>> new = LeafState({("Q1", "GO:1"): frozenset({"PTN1"}), ("Q1", "GO:2"): frozenset({"PTN2"}),
    ...                  ("Q1", "GO:9"): frozenset({"PTN1", "PTN4"})},
    ...                 {("Q1", "GO:3")}, {"GO:1", "GO:2", "GO:3", "GO:4", "GO:9"})
    >>> obsolete = {"GO:5": True, "GO:7": False}.get
    >>> [classify(ReviewedRow("x", "Q1", t, "ACCEPT"), old, new, obsolete) for t in
    ...  ("GO:1", "GO:2", "GO:3", "GO:4", "GO:5", "GO:6", "GO:7", "GO:8", "GO:9")]
    ['KEPT', 'KEPT_MOVED', 'NEGATED', 'REMOVED', 'TERM_OBSOLETE', 'NOT_IN_OLD', 'REMOVED', 'TERM_GONE_UNRESOLVED', 'KEPT']
    """
    key = (row.accession, row.term)
    if key not in old.positive:
        return "NOT_IN_OLD"
    if key in new.positive:
        return "KEPT" if new.positive[key] & old.positive[key] else "KEPT_MOVED"
    if key in new.negated:
        return "NEGATED"
    if row.term not in new.terms:
        obsolete = is_obsolete(row.term)
        if obsolete is None:
            return "TERM_GONE_UNRESOLVED"
        if obsolete:
            return "TERM_OBSOLETE"
    return "REMOVED"


def go_obsolete_check(repo_root: Path, use_ontology: bool = True) -> ObsoleteCheck:
    """Obsoletion from the offline signals ``obsolete_authored_terms`` uses.

    True when the GO sqlite snapshot or any corpus ``GENE-goa.tsv`` labels the term
    obsolete; False when the snapshot answers with a live label; None otherwise (the
    snapshot cannot answer or is not consulted, and no GOA file marks it).
    """
    from ai_gene_review.validation.obsolete_authored_terms import (
        build_label_lookup,
        is_obsolete_label,
    )

    lookup = build_label_lookup(Path(repo_root), use_ontology=use_ontology)

    def check(curie: str) -> Optional[bool]:
        pairs = lookup(curie)
        if any(is_obsolete_label(label) for _, label in pairs):
            return True
        if any(source == "the GO snapshot" for source, _ in pairs):
            return False
        return None

    return check


@dataclass
class Feedback:
    """Where our own feedback could have reached PAINT."""

    issue_ptns: Dict[str, Set[str]] = field(
        default_factory=dict
    )  # PTN -> issue numbers
    issue_accessions: Dict[str, Set[str]] = field(default_factory=dict)
    paint_action_ptns: Set[str] = field(default_factory=set)
    issues: List[str] = field(default_factory=list)


def aigr_issue(source: Mapping, text: str) -> bool:
    """Whether a mirrored PAINT issue was filed for, or cites, this project.

    >>> aigr_issue({"title": "PAINT issue: x", "author": "cmungall"}, "")
    True
    >>> aigr_issue({"title": "PAINT issue: x", "author": "someone"}, "see ai-gene-review genes/human/X")
    True
    >>> aigr_issue({"title": "Other", "author": "cmungall"}, "")
    False
    """
    if "PAINT" not in str(source.get("title") or "").upper():
        return False
    return source.get("author") in AIGR_AUTHORS or bool(AIGR_PATTERN.search(text))


def load_feedback(repo_root: Path) -> Feedback:
    """Collect PTNs and accessions our feedback named, from issues and family reviews."""
    fb = Feedback()
    for source_path in sorted(
        Path(repo_root).glob("issues/go-annotation/*/source.yaml")
    ):
        source = yaml.load(source_path.read_text(), Loader=_Loader) or {}
        text = " ".join(str(source.get(k) or "") for k in ("title", "body"))
        thread = source_path.with_name("thread.jsonl")
        if thread.exists():
            text += " " + thread.read_text()
        if not aigr_issue(source, text):
            continue
        number = source_path.parent.name
        fb.issues.append(number)
        for ptn in PTN_RE.findall(text):
            fb.issue_ptns.setdefault(ptn, set()).add(number)
        for acc in ACC_RE.findall(text):
            fb.issue_accessions.setdefault(acc, set()).add(number)
    for review in sorted(Path(repo_root).glob("interpro/panther/*/*-review.yaml")):
        text = review.read_text()
        if "paint_action:" not in text:
            continue
        doc = yaml.load(text, Loader=_Loader) or {}
        fb.paint_action_ptns |= paint_action_nodes(doc)
    return fb


def paint_action_nodes(doc: Mapping) -> Set[str]:
    """PTNs named by the ``paint_action`` requests of one family review.

    >>> doc = {"node_assessments": [
    ...   {"node_id": "PANTHER:PTN000000001", "proposed_action": {"paint_action": "ADD_IRD",
    ...    "target_node_id": "PANTHER:PTN000000002"}},
    ...   {"node_id": "PANTHER:PTN000000003"}]}
    >>> sorted(paint_action_nodes(doc))
    ['PTN000000001', 'PTN000000002']
    """
    nodes: Set[str] = set()
    for assessment in doc.get("node_assessments") or []:
        action = assessment.get("proposed_action") or {}
        if not action.get("paint_action"):
            continue
        nodes.update(PTN_RE.findall(str(assessment.get("node_id") or "")))
        nodes.update(PTN_RE.findall(str(action.get("target_node_id") or "")))
    return nodes


def dependence(row: ReviewedRow, fb: Feedback) -> List[str]:
    """Reasons our feedback could have reached PAINT for this row (empty: independent).

    >>> fb = Feedback({"PTN1": {"6642"}}, {"Q2": {"6450"}}, {"PTN3"})
    >>> dependence(ReviewedRow("x", "Q1", "GO:1", "REMOVE", old_nodes=frozenset({"PTN1"})), fb)
    ['issue:6642']
    >>> dependence(ReviewedRow("x", "Q2", "GO:1", "REMOVE", has_panther_defect=True,
    ...            old_nodes=frozenset({"PTN3"})), fb)
    ['issue:6450', 'paint_action', 'source_defect']
    >>> dependence(ReviewedRow("x", "Q9", "GO:1", "ACCEPT"), fb)
    []
    """
    reasons: Set[str] = set()
    for ptn in row.old_nodes:
        reasons.update(f"issue:{n}" for n in fb.issue_ptns.get(ptn, ()))
        if ptn in fb.paint_action_ptns:
            reasons.add("paint_action")
    reasons.update(f"issue:{n}" for n in fb.issue_accessions.get(row.accession, ()))
    if row.has_panther_defect:
        reasons.add("source_defect")
    return sorted(reasons)


def review_first_dates(repo_root: Path) -> Dict[str, str]:
    """First-commit date (YYYY-MM-DD) of every gene review file, from one ``git log``.

    Raises on a shallow clone, where every file would look added at the graft
    boundary and the timing strata would silently share one date.
    """
    shallow = subprocess.run(
        ["git", "rev-parse", "--is-shallow-repository"],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if shallow == "true":
        raise RuntimeError(
            f"{repo_root} is a shallow clone, so review first-commit dates are wrong; "
            "run `git fetch --unshallow` first"
        )
    out = subprocess.run(
        [
            "git",
            "log",
            "--diff-filter=A",
            "--format=%cs",
            "--name-only",
            "--",
            "genes/*/*/*-ai-review.yaml",
        ],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return parse_first_dates(out.splitlines())


def parse_first_dates(lines: Iterable[str]) -> Dict[str, str]:
    """Earliest date per path in ``git log --format=%cs --name-only`` output (newest first).

    >>> parse_first_dates(["2026-09-02", "", "a.yaml", "2026-01-05", "", "a.yaml", "b.yaml"])
    {'a.yaml': '2026-01-05', 'b.yaml': '2026-01-05'}
    """
    dates: Dict[str, str] = {}
    current = ""
    for line in lines:
        line = line.strip()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", line):
            current = line
        elif line and current:
            if line not in dates or current < dates[line]:
                dates[line] = current
    return dates


def relative_risk(a: int, n1: int, b: int, n0: int) -> Optional[Dict[str, float]]:
    """Relative risk ``(a/n1) / (b/n0)`` with a 95% log (Katz) interval.

    >>> relative_risk(39, 871, 463, 25773)
    {'rr': 2.49, 'ci_low': 1.81, 'ci_high': 3.43}
    >>> relative_risk(0, 10, 5, 100) is None
    True
    """
    if not (a and b and n1 and n0):
        return None
    rr = (a / n1) / (b / n0)
    se = math.sqrt(1 / a - 1 / n1 + 1 / b - 1 / n0)
    return {
        "rr": round(rr, 2),
        "ci_low": round(math.exp(math.log(rr) - 1.96 * se), 2),
        "ci_high": round(math.exp(math.log(rr) + 1.96 * se), 2),
    }


def score(rows: List[ReviewedRow]) -> Dict[str, Any]:
    """Per-action drop rates, relative risk against ACCEPT, and recall of PAINT drops.

    ``drop_events`` counts distinct ``(term, PTN nodes)`` behind the drops (rows under
    one node change share one event); ``excluded`` counts unscored term outcomes.

    >>> rows = ([ReviewedRow("x", "Q", "GO:1", "ACCEPT", outcome="KEPT")] * 98
    ...         + [ReviewedRow("x", "Q", "GO:1", "ACCEPT", outcome="REMOVED")] * 2
    ...         + [ReviewedRow("x", "Q", "GO:1", "REMOVE", outcome="REMOVED")] * 2
    ...         + [ReviewedRow("x", "Q", "GO:1", "REMOVE", outcome="KEPT_MOVED")] * 8)
    >>> s = score(rows)
    >>> s["by_action"]["REMOVE"]  # doctest: +NORMALIZE_WHITESPACE
    {'scored': 10, 'dropped': 2, 'drop_events': 1, 'drop_rate': 0.2, 'excluded': {},
     'rate_difference_vs_accept': 0.18,
     'relative_risk_vs_accept': {'rr': 10.0, 'ci_low': 1.57, 'ci_high': 63.54}}
    >>> s["recall"]
    {'dropped_in_flag_or_keep_groups': 4, 'flagged': 2, 'recall': 0.5}
    """
    scored = [r for r in rows if r.outcome in SCORED]
    counts: Dict[str, Counter] = {}
    for r in scored:
        counts.setdefault(r.group, Counter())[r.outcome] += 1
    events: Dict[str, Set[Tuple[str, FrozenSet[str]]]] = {}
    excluded: Dict[str, Counter] = {}
    for r in rows:
        if r.outcome in DROPPED:
            events.setdefault(r.group, set()).add((r.term, r.old_nodes))
        elif r.outcome in EXCLUDED:
            excluded.setdefault(r.group, Counter())[r.outcome] += 1

    def dropped(c: Counter) -> int:
        return sum(c[o] for o in DROPPED)

    base = counts.get(BASELINE_GROUP, Counter())
    base_n = sum(base.values())
    by_action: Dict[str, Dict[str, object]] = {}
    for group in sorted(set(counts) | set(excluded)):
        c = counts.get(group, Counter())
        n = sum(c.values())
        rate = dropped(c) / n if n else 0.0
        entry: Dict[str, object] = {
            "scored": n,
            "dropped": dropped(c),
            "drop_events": len(events.get(group, ())),
            "drop_rate": round(rate, 4),
            "excluded": dict(excluded.get(group, {})),
        }
        if group != BASELINE_GROUP and base_n and n:
            entry["rate_difference_vs_accept"] = round(rate - dropped(base) / base_n, 4)
            entry["relative_risk_vs_accept"] = relative_risk(
                dropped(c), n, dropped(base), base_n
            )
        by_action[group] = entry
    drops = [
        r
        for r in scored
        if r.outcome in DROPPED and r.group in FLAG_GROUPS + KEEP_GROUPS
    ]
    flagged = sum(1 for r in drops if r.group in FLAG_GROUPS)
    return {
        "scored_rows": len(scored),
        "outcomes": dict(Counter(r.outcome for r in rows)),
        "by_action": by_action,
        "recall": {
            "dropped_in_flag_or_keep_groups": len(drops),
            "flagged": flagged,
            "recall": round(flagged / len(drops), 4) if drops else None,
        },
    }


def evaluate(
    rows: List[ReviewedRow],
    old: LeafState,
    new: LeafState,
    feedback: Feedback,
    first_dates: Mapping[str, str],
    new_date: str,
    is_obsolete: ObsoleteCheck,
) -> Dict[str, Any]:
    """Classify every row, apply the dependence and timing filters, and score each stratum."""
    for row in rows:
        row.outcome = classify(row, old, new, is_obsolete)
        row.old_nodes = old.positive.get((row.accession, row.term), frozenset())
        row.new_nodes = new.positive.get((row.accession, row.term), frozenset())
        row.dependent_reasons = dependence(row, feedback)
        row.reviewed_on = first_dates.get(row.review_path)

    def timely(r: ReviewedRow) -> bool:
        return r.reviewed_on is not None and r.reviewed_on < new_date

    strata = {
        "all": rows,
        "independent": [r for r in rows if not r.dependent_reasons],
        "reviewed_before_new": [r for r in rows if timely(r)],
        "independent_and_reviewed_before_new": [
            r for r in rows if timely(r) and not r.dependent_reasons
        ],
    }
    dropped_flagged = [
        {
            "review": r.review_path,
            "accession": r.accession,
            "term": r.term,
            "action": r.action,
            "outcome": r.outcome,
            "old_nodes": sorted(r.old_nodes),
            "dependent": r.dependent_reasons,
            "reviewed_on": r.reviewed_on,
        }
        for r in rows
        if r.outcome in DROPPED and r.group in FLAG_GROUPS
    ]
    return {
        "notes": NOTES,
        "reviewed_iba_rows": len(rows),
        "dependent_rows": sum(1 for r in rows if r.dependent_reasons),
        "feedback": {
            "aigr_paint_issues": sorted(feedback.issues, key=int),
            "issue_ptns": len(feedback.issue_ptns),
            "paint_action_ptns": len(feedback.paint_action_ptns),
        },
        "strata": {name: score(subset) for name, subset in strata.items()},
        "flagged_rows_dropped_by_paint": dropped_flagged,
    }


def summary_table(report: Mapping) -> str:
    """Markdown table of drop rates per action, one column per stratum, then the notes."""
    strata = report["strata"]
    names = list(strata)
    groups = sorted({g for s in strata.values() for g in s["by_action"]})
    head = "| action | " + " | ".join(f"{n} (dropped/scored, RR)" for n in names) + " |"
    lines = [head, "|---" * (len(names) + 1) + "|"]
    for g in groups:
        cells = []
        for n in names:
            e = strata[n]["by_action"].get(g)
            if not e:
                cells.append("—")
                continue
            rr = e.get("relative_risk_vs_accept")
            diff = e.get("rate_difference_vs_accept")
            if rr:
                rr_txt = f", RR {rr['rr']} [{rr['ci_low']}–{rr['ci_high']}]"
            elif diff is not None:
                rr_txt = f", RR n/a, {100 * diff:+.2f} pts vs ACCEPT"
            else:
                rr_txt = ""
            cells.append(
                f"{e['dropped']}/{e['scored']} ({100 * e['drop_rate']:.2f}%{rr_txt};"
                f" {e['drop_events']} events)"
            )
        lines.append(f"| {g} | " + " | ".join(cells) + " |")
    lines += [""] + [f"- {note}" for note in report.get("notes", [])]
    return "\n".join(lines)
