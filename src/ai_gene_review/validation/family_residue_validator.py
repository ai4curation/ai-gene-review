"""Deterministic validation of curated residue sites in family reviews.

A ``ResidueSite`` says "position N of protein P is expected to be residue X". That is a
checkable statement, and this module checks it: it fetches P's sequence and compares.

This is the same discipline the repo already applies elsewhere -- ``supporting_text`` must
be a verbatim substring of a cached publication, GO ids must resolve in the ontology --
extended to residue claims, which until now were only ever prose. The motivating evidence:
of 17 "lacks the catalytic residue" claims surveyed in this repo, 4 were made about
proteins whose catalytic site was fully intact.

Two checks, deliberately separated by cost:

``check_anchor_residues``
    Confirms each curated position really carries one of the expected residues in the
    anchor protein. Needs one sequence per site and no alignment, so it is cheap enough to
    run in CI on every changed file. It catches invented positions, wrong residue
    identities, off-by-one numbering, and anchors pointing at the wrong protein.

``check_controls``
    Confirms the declared positive controls retain the site and the negative controls do
    not. This is what catches a *mislabelled control*, which is the failure that makes
    genuine enzymes look degenerate -- an earlier PGRP analysis in this repo used
    Drosophila PGRP-LE as a "catalytic" control when it is itself non-catalytic, and every
    real amidase then appeared to have lost the site. Each control states the position in
    its own numbering, so no alignment is needed; a control that states none is reported
    UNRESOLVED rather than silently accepted.

The same run checks the family review's structural links to the PANTHER tree:
``check_clade_nodes`` confirms that each subfamily's ``clade_node_id`` is the node at the
root of that subfamily in the PANTHER release tree (``just fetch-panther-release``). A
failure blocks the run unless the entry is listed in the shrink-only baseline
``conf/clade_node_baseline.yaml``, which records the wrong clade nodes already merged when
the check was added; ``--prune-baseline`` drops entries that now pass.

Known limitation
----------------
Residue-identity checking cannot detect an off-by-one *inside a run of the same amino
acid*. PGLYRP2 has a tandem His pair at 410-411, so a claim citing 411 for the zinc ligand
at 410 still finds a histidine and passes. This catches invented positions, wrong residue
identities, and anchors pointing at the wrong protein; distinguishing a shift within a
tandem repeat needs alignment- or structure-level checking. See
``test_tandem_residues_hide_off_by_one_errors``.
"""

from __future__ import annotations

import functools
import http.client
import json
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field, replace
from enum import Enum
from functools import lru_cache
from typing import TYPE_CHECKING, Any, Callable, NamedTuple
from pathlib import Path
from typing import Iterable, Mapping

import yaml

from ai_gene_review import uniprot_http
from ai_gene_review.atomic_write import replace_file
from ai_gene_review.validation.local_source_text import PROJECT_ROOT
from ai_gene_review.etl.panther_families import (
    PreviousRelease,
    panther_artifacts,
    previous_release,
)

if TYPE_CHECKING:
    from ai_gene_review.etl.panther_families import MemberIndexGaps
    from ai_gene_review.etl.panther_release import FamilyTree, PantherRelease
    from ai_gene_review.validation.module_validator import PaintAnnotationRow
    from ai_gene_review.validation.residue_correspondence import PairAlignment

_YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
#: Controls whose declared position the alignment contradicted when
#: ``check_control_correspondence`` was introduced. Listed ones are reported
#: UNRESOLVED instead of FAIL; the file only ever shrinks. See
#: :func:`load_control_baseline`.
CONTROL_BASELINE_PATH = PROJECT_ROOT / "conf" / "residue_control_baseline.yaml"
UNIPROT_JSON = "https://rest.uniprot.org/uniprotkb/{acc}.json"
# Batch endpoint: one request returns many records. UniProt accepts at most 1,000
# accessions per request and silently omits inactive ones; a page of results is
# bounded by ``size`` and continued through the ``Link: rel="next"`` header.
UNIPROT_BATCH = "https://rest.uniprot.org/uniprotkb/accessions"
BATCH_SIZE = 400  # keeps the request URL well under common 8 KB limits
# A rejected chunk is split until it is this small; below that its accessions go
# to single fetches, so a chunk where most ids are bad cannot cost ~2n requests.
MIN_BISECT = 8
RETRY_ATTEMPTS = uniprot_http.ATTEMPTS  # waits 2, 4, 8, 16 s or a longer Retry-After
# UniProtKB accession, optionally with an isoform suffix. Anything else goes
# through the single-record path, because one malformed accession makes the
# batch endpoint reject the whole request with a 400.
UNIPROT_ACCESSION = re.compile(
    r"(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})"
    r"(?:-[0-9]+)?"
)


class UniProtThrottled(RuntimeError):
    """UniProt kept answering 429 (or 503 with Retry-After) after every retry."""


def _next_link(link_header: str | None) -> str | None:
    """Return the ``rel="next"`` URL of a ``Link`` header, if any.

    >>> _next_link('<https://x/y?cursor=a&size=2>; rel="next"')
    'https://x/y?cursor=a&size=2'
    >>> _next_link('<https://x/y?accessions=P1,P2&cursor=a>; rel="next"')
    'https://x/y?accessions=P1,P2&cursor=a'
    >>> _next_link(None) is None
    True
    """
    match = re.search(r'<([^>]+)>\s*;\s*rel="next"', link_header or "")
    return match.group(1) if match else None


# Shared with every other UniProt caller (#9517).
_retryable_uniprot_error = uniprot_http.is_retryable


class Outcome(str, Enum):
    """Result of a single residue check."""

    PASS = "PASS"
    FAIL = "FAIL"
    UNRESOLVED = "UNRESOLVED"


@dataclass
class ResidueCheck:
    """One curated position, checked against the anchor sequence.

    ``kind`` names the check that produced this result, so results can be grouped by
    check rather than by the data they happened to touch. Without it there is no way
    to ask "has this check ever failed?", which is the question that catches an
    assertion that cannot fail.
    """

    family: str
    site_id: str
    accession: str
    position: int
    expected: list[str]
    observed: str | None
    outcome: Outcome
    message: str
    kind: str = "RESIDUE"

    def __str__(self) -> str:
        return (
            f"[{self.outcome.value}] {self.kind} {self.family}#{self.site_id} "
            f"{self.accession}:{self.position} {self.message}"
        )


class InactiveEntryError(LookupError):
    """Raised when UniProtKB returns an inactive (deleted/merged/demerged) entry.

    Such a record carries no sequence. This is a property of the cited accession, not a
    retrieval failure, so callers report it as a FAIL on the claim that cites it rather
    than letting one stale accession stop validation of every other family.
    """

    def __init__(self, accession: str, data: dict) -> None:
        self.accession = accession
        reason = data.get("inactiveReason") or {}
        self.reason_type = reason.get("inactiveReasonType") or data.get("entryType") or "INACTIVE"
        self.detail = reason.get("deletedReason") or ""
        self.merged_into = list(reason.get("mergeDemergeTo") or [])
        super().__init__(self.describe())

    def describe(self) -> str:
        """Human-readable explanation, for use in a check message.

        >>> InactiveEntryError("C0H4F3", {"entryType": "Inactive", "inactiveReason": {
        ...     "inactiveReasonType": "DELETED",
        ...     "deletedReason": "Deleted from sequence source (ENSEMBL)"}}).describe()
        'accession C0H4F3 is inactive in UniProtKB (DELETED: Deleted from sequence source (ENSEMBL))'
        >>> InactiveEntryError("P1", {"entryType": "Inactive", "inactiveReason": {
        ...     "inactiveReasonType": "MERGED", "mergeDemergeTo": ["P2"]}}).describe()
        'accession P1 is inactive in UniProtKB (MERGED; now P2)'
        """
        msg = f"accession {self.accession} is inactive in UniProtKB ({self.reason_type}"
        if self.detail:
            msg += f": {self.detail}"
        if self.merged_into:
            msg += f"; now {', '.join(self.merged_into)}"
        return msg + ")"


def _get_json(url: str, what: str) -> tuple[Any, Any]:
    """GET a UniProt JSON document with retries; return ``(data, headers)``.

    Retry, back-off and pacing come from :mod:`ai_gene_review.uniprot_http`. The
    final failure is raised as a RuntimeError naming ``what`` and the URL, with
    the original exception (including an HTTPError's body) kept as ``__cause__``.
    """
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review"})
    try:
        body, headers = uniprot_http.urlopen_read(req, timeout=60)
        return json.loads(body), headers
    except (OSError, json.JSONDecodeError, http.client.HTTPException) as exc:
        raise RuntimeError(f"Could not retrieve {what} from {req.full_url}") from exc


def residue_site_accessions(review: Mapping) -> set[str]:
    """Accessions whose sequences the residue checks of one family review read.

    Site anchors (or the family ``reference_protein``) and every control that
    declares a position, matching :func:`check_anchor_residues` and
    :func:`check_controls`.

    >>> sorted(residue_site_accessions({
    ...     "reference_protein": {"id": "UniProtKB:P1"},
    ...     "residue_sites": [
    ...         {"positive_controls": [{"id": "UniProtKB:P2", "control_position": 5,
    ...                                 "control_residue": "C"}]},
    ...         {"anchor": {"id": "UniProtKB:P3"},
    ...          "negative_controls": [{"id": "UniProtKB:P4"}]},
    ...     ],
    ... }))
    ['UniProtKB:P1', 'UniProtKB:P2', 'UniProtKB:P3']
    """
    default_anchor = (review.get("reference_protein") or {}).get("id")
    out: set[str] = set()
    for site in review.get("residue_sites") or []:
        anchor = (site.get("anchor") or {}).get("id") or default_anchor
        if anchor:
            out.add(anchor)
        for control in (site.get("positive_controls") or []) + (
            site.get("negative_controls") or []
        ):
            if (
                control.get("id")
                and control.get("control_position") is not None
                and control.get("control_residue") is not None
            ):
                out.add(control["id"])
    return out


def residue_position_accessions(obj: Any, under: str | None = None) -> set[str]:
    """UniProtKB accessions of every ResiduePosition (accession/position/residue).

    Used to prefetch what gene residue claims and finding residue mappings will
    check; non-UniProtKB prefixes are skipped because they are never fetched.
    With ``under``, only positions inside a value of that key are collected.

    >>> doc = {"a": [
    ...     {"accession": "UniProtKB:P1", "position": 3, "residue": "K"},
    ...     {"accession": "RefSeq:NP_1.1", "position": 3, "residue": "K"},
    ...     {"accession": "UniProtKB:P2"},
    ... ], "residue_claims": [{"anchor": {
    ...     "accession": "UniProtKB:P3", "position": 1, "residue": "M"}}]}
    >>> sorted(residue_position_accessions(doc))
    ['UniProtKB:P1', 'UniProtKB:P3']
    >>> sorted(residue_position_accessions(doc, under="residue_claims"))
    ['UniProtKB:P3']
    """
    out: set[str] = set()
    stack: list[tuple[Any, bool]] = [(obj, under is None)]
    while stack:
        node, inside = stack.pop()
        if isinstance(node, dict):
            acc = node.get("accession")
            if (
                inside
                and isinstance(acc, str)
                and "position" in node
                and "residue" in node
                and (":" not in acc or acc.startswith("UniProtKB:"))
            ):
                out.add(acc)
            stack.extend((v, inside or k == under) for k, v in node.items())
        elif isinstance(node, list):
            stack.extend((v, inside) for v in node)
    return out


@dataclass
class SequenceCache:
    """Fetches and caches UniProt sequences.

    Sequences are cached on disk so repeated runs do not refetch. ``.cache`` is
    gitignored, so in CI the cache is restored by an ``actions/cache`` step rather than
    coming from the checkout -- on a cold key the first run still resolves every
    sequence over the network.

    Retrieval failures retain accession/URL context and propagate with their cause;
    they are never converted into UNRESOLVED curation results.
    """

    cache_dir: Path
    _mem: dict[str, str] = field(default_factory=dict)
    _versions: dict[str, int] = field(default_factory=dict)
    _inactive: dict[str, InactiveEntryError] = field(default_factory=dict)

    def _fetch_json(self, acc: str) -> dict:
        data, _ = _get_json(
            UNIPROT_JSON.format(acc=acc), f"UniProt record {acc}"
        )
        return data

    def prefetch(self, accessions: Iterable[str]) -> int:
        """Fetch every uncached accession in batches; return how many were written.

        One request covers up to ``BATCH_SIZE`` accessions, so a cold cache costs a
        handful of requests instead of one per protein. Each record passes through
        the same validation as a single fetch and lands in the same ``.seq``/``.sv``
        files. Accessions the batch does not return (inactive, merged or unknown
        ones), and ones that do not look like UniProtKB accessions, are left for
        :meth:`get`, whose single-record fetch classifies them.

        Prefetching is an optimisation only. A chunk UniProt rejects outright (one
        bad accession makes the whole request a 400) is split in half until the
        part holding the offender is at most ``MIN_BISECT`` accessions, which go
        to single fetches; any other failure of a chunk is reported as a warning
        and its accessions are left to :meth:`get`. The exception is throttling:
        if UniProt is still answering 429, or 503 with a ``Retry-After``, after
        the retries, :class:`UniProtThrottled` is raised rather than falling back
        to hundreds of single requests against a server that has just asked us
        to slow down.
        """
        wanted: list[str] = []
        seen: set[str] = set()
        for accession in accessions:
            acc = accession.split(":")[-1].strip()
            if not acc or acc in seen or acc in self._mem or acc in self._inactive:
                continue
            seen.add(acc)
            if (self.cache_dir / f"{acc}.seq").exists():
                continue
            if UNIPROT_ACCESSION.fullmatch(acc):
                wanted.append(acc)
        if not wanted:
            return 0
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        stats = {"written": 0, "requests": 0, "failed": 0}
        for start in range(0, len(wanted), BATCH_SIZE):
            self._prefetch_chunk(wanted[start : start + BATCH_SIZE], stats)
        message = (
            f"UniProt prefetch: {stats['written']} of {len(wanted)} sequences in "
            f"{stats['requests']} request(s)"
        )
        if stats["failed"]:
            message += (
                f"; {stats['failed']} accession(s) left to single-record fetches "
                "after batch failures"
            )
            # Surfaces in the Actions run summary, so a degraded prefetch (and
            # any request volume that follows) is not silent.
            print(f"::warning title=UniProt prefetch degraded::{message}", file=sys.stderr)
        else:
            print(message, file=sys.stderr)
        return stats["written"]

    def _prefetch_chunk(self, chunk: list[str], stats: dict[str, int]) -> None:
        """Fetch one chunk of accessions; bisect it if UniProt rejects the request."""
        requested = set(chunk)
        url: str | None = (
            f"{UNIPROT_BATCH}?accessions={','.join(chunk)}"
            f"&fields=accession,sequence,sequence_version"
            f"&format=json&size={BATCH_SIZE}"
        )
        # A chunk fits in one page at the size we ask for; allow two more in case
        # UniProt serves smaller pages. Running out with a next link still set,
        # or a next link that repeats a fetched page, is reported as degraded
        # below, so a server that drip-feeds records cannot hold us here.
        pages_left = len(chunk) // BATCH_SIZE + 3
        visited: set[str] = set()
        try:
            while url and pages_left > 0 and url not in visited:
                visited.add(url)
                pages_left -= 1
                stats["requests"] += 1
                data, headers = _get_json(url, f"{len(chunk)} UniProt records (batch)")
                results = data.get("results") if isinstance(data, dict) else None
                new = 0
                for record in results or []:
                    acc = record.get("primaryAccession") if isinstance(record, dict) else None
                    if acc not in requested or acc in self._mem:
                        continue
                    try:
                        seq = self._record_sequence(acc, record)
                    except InactiveEntryError:
                        continue  # remembered in self._inactive; get() raises it
                    except RuntimeError:
                        continue  # malformed record: get() refetches and reports it
                    replace_file(self.cache_dir / f"{acc}.seq", seq)
                    version = record.get("entryAudit", {}).get("sequenceVersion")
                    if version is not None:
                        replace_file(self.cache_dir / f"{acc}.sv", str(version))
                        self._versions[acc] = version
                    self._mem[acc] = seq
                    stats["written"] += 1
                    new += 1
                if not new:
                    # Nothing new on this page: whatever the batch did not return
                    # (inactive, merged, unknown) is the normal hand-off to get().
                    url = None
                    break
                url = _next_link(headers.get("Link") if headers else None)
            if url:
                # Stopped although UniProt offered another page: the page bound
                # ran out or the cursor repeated. That is a degradation, so say so
                # instead of letting get() quietly fetch the rest one by one.
                missing = sum(
                    1 for acc in chunk if acc not in self._mem and acc not in self._inactive
                )
                stats["failed"] += missing
                print(
                    f"WARNING: UniProt batch pagination stopped with pages left "
                    f"({'repeated cursor' if url in visited else 'page limit'}); "
                    f"{missing} accession(s) left to single-record fetches",
                    file=sys.stderr,
                )
        except RuntimeError as exc:
            cause = exc.__cause__
            code = retry_after = None
            if isinstance(cause, urllib.error.HTTPError):
                code = cause.code
                retry_after = cause.headers.get("Retry-After") if cause.headers else None
            # Terminal only when UniProt is asking us to slow down: a 429, or a
            # 503 that says when to come back. A bare 503 is more likely the batch
            # endpoint failing on its own, so that degrades to single fetches.
            if code == 429 or (code == 503 and retry_after):
                raise UniProtThrottled(
                    f"{exc}; UniProt is throttling this client, so the remaining "
                    "accessions were not fetched one by one"
                ) from cause
            if code is not None and 400 <= code < 500 and len(chunk) > MIN_BISECT:
                # One unacceptable accession fails the whole request: isolate it.
                half = len(chunk) // 2
                self._prefetch_chunk(chunk[:half], stats)
                self._prefetch_chunk(chunk[half:], stats)
                return
            stats["failed"] += sum(1 for acc in chunk if acc not in self._mem)
            print(f"WARNING: {exc}; falling back to single-record fetches", file=sys.stderr)
        except ValueError as exc:  # e.g. an unusable next-page URL
            stats["failed"] += sum(1 for acc in chunk if acc not in self._mem)
            print(
                f"WARNING: UniProt batch pagination failed ({exc}); falling back to "
                "single-record fetches",
                file=sys.stderr,
            )

    def _record_sequence(self, acc: str, data: object) -> str:
        """Validate a response before caching or classifying a cited accession.

        Only explicit inactive metadata denotes an inactive accession. Other
        sequence-less or malformed responses remain contextual hard errors.
        """
        entry_type = data.get("entryType") if isinstance(data, dict) else None
        try:
            if not isinstance(data, dict):
                raise TypeError("expected a JSON object")
            reason = data.get("inactiveReason")
            if reason is not None and not isinstance(reason, dict):
                raise TypeError("inactiveReason must be an object")
            reason_type = (reason or {}).get("inactiveReasonType")
            if entry_type == "Inactive" or (
                isinstance(reason_type, str) and bool(reason_type.strip())
            ):
                # Memory only: a later run must be able to observe reactivation.
                err = InactiveEntryError(acc, data)
                self._inactive[acc] = err
                raise err
            seq = data["sequence"]["value"]
            if not isinstance(seq, str) or not (
                seq and seq.isascii() and seq.isalpha() and seq.isupper()
            ):
                raise ValueError("sequence.value must be nonempty uppercase letters")
        except (KeyError, TypeError, ValueError) as exc:
            raise RuntimeError(
                f"UniProt record {acc} from {UNIPROT_JSON.format(acc=acc)} "
                f"has an invalid sequence payload (entryType={entry_type!r})"
            ) from exc
        return seq

    def get(self, accession: str) -> str:
        """Return the amino-acid sequence for a UniProt accession.

        A cached sequence is used even when no version file sits beside it: an older
        cache entry is still a valid sequence, and requiring both would force a refetch
        of everything the first time versions were introduced.
        """
        acc = accession.split(":")[-1]
        if acc in self._inactive:
            raise self._inactive[acc]
        if acc in self._mem:
            return self._mem[acc]
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        seq_path = self.cache_dir / f"{acc}.seq"
        if seq_path.exists():
            seq = seq_path.read_text().strip()
        else:
            data = self._fetch_json(acc)
            seq = self._record_sequence(acc, data)
            replace_file(seq_path, seq)
            version = data.get("entryAudit", {}).get("sequenceVersion")
            if version is not None:
                replace_file(self.cache_dir / f"{acc}.sv", str(version))
                self._versions[acc] = version
        self._mem[acc] = seq
        return seq

    def sequence_version(self, accession: str) -> int | None:
        """Return the UniProt sequence version, fetching it only if not already known.

        Looked up lazily: only a claim that actually pinned a version asks for this, so
        an unversioned corpus costs no extra requests.
        """
        acc = accession.split(":")[-1]
        if acc in self._inactive:
            raise self._inactive[acc]
        if acc in self._versions:
            return self._versions[acc]
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        ver_path = self.cache_dir / f"{acc}.sv"
        if ver_path.exists():
            version = int(ver_path.read_text().strip())
        else:
            data = self._fetch_json(acc)
            self._record_sequence(acc, data)
            version = data.get("entryAudit", {}).get("sequenceVersion")
            if version is None:
                return None
            replace_file(ver_path, str(version))
        self._versions[acc] = version
        return version


def _residue_at(seq: str, position: int) -> str | None:
    """Return the 1-based residue, or None if the position is out of range."""
    if 1 <= position <= len(seq):
        return seq[position - 1]
    return None


def check_anchor_residues(
    review: dict, cache: SequenceCache
) -> list[ResidueCheck]:
    """Check every curated residue position against its anchor protein's sequence.

    The anchor is the site's own ``anchor`` if present, else the family
    ``reference_protein``. A site with neither is UNRESOLVED rather than FAIL: the claim
    is incomplete, not contradicted.
    """
    family = review.get("family_id", "?")
    default_anchor = (review.get("reference_protein") or {}).get("id")
    results: list[ResidueCheck] = []

    for site in review.get("residue_sites") or []:
        site_id = site.get("site_id", "?")
        anchor = (site.get("anchor") or {}).get("id") or default_anchor
        if not anchor:
            results.append(
                ResidueCheck(
                    family, site_id, "-", 0, [], None, Outcome.UNRESOLVED,
                    "no anchor on the site and no reference_protein on the family",
                    kind="ANCHOR_MISSING",
                )
            )
            continue

        try:
            seq = cache.get(anchor)
            pinned = site.get("anchor_sequence_version")
            current = cache.sequence_version(anchor) if pinned is not None else None
        except InactiveEntryError as exc:
            results.append(
                ResidueCheck(
                    family, site_id, anchor, 0, [], None, Outcome.FAIL,
                    f"{exc.describe()}; choose a live anchor protein",
                    kind="ANCHOR_RESIDUE",
                )
            )
            continue
        drift = ""
        if pinned is not None:
            if current is not None and current != pinned:
                drift = (
                    f" [anchor sequence version has moved {pinned} -> {current} "
                    "since this site was curated]"
                )
        for res in site.get("residues") or []:
            pos = res["position"]
            expected = list(res["expected"])
            observed = _residue_at(seq, pos)
            if observed is None:
                outcome = Outcome.FAIL
                msg = f"position beyond end of sequence (length {len(seq)}){drift}"
            elif observed in expected:
                outcome = Outcome.PASS
                msg = f"expected {'/'.join(expected)}, found {observed}{drift}"
            else:
                outcome = Outcome.FAIL
                msg = (
                    f"expected {'/'.join(expected)}, found {observed} "
                    f"-- the curated position does not carry the curated residue{drift}"
                )
            results.append(
                ResidueCheck(family, site_id, anchor, pos, expected, observed, outcome, msg, kind="ANCHOR_RESIDUE")
            )

        motif = site.get("motif")
        if motif:
            results.append(_check_motif(family, site_id, anchor, seq, motif))

    return results


def _check_motif(
    family: str, site_id: str, anchor: str, seq: str, motif: dict
) -> ResidueCheck:
    """Check that the anchor's declared block matches the curated pattern."""
    import re

    start, end = motif["start"], motif["end"]
    pattern = motif["pattern_regex"]
    if not (1 <= start <= end <= len(seq)):
        return ResidueCheck(
            family, site_id, anchor, start, [pattern], None, Outcome.FAIL,
            f"block {start}-{end} is out of range for a {len(seq)}-residue sequence",
            kind="MOTIF",
        )
    block = seq[start - 1 : end]
    if re.fullmatch(pattern, block):
        return ResidueCheck(
            family, site_id, anchor, start, [pattern], block, Outcome.PASS,
            f"block {start}-{end} is {block!r}, matches /{pattern}/",
            kind="MOTIF",
        )
    return ResidueCheck(
        family, site_id, anchor, start, [pattern], block, Outcome.FAIL,
        f"block {start}-{end} is {block!r}, does not match /{pattern}/",
        kind="MOTIF",
    )


def check_term_assessment_site_refs(review: dict) -> list[ResidueCheck]:
    """A ``RESIDUE_DETERMINED`` term assessment must point at a real site in this review.

    Without this the pointer is decorative: a term could claim its applicability is
    decided by a site that does not exist, and nothing would notice.
    """
    family = review.get("family_id", "?")
    known = {
        s.get("site_id") for s in (review.get("residue_sites") or []) if s.get("site_id")
    }
    results: list[ResidueCheck] = []
    for assessment in review.get("term_assessments") or []:
        site = assessment.get("determined_by_site")
        if not site:
            continue
        term = (assessment.get("assessed_term") or {}).get("id", "?")
        if site in known:
            results.append(
                ResidueCheck(family, site, term, 0, [], None, Outcome.PASS,
                             f"determined_by_site resolves to site '{site}'", kind="TERM_SITE_REF")
            )
        else:
            results.append(
                ResidueCheck(family, site, term, 0, [], None, Outcome.FAIL,
                             f"determined_by_site '{site}' is not a residue site in this "
                             f"review; known sites are {sorted(known) or '(none)'}", kind="TERM_SITE_REF")
            )
    return results


class PantherTerm(NamedTuple):
    """One PANTHER identifier found in a review, with the rule that governs it.

    ``must_be_own_subfamily`` travels with the term rather than being matched against a
    set of path strings elsewhere. A path-string set is a rename away from silently
    dropping a slot: SUBFAMILY_SLOTS previously had to spell
    ``"affected_subfamilies[]"`` exactly, and that slot's failure mode is invisible --
    ``check_pruning_conflicts`` skips genes not in the affected set, so a bad id there
    does not misfire, it quietly stops the pruning check from examining the node, and
    absent conflicts read as no conflicts.
    """

    path: str
    curie: str | None
    label: str | None
    must_be_own_subfamily: bool = False


def _iter_panther_terms(review: dict):
    """Yield a :class:`PantherTerm` for every PANTHER identifier in the review."""
    yield PantherTerm("family_id", review.get("family_id"), review.get("family_name"))
    for sub in review.get("subfamilies") or []:
        yield PantherTerm(
            "subfamilies[].subfamily_id", sub.get("subfamily_id"), sub.get("label"),
            must_be_own_subfamily=True,
        )
        if sub.get("clade_node_id"):
            yield PantherTerm(
                "subfamilies[].clade_node_id", sub["clade_node_id"], None
            )
    for node in review.get("node_assessments") or []:
        yield PantherTerm("node_assessments[].node_id", node.get("node_id"), None)
        for sf in node.get("affected_subfamilies") or []:
            yield PantherTerm(
                "node_assessments[].affected_subfamilies[]", sf.get("id"),
                sf.get("label"), must_be_own_subfamily=True,
            )
    for ta in review.get("term_assessments") or []:
        for sf in ta.get("applicable_subfamilies") or []:
            yield PantherTerm(
                "term_assessments[].applicable_subfamilies[]", sf.get("id"),
                sf.get("label"), must_be_own_subfamily=True,
            )


def check_panther_ids(
    review: dict,
    labels: Mapping[str, str],
    members: Mapping[str, str],
    gaps: "MemberIndexGaps | None" = None,
    alternates: "Mapping[str, str] | None" = None,
    previous: "PreviousRelease | None" = None,
) -> list[ResidueCheck]:
    """Check every PANTHER family/subfamily id resolves, and that labels are verbatim.

    CLAUDE.md's rule applies with full force here: a plausible-sounding label is exactly
    how a wrong family id stays hidden, because the id is real and nothing else catches
    it. So the label must equal PANTHER's official name character for character.

    PTN node ids are skipped -- they are not in panther.obo and are checked separately
    against PAINT.

    Membership is checked where the PANTHER member index covers the protein. Coverage is
    partial (it indexes cited proteins), so an absent accession is UNRESOLVED rather than
    a failure, matching the convention documented in CLAUDE.md. Where PANTHER's
    classification files and UniProt disagree (``alternates``), a member matching
    either is accepted, and the disagreement is reported as UNRESOLVED.

    During a PANTHER switch (``previous`` set), an id, label or membership that was
    right in the previous release but changed in the current one is UNRESOLVED, with
    a pointer to ``just panther-release-diff``, so remaps can land in batches.
    """
    from ai_gene_review.etl.panther_families import PANTHER_RELEASE

    alternates = alternates or {}
    remap_hint = "remap it from `just panther-release-diff`"
    family = review.get("family_id", "?")
    results: list[ResidueCheck] = []

    from ai_gene_review.validation.module_validator import (
        _is_panther_subfamily,
        _panther_family_base,
    )

    own_family = _panther_family_base(family)
    if family and own_family is None:
        results.append(
            ResidueCheck(
                family, "family_id", family, 0, [], None, Outcome.UNRESOLVED,
                "family_id is not a usable PANTHER family CURIE, so subfamilies "
                "cannot be checked against it",
                kind="PANTHER_FAMILY_SCOPE",
            )
        )

    def scope_failure(term: PantherTerm, curie: str) -> "ResidueCheck | None":
        """A subfamily slot holding a family id, or another family's subfamily.

        Both are facts about the id string, true in every release, so they are
        checked before any switch allowance can defer the id.
        """
        if not term.must_be_own_subfamily:
            return None
        if not _is_panther_subfamily(curie):
            return ResidueCheck(
                family, term.path, curie, 0, [], None, Outcome.FAIL,
                f"{curie} is a family, not a subfamily; a family id here "
                "matches no member's subfamily and would flag every one of "
                "them as a scope violation",
                kind="PANTHER_FAMILY_SCOPE",
            )
        if own_family and _panther_family_base(curie) != own_family:
            return ResidueCheck(
                family, term.path, curie, 0, [], None, Outcome.FAIL,
                f"{curie} belongs to a different family; this review is "
                f"about {family}",
                kind="PANTHER_FAMILY_SCOPE",
            )
        return None

    for term in _iter_panther_terms(review):
        path, curie, label = term.path, term.curie, term.label
        if not curie or curie.startswith("PANTHER:PTN"):
            continue
        # Resolution first: a non-PANTHER CURIE is not "a family, not a subfamily",
        # it is simply unresolvable, and that is the clearer message.
        if curie not in labels:
            # Deferred only when the review still carries the previous release's name
            # (or no label): a label wrong in both releases fails, as in modules.
            if (
                previous is not None
                and curie in previous.labels
                and label in (None, previous.labels[curie])
            ):
                results.append(
                    scope_failure(term, curie)
                    or ResidueCheck(
                        family, path, curie, 0, [], None, Outcome.UNRESOLVED,
                        f"{curie} is not in PANTHER {PANTHER_RELEASE}; it was "
                        f"{previous.labels[curie]!r} in {previous.release}; {remap_hint}",
                        kind="PANTHER_ID",
                    )
                )
                continue
            results.append(
                ResidueCheck(
                    family, path, curie, 0, [], None, Outcome.FAIL,
                    f"{curie} does not resolve in panther.obo",
                    kind="PANTHER_ID",
                )
            )
            continue
        failure = scope_failure(term, curie)
        if failure is not None:
            results.append(failure)
            continue
        official = labels[curie]
        if (
            label is not None
            and label != official
            and previous is not None
            and label == previous.labels.get(curie)
        ):
            results.append(
                ResidueCheck(
                    family, path, curie, 0, [], None, Outcome.UNRESOLVED,
                    f"renamed since PANTHER {previous.release}: {label!r} is now "
                    f"{official!r} in {PANTHER_RELEASE}; the id may now name something "
                    f"else, so {remap_hint}",
                    kind="PANTHER_LABEL",
                )
            )
        elif label is not None and label != official:
            results.append(
                ResidueCheck(
                    family, path, curie, 0, [], None, Outcome.FAIL,
                    f"label {label!r} is not PANTHER's official name {official!r}; "
                    "fix the id rather than the label if they name different things",
                    kind="PANTHER_LABEL",
                )
            )
        else:
            results.append(
                ResidueCheck(
                    family, path, curie, 0, [], None, Outcome.PASS,
                    f"{curie} resolves" + (" with the official label" if label else ""),
                    kind="PANTHER_LABEL" if label else "PANTHER_ID",
                )
            )

    # every protein named under a subfamily should belong to it
    for sub in review.get("subfamilies") or []:
        declared = sub.get("subfamily_id")
        if not declared:
            continue
        bare = declared.split(":", 1)[1]
        # The bump changed what this id names (gone or renamed), so a member the previous
        # release did not classify cannot be judged against it until the id is remapped.
        # Name equality is a proxy: a subfamily renumbered under an identical generic name
        # reads as unchanged here, so such a member still fails and needs a look.
        declared_changed = (
            previous is not None
            and declared in previous.labels
            and previous.labels[declared] != labels.get(declared)
        )
        for member in sub.get("representative_members") or []:
            acc = (member.get("id") or "").split(":")[-1]
            if acc not in members:
                if gaps is not None and acc in gaps.absent:
                    detail = (
                        "PANTHER and UniProt hold no family for it, so membership "
                        "cannot be checked and re-indexing will not help"
                    )
                elif gaps is not None and acc in gaps.unchecked:
                    detail = (
                        "UniProt was not consulted for it; rerun "
                        "`just refresh-panther-members` to resolve its status"
                    )
                else:
                    detail = "not indexed yet; run `just refresh-panther-members`"
                results.append(
                    ResidueCheck(
                        family, declared, acc, 0, [], None, Outcome.UNRESOLVED,
                        f"membership not checked: {detail}",
                        kind="PANTHER_MEMBERSHIP",
                    )
                )
            elif members[acc] != bare and alternates.get(acc) == bare:
                results.append(
                    ResidueCheck(
                        family, declared, acc, 0, [], None, Outcome.UNRESOLVED,
                        f"sources disagree: PANTHER's classification files put it in "
                        f"{members[acc]}, UniProt's cross-reference in the declared "
                        f"{bare}; both are accepted",
                        kind="PANTHER_MEMBERSHIP",
                    )
                )
            elif (
                members[acc] != bare
                and previous is not None
                and previous.members.get(acc) == bare
            ):
                results.append(
                    ResidueCheck(
                        family, declared, acc, 0, [], None, Outcome.UNRESOLVED,
                        f"is classified {members[acc]} in PANTHER {PANTHER_RELEASE}, but "
                        f"{bare} as declared in {previous.release}; {remap_hint}",
                        kind="PANTHER_MEMBERSHIP",
                    )
                )
            elif members[acc] != bare and declared_changed and previous is not None and (
                acc not in previous.members
            ):
                results.append(
                    ResidueCheck(
                        family, declared, acc, 0, [], None, Outcome.UNRESOLVED,
                        f"is classified {members[acc]} in PANTHER {PANTHER_RELEASE}; the "
                        f"declared {bare} changed meaning since {previous.release}, which "
                        f"did not classify this protein; {remap_hint}",
                        kind="PANTHER_MEMBERSHIP",
                    )
                )
            elif members[acc] != bare:
                results.append(
                    ResidueCheck(
                        family, declared, acc, 0, [], None, Outcome.FAIL,
                        f"is classified {members[acc]}, not the declared {bare}",
                        kind="PANTHER_MEMBERSHIP",
                    )
                )
            else:
                results.append(
                    ResidueCheck(
                        family, declared, acc, 0, [], None, Outcome.PASS,
                        f"is classified {members[acc]} as declared",
                        kind="PANTHER_MEMBERSHIP",
                    )
                )
    return results


GAIN_VERDICTS = frozenset({"SOUND", "TOO_DEEP", "WRONG_NODE", "NEEDS_PRUNING", "TERM_SUPERSEDED"})
LOSS_VERDICTS = frozenset({"LOSS_SUPPORTED", "LOSS_CONTRADICTED", "LOSS_TOO_BROAD", "LOSS_STALE"})


def node_polarity_problem(assessment: dict, term_rows: list) -> str | None:
    """Return why a node assessment's evidence/negation/verdict disagree with PAINT, or None.

    ``term_rows`` are the family's PAINT rows for this node and term. A PAINT loss (IRD,
    IKR or a rare NOT|IBD) must be declared ``negated: true`` with its evidence code and
    judged with a LOSS_* verdict; a gain must not be. Without this an IRD can be assessed
    as though it were an IBD, and a "WRONG_NODE" on a loss reads, to the family/gene
    cross-check, as the opposite of what the reviewer meant.

    >>> class Row:
    ...     def __init__(self, evidence, negated):
    ...         self.evidence, self.negated = evidence, negated
    >>> ird = [Row("IRD", True)]
    >>> node_polarity_problem({"assessment": "LOSS_SUPPORTED", "negated": True,
    ...                        "evidence": "IRD"}, ird) is None
    True
    >>> node_polarity_problem({"assessment": "WRONG_NODE"}, ird)
    'PAINT records this as a loss (IRD); declare negated: true and evidence: IRD'
    >>> node_polarity_problem({"assessment": "SOUND", "negated": True, "evidence": "IRD"}, ird)
    "verdict SOUND is for gain rows; a loss row needs one of ['LOSS_CONTRADICTED', 'LOSS_STALE', 'LOSS_SUPPORTED', 'LOSS_TOO_BROAD'] or UNRESOLVED"
    >>> node_polarity_problem({"assessment": "SOUND"}, [Row("IBD", False)]) is None
    True
    >>> node_polarity_problem({"assessment": "SOUND", "evidence": "IKR"}, [Row("IBD", False)])
    "declared evidence IKR, but PAINT records ['IBD'] for this node and term"
    """
    paint_negated = {bool(getattr(r, "negated", False)) for r in term_rows}
    paint_evidence = sorted({getattr(r, "evidence", "") for r in term_rows} - {""})
    declared_negated = bool(assessment.get("negated", False))
    declared_evidence = assessment.get("evidence")
    verdict = assessment.get("assessment", "")

    if declared_evidence and paint_evidence and declared_evidence not in paint_evidence:
        return (
            f"declared evidence {declared_evidence}, but PAINT records {paint_evidence} "
            "for this node and term"
        )
    if True in paint_negated and False not in paint_negated:
        if not declared_negated or not declared_evidence:
            ev = "/".join(paint_evidence) or "IRD/IKR"
            return f"PAINT records this as a loss ({ev}); declare negated: true and evidence: {ev}"
    elif declared_negated and paint_negated == {False}:
        return "declared negated: true, but PAINT records a gain (not a NOT) here"
    if declared_negated and verdict in GAIN_VERDICTS:
        return (
            f"verdict {verdict} is for gain rows; a loss row needs one of "
            f"{sorted(LOSS_VERDICTS)} or UNRESOLVED"
        )
    if not declared_negated and verdict in LOSS_VERDICTS:
        return f"verdict {verdict} is for loss rows; declare negated: true and evidence"
    return None


#: PAINT actions a node verdict may request, and whether each needs a target node.
#: Verdicts absent from this map (SOUND, LOSS_SUPPORTED, UNRESOLVED) take no action.
ALLOWED_PAINT_ACTIONS: dict[str, frozenset[str]] = {
    "TOO_DEEP": frozenset({"MOVE_IBD", "REMOVE_IBD"}),
    "WRONG_NODE": frozenset({"MOVE_IBD", "REMOVE_IBD"}),
    "NEEDS_PRUNING": frozenset({"ADD_IRD", "ADD_IKR"}),
    "TERM_SUPERSEDED": frozenset({"REMOVE_IBD"}),
    "LOSS_CONTRADICTED": frozenset({"REMOVE_LOSS"}),
    "LOSS_STALE": frozenset({"REMOVE_LOSS"}),
    "LOSS_TOO_BROAD": frozenset({"MOVE_LOSS"}),
}
TARGETED_PAINT_ACTIONS = frozenset({"MOVE_IBD", "MOVE_LOSS", "ADD_IRD", "ADD_IKR"})
#: Verdicts whose target must lie strictly below the assessed node. WRONG_NODE is absent:
#: a wrongly placed IBD may belong anywhere in the family.
DESCENDANT_TARGET_VERDICTS = frozenset({"TOO_DEEP", "NEEDS_PRUNING", "LOSS_TOO_BROAD"})


def _proposed_action_fit_problem(assessment: dict) -> str | None:
    """Check the verdict/action pairing and target presence, without the tree.

    >>> _proposed_action_fit_problem({"assessment": "SOUND",
    ...     "proposed_action": {"paint_action": "REMOVE_IBD"}})
    'verdict SOUND takes no proposed action'
    >>> _proposed_action_fit_problem({"assessment": "TOO_DEEP",
    ...     "proposed_action": {"paint_action": "REMOVE_IBD"}}) is None
    True
    >>> _proposed_action_fit_problem({"proposed_action": {"paint_action": "REMOVE_IBD"}})
    'a proposed action needs an assessment verdict'
    """
    verdict = assessment.get("assessment", "")
    proposal = assessment.get("proposed_action") or {}
    action = proposal.get("paint_action", "")
    target = proposal.get("target_node_id")
    if not verdict:
        return "a proposed action needs an assessment verdict"
    allowed = ALLOWED_PAINT_ACTIONS.get(verdict)
    if allowed is None:
        return f"verdict {verdict} takes no proposed action"
    if action not in allowed:
        return f"{action} is not allowed for verdict {verdict}; use one of {sorted(allowed)}"
    if action in TARGETED_PAINT_ACTIONS and not target:
        return f"{action} needs a target_node_id"
    if action not in TARGETED_PAINT_ACTIONS and target:
        return f"{action} acts on the assessed node and takes no target_node_id"
    return None


def evaluate_proposed_action(
    assessment: dict,
    under: dict[str, list[str]],
    leaves: Iterable[str] = (),
) -> tuple[Outcome, str]:
    """Judge a node assessment's ``proposed_action`` against its verdict and the tree.

    ``under`` maps each internal PANTHER node of the family to the leaves below it, and
    ``leaves`` lists the family's leaf nodes (the ``under`` and ``leaves`` tables of
    ``ai_gene_review.etl.panther_trees``). The action must fit the verdict (see
    ``ALLOWED_PAINT_ACTIONS``). A targeted action's node must be a node of the family,
    internal or leaf (a loss in a single gene is placed at its leaf), other than the
    assessed one; a target in neither table is not in the family at all and fails. For
    TOO_DEEP, NEEDS_PRUNING and LOSS_TOO_BROAD the target must lie strictly below the
    assessed node.

    Ancestry is read from leaf sets. A leaf target is below the assessed node exactly when
    the node's clade contains it. Two internal nodes of a single-child chain share every
    leaf and cannot be ordered this way; such a pair is reported UNRESOLVED rather than
    FAIL, so a correct move along the chain is never rejected.

    >>> under = {"PTN1": ["a", "b", "c"], "PTN2": ["a", "b"], "PTN3": ["a", "b"]}
    >>> leaves = ["a", "b", "c"]
    >>> def move(node, verdict, action, target):
    ...     return evaluate_proposed_action({"node_id": f"PANTHER:{node}",
    ...         "assessment": verdict, "proposed_action": {"paint_action": action,
    ...         "target_node_id": f"PANTHER:{target}"}}, under, leaves)
    >>> move("PTN1", "TOO_DEEP", "MOVE_IBD", "PTN2")[0].value
    'PASS'
    >>> move("PTN2", "NEEDS_PRUNING", "ADD_IKR", "PTN1")
    (<Outcome.FAIL: 'FAIL'>, 'target PTN1 is not below the assessed node PTN2')
    >>> move("PTN2", "TOO_DEEP", "MOVE_IBD", "PTN3")[0].value
    'UNRESOLVED'
    >>> move("PTN1", "NEEDS_PRUNING", "ADD_IKR", "c")[0].value
    'PASS'
    >>> move("PTN1", "TOO_DEEP", "MOVE_IBD", "PTN99")
    (<Outcome.FAIL: 'FAIL'>, "target PTN99 is not a node of this family's PANTHER tree")
    """
    action = (assessment.get("proposed_action") or {}).get("paint_action", "?")
    fit = _proposed_action_fit_problem(assessment)
    if fit:
        return Outcome.FAIL, fit
    target = (assessment["proposed_action"].get("target_node_id") or "").split(":")[-1]
    if not target:
        return Outcome.PASS, f"{action} fits the verdict"
    node = (assessment.get("node_id") or "").split(":")[-1]
    leaf_set = set(leaves)
    if target == node:
        return Outcome.FAIL, f"target {target} is the assessed node itself"
    if target not in under and target not in leaf_set:
        return Outcome.FAIL, f"target {target} is not a node of this family's PANTHER tree"
    if assessment.get("assessment") in DESCENDANT_TARGET_VERDICTS:
        node_leaves = set(under.get(node, []))
        target_leaves = set(under.get(target, [target]))
        if not node_leaves:
            return Outcome.FAIL, (
                f"assessed node {node} is not an internal node of this family's tree, so "
                "nothing lies below it"
            )
        if target not in under:
            # A leaf target: it is below the assessed node exactly when the node's clade
            # contains it, even when it is that clade's only leaf.
            if target in node_leaves:
                return Outcome.PASS, f"{action} fits the verdict and the PANTHER tree"
            return Outcome.FAIL, f"target {target} is not below the assessed node {node}"
        if target_leaves == node_leaves:
            return Outcome.UNRESOLVED, (
                f"target {target} and node {node} share every leaf (a single-child "
                "chain), so the leaf table cannot tell which is below the other"
            )
        if not target_leaves < node_leaves:
            return Outcome.FAIL, f"target {target} is not below the assessed node {node}"
    return Outcome.PASS, f"{action} fits the verdict and the PANTHER tree"


def proposed_action_problem(
    assessment: dict, under: dict[str, list[str]], leaves: Iterable[str] = ()
) -> str | None:
    """Return why a ``proposed_action`` fails, or None when it passes or is undecidable.

    A boolean-style view of ``evaluate_proposed_action`` for callers (chiefly the tests)
    that only need to know whether the action is rejected; the validator itself uses
    ``evaluate_proposed_action`` so it can report UNRESOLVED.

    >>> under = {"PTN1": ["a", "b", "c"], "PTN2": ["a", "b"]}
    >>> proposed_action_problem({"node_id": "PANTHER:PTN1", "assessment": "TOO_DEEP",
    ...     "proposed_action": {"paint_action": "MOVE_IBD",
    ...                         "target_node_id": "PANTHER:PTN2"}}, under) is None
    True
    """
    outcome, message = evaluate_proposed_action(assessment, under, leaves)
    return message if outcome is Outcome.FAIL else None


TreeLoader = Callable[[str], dict[str, Any] | None]


def check_proposed_actions(review: dict, tree_loader: TreeLoader) -> list[ResidueCheck]:
    """Check every node assessment's ``proposed_action`` against its verdict and the tree.

    ``tree_loader(family)`` returns the compact PANTHER tree (``{"leaves": ..., "under":
    ...}``) for a bare family id such as ``PTHR24416``, or None when it cannot be fetched.
    It is called at most once, and only when the review proposes an action. Without a
    usable tree (none, or one with no internal nodes) the verdict/action pairing is still
    enforced, and the tree relation is UNRESOLVED.
    """
    family_id = review.get("family_id", "?")
    proposals = [a for a in review.get("node_assessments") or [] if a.get("proposed_action")]
    if not proposals:
        return []
    tree = tree_loader(family_id.split(":")[-1]) or {}
    under = tree.get("under") or {}
    leaves = list(tree.get("leaves") or {})
    results: list[ResidueCheck] = []
    for assessment in proposals:
        node = assessment.get("node_id", "?")
        term = (assessment.get("asserted_term") or {}).get("id", "?")
        action = assessment["proposed_action"].get("paint_action", "?")
        if not under:
            problem = _proposed_action_fit_problem(assessment)
            outcome = Outcome.FAIL if problem else Outcome.UNRESOLVED
            message = problem or (
                f"{action} fits the verdict; target not checked: PANTHER tree unavailable"
            )
        else:
            outcome, message = evaluate_proposed_action(assessment, under, leaves)
        results.append(
            ResidueCheck(family_id, node, term, 0, [], None, outcome, message,
                         kind="NODE_PROPOSED_ACTION")
        )
    return results


def check_node_assessments(review: dict, paint_index: dict) -> list[ResidueCheck]:
    """Check every ``node_assessment`` against the family's own cached PAINT rows.

    A node assessment claims "PAINT asserted term T at node N". That is checkable against
    ``interpro/panther/<PTHR>/<PTHR>-paint.tsv``, and checking it stops an agent inventing
    a plausible node/term pairing -- the same class of hallucination that curated PANTHER
    family ids already guard against.

    Three things are verified, and the second matters more than it looks:

    1. The node exists in the cached PAINT index at all.
    2. The node belongs to **this** family. PTN ids are *not* family-unique -- 283 of the
       6094 nodes in this repo's PAINT slices appear under more than one family (e.g.
       PTN000010968 under PTHR43464, PTHR43591 and PTHR44068), so a family-agnostic lookup
       would happily accept another family's node.
    3. The asserted term is actually recorded at that node, rather than merely being a term
       the family carries somewhere.
    """
    family_id = review.get("family_id", "?")
    bare_family = family_id.split(":")[-1]
    results: list[ResidueCheck] = []

    for assessment in review.get("node_assessments") or []:
        node = assessment.get("node_id", "?")
        term = (assessment.get("asserted_term") or {}).get("id", "?")
        rows = paint_index.get(node, [])

        if not rows:
            results.append(
                ResidueCheck(
                    family_id, node, term, 0, [], None, Outcome.FAIL,
                    "node not found in any cached interpro/panther/*/*-paint.tsv",
                    kind="NODE_EXISTS",
                )
            )
            continue

        family_rows = [r for r in rows if getattr(r, "family", "") == bare_family]
        if not family_rows:
            seen = sorted({getattr(r, "family", "?") for r in rows})
            results.append(
                ResidueCheck(
                    family_id, node, term, 0, [], None, Outcome.FAIL,
                    f"node exists but belongs to {seen}, not {bare_family}",
                    kind="NODE_FAMILY",
                )
            )
            continue

        # seeds, when declared, must actually appear in PAINT's with-list for this
        # (node, term). A curated seed list is allowed to be a readable subset, but a
        # seed PAINT never recorded is a fabrication.
        declared = {
            s.get("id", "").split(":")[-1]
            for s in (assessment.get("seeds") or [])
            if isinstance(s, dict)
        }
        if declared:
            paint_seeds: set[str] = set()
            for r in family_rows:
                if getattr(r, "go_id", "") == term:
                    paint_seeds |= {
                        piece.split(":")[-1]
                        for piece in (getattr(r, "seeds", "") or "").split("|")
                        if piece
                    }
            unknown = declared - paint_seeds
            if unknown:
                results.append(
                    ResidueCheck(
                        family_id, node, term, 0, [], None, Outcome.FAIL,
                        f"declared seed(s) {sorted(unknown)} do not appear in PAINT's "
                        f"with-list for this node and term",
                        kind="NODE_SEEDS",
                    )
                )
            else:
                results.append(
                    ResidueCheck(
                        family_id, node, term, 0, [], None, Outcome.PASS,
                        f"all {len(declared)} declared seed(s) appear in PAINT's "
                        f"with-list of {len(paint_seeds)}",
                        kind="NODE_SEEDS",
                    )
                )

        terms_here = {getattr(r, "go_id", "") for r in family_rows}
        if term in terms_here:
            results.append(
                ResidueCheck(
                    family_id, node, term, 0, [], None, Outcome.PASS,
                    f"PAINT records {term} at this node in {bare_family}",
                    kind="NODE_ASSERTION",
                )
            )
            term_rows = [r for r in family_rows if getattr(r, "go_id", "") == term]
            problem = node_polarity_problem(assessment, term_rows)
            results.append(
                ResidueCheck(
                    family_id, node, term, 0, [], None,
                    Outcome.FAIL if problem else Outcome.PASS,
                    problem or "evidence, negation and verdict agree with PAINT",
                    kind="NODE_POLARITY",
                )
            )
        else:
            results.append(
                ResidueCheck(
                    family_id, node, term, 0, [], None, Outcome.FAIL,
                    f"PAINT does not record {term} at this node; "
                    f"terms present are {sorted(terms_here)}",
                    kind="NODE_ASSERTION",
                )
            )
    return results


#: Node verdicts that say PAINT's placement (of a gain or of a loss) is wrong.
PLACEMENT_DISPUTES = frozenset(
    {"TOO_DEEP", "WRONG_NODE", "NEEDS_PRUNING", "LOSS_CONTRADICTED", "LOSS_TOO_BROAD"}
)
#: Files that record what a node covers in the PANTHER tree: the release-derived node
#: listing (``just phylo-family``), a gene's own extract (``just phylo``), and the
#: older listing written from the PANTHER treeinfo service by ``tree_check.py``.
TREE_LISTING_SUFFIXES = ("-tree-nodes.yaml", "-phylo.yaml", "-tree-check.txt")


def check_node_tree_evidence(review: dict) -> list[ResidueCheck]:
    """Ask each verdict that disputes a PAINT placement to cite the tree.

    ``TOO_DEEP``, ``WRONG_NODE``, ``NEEDS_PRUNING``, ``LOSS_CONTRADICTED`` and
    ``LOSS_TOO_BROAD`` are claims about which leaves sit below a node and where its seeds
    are. The PAINT slice gives only the node id and the seed ids, so such a verdict should
    quote a tree listing in ``supported_by``. One that does not is reported UNRESOLVED,
    never FAIL: the verdict may well be right, but nothing shows that the tree was read.
    Verdicts that accept the placement are not asked for it.

    >>> a = {"node_id": "PANTHER:PTN1", "asserted_term": {"id": "GO:1"}, "assessment": "TOO_DEEP"}
    >>> [r.outcome.value for r in check_node_tree_evidence({"node_assessments": [a]})]
    ['UNRESOLVED']
    >>> a["supported_by"] = [{"reference_id": "file:interpro/panther/PTHR1/PTHR1-tree-nodes.yaml"}]
    >>> [r.outcome.value for r in check_node_tree_evidence({"node_assessments": [a]})]
    ['PASS']
    >>> check_node_tree_evidence({"node_assessments": [{"assessment": "SOUND"}]})
    []
    """
    family_id = review.get("family_id", "?")
    results: list[ResidueCheck] = []
    for assessment in review.get("node_assessments") or []:
        verdict = assessment.get("assessment")
        if verdict not in PLACEMENT_DISPUTES:
            continue
        node = assessment.get("node_id", "?")
        term = (assessment.get("asserted_term") or {}).get("id", "?")
        cited = any(
            str(item.get("reference_id", "")).endswith(TREE_LISTING_SUFFIXES)
            for item in assessment.get("supported_by") or []
            if isinstance(item, dict)
        )
        results.append(
            ResidueCheck(
                family_id, node, term, 0, [], None,
                Outcome.PASS if cited else Outcome.UNRESOLVED,
                f"{verdict} cites a tree listing"
                if cited
                else f"{verdict} does not quote the PANTHER tree; run `just phylo-family "
                f"{str(family_id).split(':')[-1]}` and quote the node's summary from its "
                "-tree-nodes.yaml in supported_by",
                kind="NODE_TREE_EVIDENCE",
            )
        )
    return results


#: Wrong ``clade_node_id`` values already merged when the clade-node check was added.
#: Each entry is (family, subfamily, clade node) as the check reports them. A listed
#: failure is reported but does not fail the run, so the corpus can be fixed in content
#: PRs; any other CLADE_NODE failure, including a new review's, blocks. The file only
#: shrinks: fix an entry, then run with ``--prune-baseline``. Never add to it by hand.
# Anchored to the project root, like the other conf/*_baseline.yaml files, so the
# baseline is found (and pruned in place) from any working directory.
CLADE_NODE_BASELINE = PROJECT_ROOT / "conf" / "clade_node_baseline.yaml"

BaselineKey = tuple[str, str, str]


def baseline_key(r: ResidueCheck) -> BaselineKey:
    """The baseline key of a CLADE_NODE result: (family, subfamily, clade node)."""
    return (r.family, r.site_id, r.accession)


def load_clade_node_baseline(path: Path = CLADE_NODE_BASELINE) -> frozenset[BaselineKey]:
    """Read the clade-node baseline; a missing file is an empty baseline.

    >>> load_clade_node_baseline(Path("/nonexistent/baseline.yaml"))
    frozenset()
    """
    if not path.exists():
        return frozenset()
    data = yaml.safe_load(path.read_text()) or {}
    return frozenset(
        (str(e["family"]), str(e["subfamily"]), str(e["clade_node_id"]))
        for e in data.get("entries") or []
    )


def write_clade_node_baseline(keys: Iterable[BaselineKey], path: Path = CLADE_NODE_BASELINE) -> None:
    """Write the baseline file, sorted, with its explanatory header."""
    header = (
        "# Wrong subfamily clade_node_id values merged before the clade-node check.\n"
        "#\n"
        "# Generated by ai_gene_review.validation.family_residue_validator; do not add\n"
        "# entries by hand. A listed CLADE_NODE failure is reported but does not fail the\n"
        "# run; any other one does. Fix an entry in its family review, then shrink this\n"
        "# file with:\n"
        "#   uv run python -m ai_gene_review.validation.family_residue_validator --prune-baseline\n"
    )
    entries = [
        {"family": f, "subfamily": s, "clade_node_id": n} for f, s, n in sorted(set(keys))
    ]
    path.write_text(header + yaml.safe_dump({"entries": entries}, sort_keys=False))


def blocking_failures(
    results: Iterable[ResidueCheck], baseline: frozenset[BaselineKey] = frozenset()
) -> list[ResidueCheck]:
    """FAIL results that block the run: all of them except baselined CLADE_NODE failures.

    >>> fail = ResidueCheck("PANTHER:F", "PANTHER:F:SF1", "PANTHER:PTN1", 0, [], None,
    ...                     Outcome.FAIL, "m", kind="CLADE_NODE")
    >>> len(blocking_failures([fail]))
    1
    >>> blocking_failures([fail], frozenset({baseline_key(fail)}))
    []
    """
    return [
        r for r in results
        if r.outcome is Outcome.FAIL
        and not (r.kind == "CLADE_NODE" and baseline_key(r) in baseline)
    ]


#: Start of the UNRESOLVED message when no release tree could be read for the family.
RELEASE_UNAVAILABLE = "the PANTHER release tree is unavailable"


def _subfamily_roots(tree: "FamilyTree", subfamily: str) -> list[str]:
    """Nodes PANTHER labels ``subfamily`` whose parent carries another label.

    PAINT labels every node of the tree, internal ones included, with a subfamily, so a
    subfamily's root is the topmost node carrying its label. A subfamily nested inside
    another relabels its own clade, which is why leaves below a root can belong to other
    subfamilies. Two or more roots mean PANTHER splits the subfamily across the tree.
    """
    labels = tree.subfamily_of
    return [
        an
        for an, node in tree.nodes.items()
        if labels.get(an) == subfamily
        and (node.parent is None or labels.get(node.parent) != subfamily)
    ]


def check_clade_nodes(
    review: dict,
    tree: "FamilyTree | None",
    locate: Callable[[str], tuple[str, str] | None] | None = None,
    paint_index: Mapping[str, list[PaintAnnotationRow]] | None = None,
) -> list[ResidueCheck]:
    """Check that each subfamily's ``clade_node_id`` is that subfamily's clade root.

    The root is read from the PANTHER release tree: the topmost node whose PAINT
    subfamily label is the subfamily (see :func:`_subfamily_roots`). With ``S`` the leaves
    labelled with the subfamily and ``R`` the root:

    * FAIL when the node is not in the family's tree and has no row in the family's own
      PAINT slice (``locate`` names the family that does hold it), when no leaf of ``S``
      sits below it, when it misses part of ``S``,
      or when it is above ``R`` and takes in leaves of other subfamilies;
    * PASS when it is ``R``, a node with the same leaves as ``R`` (a single-child chain),
      or a node below ``R`` that still covers all of ``S`` (only nested subfamilies are
      left out);
    * UNRESOLVED when the tree is unavailable, when the tree labels no node with the
      subfamily, when PANTHER splits the subfamily across several roots, giving the
      counts, or when the node is outside the family's release tree but PAINT annotates
      it in this family's slice (``paint_index``, keyed by ``PANTHER:PTN...``): PAINT
      then attaches the node to this family while the release tree files it under
      another, which is a discrepancy to report, not a wrong id.

    A subfamily entry without ``subfamily_id`` is only checked for the node being in the
    tree; one without ``clade_node_id`` is skipped.

    >>> check_clade_nodes({"subfamilies": [{"subfamily_id": "PANTHER:PTHR1:SF1"}]}, None)
    []
    >>> review = {"family_id": "PANTHER:PTHR1", "subfamilies": [
    ...     {"subfamily_id": "PANTHER:PTHR1:SF1", "clade_node_id": "PANTHER:PTN1"}]}
    >>> [r.outcome.value for r in check_clade_nodes(review, None)]
    ['UNRESOLVED']
    """
    family = str(review.get("family_id", "?"))
    results: list[ResidueCheck] = []

    def result(entry: dict, outcome: Outcome, message: str) -> ResidueCheck:
        return ResidueCheck(
            family, str(entry.get("subfamily_id") or "-"), str(entry["clade_node_id"]),
            0, [], None, outcome, message, kind="CLADE_NODE",
        )

    for entry in review.get("subfamilies") or []:
        node_id = entry.get("clade_node_id")
        if not node_id:
            continue
        if tree is None:
            # ``locate`` is only passed when a release was opened, so a missing tree
            # then means the family is absent from that release, not an unfetched cache.
            message = (
                f"{family} is not a family in the PANTHER release, so the clade node "
                "was not checked"
                if locate is not None
                else f"{RELEASE_UNAVAILABLE} for {family} (run `just "
                "fetch-panther-release`), so the clade node was not checked"
            )
            results.append(result(entry, Outcome.UNRESOLVED, message))
            continue
        ptn = str(node_id).removeprefix("PANTHER:")
        an = tree.an_of.get(ptn)
        if an is None:
            where = locate(ptn) if locate else None
            elsewhere = f"; it sits in {where[0]}" if where else ""
            paint_rows = [
                row for row in (paint_index or {}).get(f"PANTHER:{ptn}", [])
                if row.family.removeprefix("PANTHER:") == tree.family
            ]
            if paint_rows:
                # The slice's family column is this project's join (PANTHER's node-family
                # table, or a member's leaf GAF), so the rows show the node is cited for
                # this family, not that PANTHER assigns it here.
                where_note = (
                    f"; the release tree files it under {where[0]}" if where
                    else "; no tree in this release holds it (an older-release node?)"
                )
                results.append(result(
                    entry, Outcome.UNRESOLVED,
                    f"{node_id} is cited by {len(paint_rows)} row(s) in the {tree.family} "
                    f"PAINT slice but is not a node of the {tree.family} release tree"
                    f"{where_note}",
                ))
            else:
                results.append(result(
                    entry, Outcome.FAIL,
                    f"{node_id} is not a node of the {tree.family} tree{elsewhere}",
                ))
            continue
        below = set(tree.leaves_below(an))
        subfamily_id = entry.get("subfamily_id")
        if not subfamily_id:
            results.append(result(
                entry, Outcome.PASS,
                f"{node_id} is in the {tree.family} tree ({len(below)} leaves); no "
                "subfamily_id, so which subfamily it roots was not checked",
            ))
            continue
        subfamily = str(subfamily_id).removeprefix("PANTHER:")
        roots = _subfamily_roots(tree, subfamily)
        members = {
            leaf for leaf in tree.leaves_below(tree.root) if tree.subfamily_of.get(leaf) == subfamily
        }
        covered = below & members
        if not roots or not members:
            results.append(result(
                entry, Outcome.UNRESOLVED,
                f"the release tree labels no node {subfamily}, so its root cannot be found",
            ))
            continue
        coverage = f"{node_id} covers {len(covered)} of the subfamily's {len(members)} leaves"
        if not covered:
            results.append(result(
                entry, Outcome.FAIL,
                f"{node_id} has none of the {len(members)} leaves of {subfamily} below it",
            ))
            continue
        if len(roots) > 1:
            root_ids = ", ".join(sorted(f"PANTHER:{tree.ptn_of.get(r, r)}" for r in roots))
            results.append(result(
                entry, Outcome.UNRESOLVED,
                f"PANTHER places {subfamily} at {len(roots)} separate roots ({root_ids}), so "
                f"it has no single clade root; {coverage}, with {len(below - members)} "
                "leaves of other subfamilies",
            ))
            continue
        root = roots[0]
        expected = f"PANTHER:{tree.ptn_of.get(root, root)}"
        root_leaves = set(tree.leaves_below(root))
        if below == root_leaves or (below < root_leaves and covered == members):
            nested = len(below - members)
            results.append(result(
                entry, Outcome.PASS,
                f"{node_id} is the root of {subfamily}: it covers all {len(members)} of its "
                f"leaves" + (f" and {nested} leaves of nested subfamilies" if nested else ""),
            ))
        elif below < root_leaves:
            results.append(result(
                entry, Outcome.FAIL,
                f"{coverage}; it sits below the subfamily's root {expected}",
            ))
        else:
            results.append(result(
                entry, Outcome.FAIL,
                f"{node_id} sits above the subfamily's root {expected} and takes in "
                f"{len(below - root_leaves)} leaves of other subfamilies beside the "
                f"{len(members)} of {subfamily}",
            ))
    return results


def check_controls(review: dict, cache: SequenceCache) -> list[ResidueCheck]:
    """Validate the declared positive and negative controls.

    Controls are what make a residue site trustworthy, so this resolves them rather
    than merely counting them. An earlier PGRP analysis in this repo used Drosophila
    PGRP-LE as a "catalytic" control when it is itself non-catalytic, and every real
    amidase then appeared to have lost the site; that is the error this catches.

    Structural checks, always run:

    * a ``REQUIRED`` site needs both positive and negative controls, since only
      ``REQUIRED`` licenses contradicting a gene review;
    * no protein may be listed as both;
    * at least one positive control must be a protein other than the anchor. The
      anchor defines the positions, so asserting that the anchor has them is
      tautological and cannot corroborate anything.

    Residue checks, run per control that says what it carries at the site:

    * ``site_residues`` names an anchor position per entry, so each residue is judged
      against *that* position's expected set, and the two kinds of control are held to
      what each claims -- a positive control to every position of a conjunctive site, a
      negative control to losing any one of them;
    * ``control_position``/``control_residue`` is the one-position shorthand: the stated
      residue must really be there, and it is judged against the site's expected
      residues pooled over every position, because the shorthand cannot say which
      position it reports;
    * ``site_absent`` says a negative control has no such region at all; here only its
      coherence is checked (a positive control cannot claim it, and it cannot be
      combined with a declared position), while :func:`check_control_coverage` judges it
      against the alignment.

    A control that says none of these is reported UNRESOLVED -- its assertion is simply
    unchecked, which is worth surfacing rather than silently accepting.
    """
    family = review.get("family_id", "?")
    default_anchor = (review.get("reference_protein") or {}).get("id")
    results: list[ResidueCheck] = []

    for site in review.get("residue_sites") or []:
        site_id = site.get("site_id", "?")
        anchor = (site.get("anchor") or {}).get("id") or default_anchor
        strengths = {req.get("strength") for req in (site.get("required_for") or [])}
        pos_ctl = site.get("positive_controls") or []
        neg_ctl = site.get("negative_controls") or []
        expected = {
            r for res in (site.get("residues") or []) for r in (res.get("expected") or [])
        }
        per_position = {
            res["position"]: list(res.get("expected") or [])
            for res in (site.get("residues") or [])
            if res.get("position")
        }

        if "REQUIRED" in strengths and (not pos_ctl or not neg_ctl):
            results.append(
                ResidueCheck(
                    family, site_id, "-", 0, [], None, Outcome.FAIL,
                    "a REQUIRED site needs both positive and negative controls; "
                    f"got {len(pos_ctl)} positive, {len(neg_ctl)} negative",
                    kind="CONTROL_PRESENCE",
                )
            )
            continue

        overlap = {c["id"] for c in pos_ctl} & {c["id"] for c in neg_ctl}
        if overlap:
            results.append(
                ResidueCheck(
                    family, site_id, "-", 0, [], None, Outcome.FAIL,
                    f"protein(s) listed as both positive and negative control: "
                    f"{sorted(overlap)}",
                    kind="CONTROL_DISJOINT",
                )
            )

        independent = [c for c in pos_ctl if c["id"] != anchor]
        if pos_ctl and not independent:
            results.append(
                ResidueCheck(
                    family, site_id, "-", 0, [], None, Outcome.FAIL,
                    "the only positive control is the anchor itself, which is "
                    "tautological; name a different protein that has the site",
                    kind="CONTROL_INDEPENDENT",
                )
            )
        elif pos_ctl:
            results.append(
                ResidueCheck(
                    family, site_id, "-", 0, [], None, Outcome.PASS,
                    f"{len(pos_ctl)} positive ({len(independent)} independent of the "
                    f"anchor) and {len(neg_ctl)} negative controls, disjoint",
                    kind="CONTROL_INDEPENDENT",
                )
            )

        for control, is_positive in [(c, True) for c in pos_ctl] + [
            (c, False) for c in neg_ctl
        ]:
            incoherent = _control_claim_problem(control, is_positive)
            if incoherent:
                results.append(
                    ResidueCheck(
                        family, site_id, control.get("id", "?"),
                        control.get("control_position") or 0, sorted(expected), None,
                        Outcome.FAIL, incoherent, kind="CONTROL_CLAIM",
                    )
                )
            elif control.get("site_residues"):
                results.append(
                    _check_control_site_residues(
                        family, site_id, control, is_positive, per_position, cache
                    )
                )
            elif control.get("site_absent"):
                continue  # judged against the alignment in check_control_coverage
            else:
                results.append(
                    _check_control_residue(
                        family, site_id, control, is_positive, expected, cache
                    )
                )
    return results


def _control_claim_problem(control: dict, is_positive: bool) -> str | None:
    """Why a control's statement about the site cannot be read, or None.

    >>> _control_claim_problem({"site_absent": True}, True)
    'a positive control cannot assert that the region is absent; it is a claim that the protein HAS the site'
    >>> _control_claim_problem({"site_absent": True, "control_position": 3}, False)
    'states both that the region is absent and where the site is; drop one'
    >>> _control_claim_problem({"control_position": 3, "control_residue": "C"}, True) is None
    True
    """
    absent = bool(control.get("site_absent"))
    located = control.get("control_position") is not None or bool(
        control.get("site_residues")
    )
    if absent and is_positive:
        return (
            "a positive control cannot assert that the region is absent; it is a claim "
            "that the protein HAS the site"
        )
    if absent and located:
        return "states both that the region is absent and where the site is; drop one"
    return None


def _check_control_site_residues(
    family: str,
    site_id: str,
    control: dict,
    is_positive: bool,
    per_position: dict[int, list[str]],
    cache: SequenceCache,
) -> ResidueCheck:
    """Check a control that reports the site position by position.

    Every entry is resolved against the control's own sequence and judged against the
    expected residues of the anchor position it names -- not against the site's pooled
    set, which is what the one-position shorthand is reduced to.
    """
    kind = "positive" if is_positive else "negative"
    accession = control["id"]
    entries = control["site_residues"]
    reported = [e.get("anchor_position") for e in entries]
    stray = [p for p in reported if p not in per_position]
    if stray:
        return ResidueCheck(
            family, site_id, accession, stray[0], [], None, Outcome.FAIL,
            f"reports anchor position {stray[0]}, which is not one of the site's "
            f"positions {sorted(per_position)}",
            kind="CONTROL_SITE_RESIDUES",
        )
    incomplete = next(
        (e for e in entries
         if e.get("position") is None or e.get("control_residue") is None),
        None,
    )
    if incomplete is not None:
        return ResidueCheck(
            family, site_id, accession, incomplete.get("position") or 0, [], None,
            Outcome.FAIL,
            f"has a site_residues entry for anchor position "
            f"{incomplete['anchor_position']} without both a position and a "
            "control_residue",
            kind="CONTROL_SITE_RESIDUES",
        )
    try:
        sequence = cache.get(accession)
    except InactiveEntryError as exc:
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.FAIL,
            f"{kind} control {exc.describe()}; replace or drop this control",
            kind="CONTROL_SITE_RESIDUES",
        )

    carried: list[int] = []
    missing: list[int] = []
    for entry in entries:
        anchor_position = entry["anchor_position"]
        position, claimed = entry["position"], entry["control_residue"]
        observed = _residue_at(sequence, position)
        if observed != claimed:
            found = observed or f"no residue (length {len(sequence)})"
            return ResidueCheck(
                family, site_id, accession, position, per_position[anchor_position],
                observed, Outcome.FAIL,
                f"reports {claimed} at its own position {position} for anchor position "
                f"{anchor_position}, but the sequence has {found}",
                kind="CONTROL_SITE_RESIDUES",
            )
        accepted = per_position[anchor_position]
        (carried if observed in accepted else missing).append(anchor_position)

    covered = (
        f"all {len(per_position)} of the site's positions"
        if len(set(reported)) == len(per_position)
        else f"{len(set(reported))} of the site's {len(per_position)} positions"
    )
    if is_positive and missing:
        return ResidueCheck(
            family, site_id, accession, 0, per_position[missing[0]], None, Outcome.FAIL,
            f"carries a residue the site does not accept at position {missing[0]}, so it "
            f"does not have the site; a positive control must have every position of it "
            f"(reports {covered})",
            kind="CONTROL_SITE_RESIDUES",
        )
    if not is_positive and not missing:
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.FAIL,
            f"carries the site at every position it reports ({covered}), so it cannot "
            "serve as a negative control",
            kind="CONTROL_SITE_RESIDUES",
        )
    if is_positive:
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.PASS,
            f"carries the site at {covered}", kind="CONTROL_SITE_RESIDUES",
        )
    return ResidueCheck(
        family, site_id, accession, 0, [], None, Outcome.PASS,
        f"carries a residue the site does not accept at position {missing[0]}, which is "
        f"enough to lack the site (reports {covered})",
        kind="CONTROL_SITE_RESIDUES",
    )


def check_control_coverage(review: dict, cache: SequenceCache) -> list[ResidueCheck]:
    """Judge ``site_absent``, and read the site positions a control does not declare.

    Two jobs that both need the alignment with the anchor:

    ``CONTROL_SITE_ABSENT``
        A negative control may say the region carrying the site is not in the protein.
        The alignment must then place none of the site's positions in it. One that does
        carry the site contradicts the claim (FAIL). One whose region is there with
        other residues lacks the site, but not for the stated reason, so it is reported
        for restating (UNRESOLVED) rather than failed.

    ``CONTROL_SITE_COVERAGE``
        A positive control asserts the protein has the whole site, and 542 controls in
        this repo declare one position of a site that has more. The undeclared
        positions are read off the alignment and reported -- PASS when they agree,
        UNRESOLVED when one disagrees or cannot be placed. **Never FAIL**: a derived
        reading rests on one alignment, which is exactly the evidence this module
        refuses to condemn a curated claim on. A curator who checks it promotes it to a
        ``site_residues`` entry, which is then checked for real.

        Negative controls get no coverage line: losing any one required residue loses a
        conjunctive site, so the positions they do not report cannot change the verdict.
    """
    from ai_gene_review.validation.residue_correspondence import align_pair

    family = review.get("family_id", "?")
    default_anchor = (review.get("reference_protein") or {}).get("id")
    results: list[ResidueCheck] = []

    for site in review.get("residue_sites") or []:
        site_id = site.get("site_id", "?")
        anchor = (site.get("anchor") or {}).get("id") or default_anchor
        residues = [r for r in (site.get("residues") or []) if r.get("position")]
        if not anchor or not residues:
            continue
        for control, is_positive in [(c, True) for c in site.get("positive_controls") or []] + [
            (c, False) for c in site.get("negative_controls") or []
        ]:
            accession = control.get("id")
            if not accession or accession == anchor:
                continue
            if _control_claim_problem(control, is_positive):
                # check_controls has already failed the claim as unreadable; judging
                # it here too would put a second, contradictory line beside that one.
                continue
            absent = bool(control.get("site_absent"))
            declared = {
                e.get("anchor_position") for e in control.get("site_residues") or []
            }
            states_nothing = control.get("control_position") is None and not declared
            if not absent and (
                # Losing one required residue loses a conjunctive site, so the
                # positions a negative control leaves out cannot change its verdict.
                not is_positive
                # The declared position is the whole site, or all of it is declared:
                # check_controls has already resolved every position.
                or len(residues) == 1
                or declared >= {r["position"] for r in residues}
                # Nothing to extend: check_controls reports it as unchecked, and the
                # fix is to declare a position rather than to derive one.
                or states_nothing
            ):
                continue
            kind = "CONTROL_SITE_ABSENT" if absent else "CONTROL_SITE_COVERAGE"
            try:
                anchor_sequence = cache.get(anchor)
            except InactiveEntryError as exc:
                results.append(
                    ResidueCheck(
                        family, site_id, accession, 0, [], None, Outcome.FAIL,
                        f"the site's anchor {exc.describe()}; choose a live anchor protein",
                        kind=kind,
                    )
                )
                continue
            try:
                pair = align_pair(anchor_sequence, cache.get(accession))
            except InactiveEntryError as exc:
                results.append(
                    ResidueCheck(
                        family, site_id, accession, 0, [], None, Outcome.FAIL,
                        f"control {exc.describe()}; replace or drop this control",
                        kind=kind,
                    )
                )
                continue
            sequence = cache.get(accession)
            readings = [
                (r["position"], r["expected"], pair.position_of(r["position"]))
                for r in residues
                if r["position"] not in declared
            ]
            if absent:
                results.append(
                    _judge_absent_region(family, site_id, accession, readings, sequence)
                )
            else:
                results.append(
                    _report_coverage(family, site_id, accession, readings, sequence)
                )
    return results


def _judge_absent_region(
    family: str,
    site_id: str,
    accession: str,
    readings: list[tuple[int, list[str], int | None]],
    sequence: str,
) -> ResidueCheck:
    """Decide whether the alignment supports "this protein has no such region"."""
    placed = [
        (anchor_position, expected, position, sequence[position - 1])
        for anchor_position, expected, position in readings
        if position is not None
    ]
    kind = "CONTROL_SITE_ABSENT"
    if not placed:
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.PASS,
            "the alignment with the anchor places none of the site's positions in this "
            "protein, as the claim says",
            kind=kind,
        )
    carried = [p for p in placed if p[3] in p[1]]
    where = ", ".join(f"{residue}{position} at anchor {anchor_position}"
                      for anchor_position, _, position, residue in placed)
    if carried:
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.FAIL,
            f"declares the region absent, but the alignment carries {where}, which the "
            "site accepts -- this protein has the site",
            kind=kind,
        )
    return ResidueCheck(
        family, site_id, accession, 0, [], None, Outcome.UNRESOLVED,
        f"declares the region absent, but the region is there ({where}) with residues "
        "the site does not accept; the protein lacks the site for a different reason, "
        "so state the positions instead",
        kind=kind,
    )


def _report_coverage(
    family: str,
    site_id: str,
    accession: str,
    readings: list[tuple[int, list[str], int | None]],
    sequence: str,
) -> ResidueCheck:
    """Report what the alignment reads at the site positions a control did not declare."""
    kind = "CONTROL_SITE_COVERAGE"
    unplaced = [anchor_position for anchor_position, _, position in readings
                if position is None]
    read = [(anchor_position, expected, position, sequence[position - 1])
            for anchor_position, expected, position in readings if position is not None]
    unexpected = [r for r in read if r[3] not in r[1]]
    shown = ", ".join(f"{residue}{position} at anchor position {anchor_position}"
                      for anchor_position, _, position, residue in read)
    if unexpected:
        detail = ", ".join(
            f"anchor position {anchor_position} reads {residue}{position}, which the "
            f"site does not accept ({'/'.join(expected)})"
            for anchor_position, expected, position, residue in unexpected
        )
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.UNRESOLVED,
            f"this positive control was checked at the position it declares, but the "
            f"alignment reads the rest of the site differently: {detail}. One alignment "
            "cannot settle it; check the position and declare it in site_residues",
            kind=kind,
        )
    if unplaced:
        return ResidueCheck(
            family, site_id, accession, 0, [], None, Outcome.UNRESOLVED,
            f"the alignment cannot place the site's position(s) "
            f"{', '.join(str(p) for p in unplaced)} in this protein"
            + (f", and reads {shown}" if shown else "")
            + "; a positive control claims the whole site, so declare the rest in "
            "site_residues",
            kind=kind,
        )
    return ResidueCheck(
        family, site_id, accession, 0, [], None, Outcome.PASS,
        f"beyond the position it declares, the alignment reads {shown}, which the site "
        "accepts",
        kind=kind,
    )


def check_control_correspondence(
    review: dict, cache: SequenceCache
) -> list[ResidueCheck]:
    """Check that each control's declared position is really the site.

    :func:`check_controls` resolves what residue a control carries at the position it
    declares; it cannot tell whether that position *is* the site. A control that cites
    the wrong position is the mislabelled control in a subtler form: it reports on some
    other part of the protein, and a negative control that happens to carry a different
    residue there then looks like evidence of loss.

    The failure has a signature in this repo. Of the 215 controls on ``REQUIRED`` sites,
    49 do not align to the site they control, and 13 of those simply repeat one of the
    anchor's own position numbers -- all five negative controls of
    ``PTHR24173#fem1_cdegron_pocket_aspartates`` are "residue 126", which is the anchor's
    number for one of its two aspartates. Those five are ASB1 (S), ASB13 (M), ANKRD16
    (H), ANKRD24 (G) and ANKRD33 (Q): five unrelated proteins at FEM1C's own 126, each
    passing the residue check for free because anything that is not Asp "lacks the site".
    The site's *positive* controls are sound by contrast, at 126, 131 and 133 as the site
    description's per-protein numbers require, so the copying is specific to the negative
    ones.

    **This check does not currently catch any of those five.** Only Q9Y576 was ever
    failed, and at a window identity of 0.43 the alignment cannot vouch for the
    disagreement, so since ``MIN_WINDOW_IDENTITY`` rose to 0.5 it reads UNRESOLVED like
    the other four. That is the right answer from the alignment alone -- the kelch
    control at the same 0.43 was a false positive -- but it means the pattern above is
    recorded here as a lead for a curator and is not something the shipped check will
    report. Read the UNRESOLVED lines for a site whose controls all name one number.

    A control is compared with the site's anchor by pairwise alignment, and the outcome
    follows :mod:`residue_correspondence`: PASS when the declared position is where one
    of the site's positions lands, FAIL when it is credibly somewhere else by more than a
    short gap explains, and UNRESOLVED on either of two counts: the alignment cannot place
    the site in this protein at all -- a real situation for a short C-terminal motif or a
    SOCS box, not a curation error -- or it places it somewhere else but the window around
    the anchor residue is too poorly aligned to vouch for that (``MIN_WINDOW_IDENTITY``).
    The second is the commoner one, and it is why the five controls named below read
    UNRESOLVED rather than FAIL.

    Both forms a control can use are checked, and ``site_residues`` is checked the more
    precisely of the two: each entry names the anchor position it answers for, so it is
    placed against *that* position, while the ``control_position`` shorthand names none
    and is placed against whichever of the site's positions lands nearest. Leaving the
    declared form out would have put the slot that CLAUDE.md and the schema tell
    curators to prefer outside this check -- and a negative control is where that costs
    most, since a wrong position supplies a residue the site does not accept for free,
    while a positive control is only caught when the wrong position happens to hold a
    different residue.

    Controls that declare no position are left to :func:`check_controls`, which reports
    them as unchecked, and a control that *is* the anchor is left to its tautology check.
    A control whose claim is incoherent in itself -- ``site_absent`` beside a declared
    position, say -- is left there too, so that it is reported once rather than twice;
    an entry naming a position the site does not define is likewise reported by
    :func:`_check_control_site_residues` alone, since there is no site position here to
    place it against.
    """
    family = review.get("family_id", "?")
    default_anchor = (review.get("reference_protein") or {}).get("id")
    results: list[ResidueCheck] = []

    for site in review.get("residue_sites") or []:
        site_id = site.get("site_id", "?")
        anchor = (site.get("anchor") or {}).get("id") or default_anchor
        positions = [
            r["position"] for r in (site.get("residues") or []) if r.get("position")
        ]
        if not anchor or not positions:
            continue
        controls = [(c, True) for c in (site.get("positive_controls") or [])] + [
            (c, False) for c in (site.get("negative_controls") or [])
        ]
        for control, is_positive in controls:
            states_position = (
                control.get("control_position") is not None
                or bool(control.get("site_residues"))
            )
            if not states_position or control.get("id") in {None, anchor}:
                continue
            if _control_claim_problem(control, is_positive):
                continue
            results.extend(
                _check_one_control_correspondence(
                    family, site_id, anchor, positions, control, cache
                )
            )
    return results


def control_baseline_key(check: ResidueCheck) -> tuple[str, str]:
    """The baseline key of one control-correspondence result.

    ``(<family_id>#<site_id>, <accession>:<declared position>)``.

    >>> control_baseline_key(ResidueCheck("PANTHER:PTHR1", "s", "UniProtKB:P1", 126,
    ...                                   [], None, Outcome.FAIL, "", "X"))
    ('PANTHER:PTHR1#s', 'UniProtKB:P1:126')
    """
    return f"{check.family}#{check.site_id}", f"{check.accession}:{check.position}"


@lru_cache(maxsize=4)
def load_control_baseline(path: Path | None = None) -> dict[str, set[str]]:
    """Read the control baseline: site key -> the controls listed under it.

    Cached because every family review asks for it; the result is read-only, so
    callers must not mutate it (``write_control_baseline`` builds a fresh mapping).

    >>> load_control_baseline(Path("/nonexistent.yaml"))
    {}
    """
    path = CONTROL_BASELINE_PATH if path is None else path
    if not path.exists():
        return {}
    data = yaml.load(path.read_text(), Loader=_YAML_LOADER) or {}
    return {str(k): set(v or []) for k, v in (data.get("entries") or {}).items()}


def apply_control_baseline(
    results: Iterable[ResidueCheck], baseline: Mapping[str, set[str]]
) -> list[ResidueCheck]:
    """Downgrade the control failures the baseline lists to UNRESOLVED.

    The check is new, and three controls in the corpus still fail it. Each needs a
    curator to decide what the control should say, so they are listed rather than
    rewritten to whatever one pairwise alignment suggests -- deciding a residue from a
    single alignment is the error this whole check exists to catch. Listing them keeps
    them visible and lets a newly written control fail.
    """
    out: list[ResidueCheck] = []
    for check in results:
        site, control = control_baseline_key(check)
        if (
            check.kind == "CONTROL_CORRESPONDENCE"
            and check.outcome is Outcome.FAIL
            and control in baseline.get(site, set())
        ):
            check = replace(
                check,
                outcome=Outcome.UNRESOLVED,
                message=(
                    f"{check.message} [listed in {CONTROL_BASELINE_PATH}: a known "
                    "pre-existing control awaiting a curator]"
                ),
            )
        out.append(check)
    return out


def write_control_baseline(
    entries: Mapping[str, set[str]], path: Path | None = None
) -> None:
    """Write the control baseline back, keeping only non-empty sites."""
    path = CONTROL_BASELINE_PATH if path is None else path
    header = (
        "# Residue-site controls whose declared position a pairwise alignment with the\n"
        "# site's anchor places somewhere else, as of the commit that introduced\n"
        "# check_control_correspondence. Such a control reports on another part of the\n"
        "# protein, so what it appears to show about the site is not evidence.\n"
        "#\n"
        "# Keyed by <family_id>#<site_id>, then <accession>:<declared position>.\n"
        "# Listed controls are reported UNRESOLVED; any other such control is a FAIL.\n"
        "# Only a disagreement the alignment can vouch for is a failure at all, so this\n"
        "# list holds the three that survive that test, not every disagreement.\n"
        "# Each needs a curator to decide what the control should say, which is why they\n"
        "# are listed rather than renumbered to whatever one alignment suggests.\n"
        "# This file only ever shrinks:\n"
        "#   just residue-control-baseline --prune-control-baseline\n"
    )
    body = yaml.safe_dump(
        {"entries": {k: sorted(entries[k]) for k in sorted(entries) if entries[k]}},
        sort_keys=False,
        width=100,
    )
    path.write_text(header + body)


def _check_one_control_correspondence(
    family: str,
    site_id: str,
    anchor: str,
    positions: list[int],
    control: dict,
    cache: SequenceCache,
) -> list[ResidueCheck]:
    """Place one control's declared position(s) against the site's own positions.

    A control written with ``site_residues`` states which anchor position each of its
    positions answers for, so each entry is placed against *that* position; the
    ``control_position`` shorthand names no anchor position, so it is placed against
    whichever of the site's positions lands nearest.
    """
    from ai_gene_review.validation.residue_correspondence import align_pair

    accession = control["id"]
    declared_entries = control.get("site_residues") or []
    entries = [
        (e.get("anchor_position"), e.get("position"))
        for e in declared_entries
        if e.get("anchor_position") in positions and e.get("position") is not None
    ]
    declared_only = control.get("control_position")
    try:
        anchor_sequence = cache.get(anchor)
    except InactiveEntryError as exc:
        return [
            ResidueCheck(
                family, site_id, accession, declared_only or 0, [], None, Outcome.FAIL,
                f"the site's anchor {exc.describe()}; choose a live anchor protein",
                kind="CONTROL_CORRESPONDENCE",
            )
        ]
    try:
        pair = align_pair(anchor_sequence, cache.get(accession))
    except InactiveEntryError as exc:
        return [
            ResidueCheck(
                family, site_id, accession, declared_only or 0, [], None, Outcome.FAIL,
                f"control {exc.describe()}; replace or drop this control",
                kind="CONTROL_CORRESPONDENCE",
            )
        ]
    if entries:
        return [
            _place_declared_position(
                family, site_id, anchor, accession, pair, declared, {anchor_position}
            )
            for anchor_position, declared in entries
        ]
    if declared_only is None:
        if declared_entries:
            # Every entry named a position the site does not define, or left its own
            # position out; _check_control_site_residues reports that, and there is
            # nothing here to place.
            return []
        raise ValueError(
            f"{accession} states no position for {family}#{site_id}; "
            "check_control_correspondence must not be given such a control"
        )
    return [
        _place_declared_position(
            family, site_id, anchor, accession, pair, declared_only, set(positions)
        )
    ]


def _place_declared_position(
    family: str,
    site_id: str,
    anchor: str,
    accession: str,
    pair: "PairAlignment",
    declared: int,
    candidates: set[int],
) -> ResidueCheck:
    """Judge one declared position against where ``candidates`` align.

    ``candidates`` is the single anchor position a ``site_residues`` entry names, or
    every position of the site for the ``control_position`` shorthand, which cannot
    say which one it means.
    """
    kind = "CONTROL_CORRESPONDENCE"
    placed = {p: q for p in sorted(candidates) if (q := pair.position_of(p)) is not None}
    if not placed:
        listed = ", ".join(str(p) for p in sorted(candidates))
        return ResidueCheck(
            family, site_id, accession, declared, [], None, Outcome.UNRESOLVED,
            f"the alignment with anchor {anchor} does not place "
            f"{'position' if len(candidates) == 1 else 'any of positions'} {listed} in "
            f"this protein, so its declared position {declared} cannot be confirmed to "
            "be the site",
            kind=kind,
        )
    if declared in placed.values():
        matched = next(p for p, q in placed.items() if q == declared)
        return ResidueCheck(
            family, site_id, accession, declared, [], None, Outcome.PASS,
            f"position {declared} is where anchor position {matched} aligns", kind=kind,
        )
    nearest = min(placed, key=lambda p: abs(placed[p] - declared))
    where = (
        f"anchor position {nearest} aligns to position {placed[nearest]}, not the "
        f"declared {declared}"
    )
    if not pair.confident(nearest):
        return ResidueCheck(
            family, site_id, accession, declared, [], None, Outcome.UNRESOLVED,
            f"{where}, but the local alignment is not credible, so it does not settle "
            "which position is the site",
            kind=kind,
        )
    if pair.explains_as_indel(declared, placed[nearest]):
        return ResidueCheck(
            family, site_id, accession, declared, [], None, Outcome.UNRESOLVED,
            f"{where}; a short gap placed differently explains a discrepancy this small, "
            "so it does not settle which position is the site",
            kind=kind,
        )
    return ResidueCheck(
        family, site_id, accession, declared, [], None, Outcome.FAIL,
        f"{where} -- this control reports on another part of the protein", kind=kind,
    )


def _check_control_residue(  # noqa: PLR0911 - one branch per distinguishable outcome
    family: str,
    site_id: str,
    control: dict,
    is_positive: bool,
    expected: set[str],
    cache: SequenceCache,
) -> ResidueCheck:
    """Resolve one control's declared residue and check it behaves as claimed."""
    kind = "positive" if is_positive else "negative"
    acc = control["id"]
    pos = control.get("control_position")
    claimed = control.get("control_residue")
    if pos is None or claimed is None:
        return ResidueCheck(
            family, site_id, acc, 0, sorted(expected), None, Outcome.UNRESOLVED,
            f"{kind} control declares no position/residue, so its assertion is unchecked",
            kind="CONTROL_RESIDUE",
        )
    try:
        seq = cache.get(acc)
    except InactiveEntryError as exc:
        return ResidueCheck(
            family, site_id, acc, pos, sorted(expected), None, Outcome.FAIL,
            f"{kind} control {exc.describe()}; replace or drop this control",
            kind="CONTROL_RESIDUE",
        )
    observed = _residue_at(seq, pos)
    if observed is None:
        return ResidueCheck(
            family, site_id, acc, pos, sorted(expected), None, Outcome.FAIL,
            f"{kind} control position {pos} is beyond the end of the sequence",
            kind="CONTROL_RESIDUE",
        )
    if observed != claimed:
        return ResidueCheck(
            family, site_id, acc, pos, sorted(expected), observed, Outcome.FAIL,
            f"{kind} control claims {claimed} at {pos} but the sequence has {observed}",
            kind="CONTROL_RESIDUE",
        )
    if not expected:
        # A motif-only site declares no per-residue expectations, so *membership*
        # cannot be decided. The residue identity above is self-contained and has
        # already been checked, so only this half is undecidable -- guarding earlier
        # would let a control declare a residue the sequence does not have.
        return ResidueCheck(
            family, site_id, acc, pos, [], observed, Outcome.UNRESOLVED,
            f"{kind} control states {observed} at {pos} as claimed, but the site "
            "declares a motif rather than individual expected residues, so whether "
            "that counts as having the site cannot be decided",
            kind="CONTROL_RESIDUE",
        )
    carries = observed in expected
    if is_positive and not carries:
        return ResidueCheck(
            family, site_id, acc, pos, sorted(expected), observed, Outcome.FAIL,
            f"positive control has {observed} at {pos}, which is not one of the "
            f"site's expected residues {sorted(expected)} -- it does not have the site",
            kind="CONTROL_RESIDUE",
        )
    if not is_positive and carries:
        return ResidueCheck(
            family, site_id, acc, pos, sorted(expected), observed, Outcome.FAIL,
            f"negative control has {observed} at {pos}, which IS an expected residue "
            f"-- it has the site and cannot serve as a negative control",
            kind="CONTROL_RESIDUE",
        )
    return ResidueCheck(
        family, site_id, acc, pos, sorted(expected), observed, Outcome.PASS,
        f"{kind} control has {observed} at {pos}, as expected for a {kind} control",
        kind="CONTROL_RESIDUE",
    )


def validate_family_review(
    path: Path,
    cache_dir: Path,
    panther_dir: Path = Path("interpro/panther"),
    tree_cache_dir: Path = Path(".cache/panther_trees"),
    release_db: Path | None = None,
) -> list[ResidueCheck]:
    """Run all residue checks for one family review file.

    ``release_db`` is the PANTHER release database the clade-node check reads (default
    ``.cache/panther_release/PANTHER<release>.sqlite``); without it that check is
    UNRESOLVED.

    >>> from pathlib import Path
    >>> results = validate_family_review(
    ...     Path("interpro/panther/PTHR11022/PTHR11022-review.yaml"),
    ...     Path(".cache/uniprot_seq"),
    ... )   # doctest: +SKIP
    >>> all(r.outcome.value == "PASS" for r in results)   # doctest: +SKIP
    True
    """
    from ai_gene_review.etl.panther_trees import load_family
    from ai_gene_review.validation.module_validator import load_paint_index

    review = yaml.load(path.read_text(), Loader=_YAML_LOADER)
    cache = SequenceCache(cache_dir)
    paint_index = load_paint_index(panther_dir)
    labels, members, gaps, alternates = panther_artifacts(panther_dir)
    previous = previous_release(panther_dir)
    release = open_release(release_db)
    family = str(review.get("family_id", "")).removeprefix("PANTHER:")
    clade_tree = release.tree(family) if release is not None else None
    return apply_control_baseline(
        check_anchor_residues(review, cache)
        + check_controls(review, cache)
        + check_control_correspondence(review, cache)
        + check_control_coverage(review, cache)
        + check_node_assessments(review, paint_index)
        + check_node_tree_evidence(review)
        + check_proposed_actions(review, lambda fam: load_family(fam, tree_cache_dir))
        + check_term_assessment_site_refs(review)
        + check_panther_ids(review, labels, members, gaps, alternates, previous)
        + check_clade_nodes(
            review, clade_tree, release.locate_node if release is not None else None,
            paint_index,
        ),
        load_control_baseline(),
    )


@functools.cache
def open_release(db_path: Path | None = None) -> "PantherRelease | None":
    """The PANTHER release database, opened once per path, or None when not fetched.

    >>> open_release(Path("/nonexistent/release.sqlite")) is None
    True
    """
    from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

    path = db_path or DEFAULT_DB
    return PantherRelease(path) if path.exists() else None


class ControlScan(NamedTuple):
    """What a control-correspondence pass over some family reviews found.

    ``failures`` is keyed as the baseline is, so the two compare directly; ``sites``
    is every site the pass looked at, so pruning can leave untouched families alone.
    """

    failures: dict[str, set[str]]
    sites: set[str]


def control_failures(paths: Iterable[Path], cache_dir: Path) -> ControlScan:
    """Scan ``paths`` for control-correspondence failures, before any baseline."""
    cache = SequenceCache(cache_dir)
    failures: dict[str, set[str]] = {}
    sites: set[str] = set()
    for path in paths:
        review = yaml.load(path.read_text(), Loader=_YAML_LOADER) or {}
        family = review.get("family_id")
        sites |= {
            f"{family}#{site.get('site_id')}"
            for site in review.get("residue_sites") or []
        }
        for check in check_control_correspondence(review, cache):
            if check.outcome is Outcome.FAIL:
                site_key, control = control_baseline_key(check)
                failures.setdefault(site_key, set()).add(control)
    return ControlScan(failures, sites)


def prune_control_baseline(paths: Iterable[Path], cache_dir: Path) -> int:
    """Drop baseline entries whose control now places correctly; never add one.

    Only the sites covered by ``paths`` are pruned, so running the validator over one
    family cannot silently drop another family's entries. Returns how many were removed.
    """
    baseline = {k: set(v) for k, v in load_control_baseline().items()}
    still_failing, scanned = control_failures(paths, cache_dir)
    removed = 0
    for site in list(baseline):
        if site not in scanned:
            continue
        keep = baseline[site] & still_failing.get(site, set())
        removed += len(baseline[site] - keep)
        baseline[site] = keep
    if removed:
        write_control_baseline(baseline)
        load_control_baseline.cache_clear()  # a later read must see the new file
        print(f"Pruned {removed} control(s) from {CONTROL_BASELINE_PATH}")
    return removed


def summarize(results: Iterable[ResidueCheck]) -> dict[str, int]:
    """Count outcomes by kind.

    >>> summarize([])
    {'PASS': 0, 'FAIL': 0, 'UNRESOLVED': 0}
    """
    counts = {o.value: 0 for o in Outcome}
    for r in results:
        counts[r.outcome.value] += 1
    return counts


def main(argv: list[str] | None = None) -> int:
    """Validate every family review under interpro/panther. Returns a process exit code."""
    import argparse
    import sys

    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "paths", nargs="*", type=Path,
        help="Family review YAML files; defaults to all under interpro/panther.",
    )
    parser.add_argument(
        "--cache-dir", type=Path, default=Path(".cache/uniprot_seq"),
        help="Where UniProt sequences are cached.",
    )
    parser.add_argument(
        "--tree-cache-dir", type=Path, default=Path(".cache/panther_trees"),
        help="Where PANTHER family trees (for proposed_action checks) are cached.",
    )
    parser.add_argument(
        "--prune-control-baseline", action="store_true",
        help=f"Drop {CONTROL_BASELINE_PATH} entries whose control now places correctly "
             "(never adds one), then report as usual. Only the sites of the scanned "
             "files are pruned.",
    )
    parser.add_argument(
        "--baseline", type=Path, default=CLADE_NODE_BASELINE,
        help="Shrink-only baseline of known wrong clade nodes.",
    )
    parser.add_argument(
        "--prune-baseline", action="store_true",
        help="Drop baseline entries whose clade node now passes (only for families "
        "checked in this run against an available release tree).",
    )
    parser.add_argument(
        "--release-db", type=Path, default=None,
        help="PANTHER release database for the clade-node check "
        "(default .cache/panther_release/PANTHER<release>.sqlite).",
    )
    args = parser.parse_args(argv)

    paths = args.paths or sorted(Path("interpro/panther").glob("PTHR*/PTHR*-review.yaml"))
    if not paths:
        print("No family review files found.")
        return 0

    # One batched download for every sequence the checks below will read, so a
    # cold cache costs a few requests rather than one per protein (#9517).
    SequenceCache(args.cache_dir).prefetch(
        acc
        for path in paths
        for acc in residue_site_accessions(
            yaml.load(path.read_text(), Loader=_YAML_LOADER) or {}
        )
    )

    if args.prune_control_baseline:
        prune_control_baseline(paths, args.cache_dir)

    all_results: list[ResidueCheck] = []
    for path in paths:
        results = validate_family_review(
            path, args.cache_dir, tree_cache_dir=args.tree_cache_dir,
            release_db=args.release_db,
        )
        all_results.extend(results)
        for r in results:
            if r.outcome is Outcome.PASS:
                continue
            if r.kind == "CLADE_NODE" and r.message.startswith(RELEASE_UNAVAILABLE):
                continue  # one summary line below instead of one per subfamily
            print(r, file=sys.stderr)

    counts = summarize(all_results)
    print(
        f"residue-site validation over {len(paths)} family review(s): "
        f"{counts['PASS']} pass, {counts['FAIL']} fail, {counts['UNRESOLVED']} unresolved"
    )
    unchecked = [
        r for r in all_results
        if r.kind == "NODE_PROPOSED_ACTION" and r.outcome is Outcome.UNRESOLVED
    ]
    if unchecked:
        print(
            f"WARNING: {len(unchecked)} proposed PAINT action(s) were not checked against "
            "the PANTHER tree (tree unavailable or single-child chain); see UNRESOLVED "
            "NODE_PROPOSED_ACTION lines above."
        )
    baseline = load_clade_node_baseline(args.baseline)
    blocking = blocking_failures(all_results, baseline)
    baselined = [
        r for r in all_results
        if r.outcome is Outcome.FAIL and r.kind == "CLADE_NODE" and baseline_key(r) in baseline
    ]
    if baselined:
        print(
            f"WARNING: {len(baselined)} CLADE_NODE failure(s) are listed in "
            f"{args.baseline} and do not fail this run; see FAIL lines above."
        )
    no_release = [
        r for r in all_results
        if r.kind == "CLADE_NODE" and r.message.startswith(RELEASE_UNAVAILABLE)
    ]
    if no_release:
        print(
            f"WARNING: {len(no_release)} subfamily clade node(s) were not checked because "
            "the PANTHER release tree is unavailable (run `just fetch-panther-release`)."
        )
    other_unchecked = [
        r for r in all_results
        if r.kind == "CLADE_NODE" and r.outcome is Outcome.UNRESOLVED and r not in no_release
    ]
    if other_unchecked:
        print(
            f"WARNING: {len(other_unchecked)} subfamily clade node(s) could not be checked "
            "(subfamily absent from the release or split, or PAINT and the release tree "
            "disagree on the node's family); see UNRESOLVED CLADE_NODE lines "
            "above."
        )
    # A baseline entry is stale only when its subfamily was actually checked against the
    # tree (PASS or FAIL, never UNRESOLVED) and that exact entry no longer fails.
    checked = {
        (r.family, r.site_id) for r in all_results
        if r.kind == "CLADE_NODE" and r.outcome is not Outcome.UNRESOLVED
    }
    failing = {
        baseline_key(r) for r in all_results
        if r.kind == "CLADE_NODE" and r.outcome is Outcome.FAIL
    }
    stale = {k for k in baseline if (k[0], k[1]) in checked and k not in failing}
    if stale and args.prune_baseline:
        write_clade_node_baseline(baseline - stale, args.baseline)
        print(f"Pruned {len(stale)} entr(y/ies) from {args.baseline}.")
    elif stale:
        print(
            f"WARNING: {len(stale)} baseline entr(y/ies) in {args.baseline} now pass; "
            "shrink the file with --prune-baseline."
        )
    if blocking:
        print(f"{len(blocking)} blocking failure(s).")
    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main())
