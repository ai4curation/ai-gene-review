"""Build local PANTHER family/subfamily artifacts used by module validation.

PANTHER family (``PTHR12345``) and subfamily (``PTHR12345:SF7``) ids are cited
throughout module and gene-review YAML, but unlike GO they have no OBO ontology
to validate against: InterPro's API indexes only families (it returns ``204`` for
every ``:SF`` accession), and PANTHER itself exposes no term-lookup service. Such
ids were therefore entirely unchecked -- a real accession carrying an invented
label, or a label describing a completely different protein, passed validation
silently.

This module converts two upstream PANTHER files into small local artifacts that
slot into the existing validation stack:

``PANTHER<REL>_HMM_classifications`` -> ``interpro/panther/panther.obo``
    Every family and subfamily as an OBO term (``PANTHER:PTHR12345``,
    ``PANTHER:PTHR12345:SF7``), with each subfamily ``is_a`` its family. OAK
    reads this via the ``simpleobo:`` adapter, so wiring it into
    ``conf/oak_config.yaml`` gives both ``module_validator`` and the external
    ``linkml-term-validator`` existence checking, label checking, and
    family/subfamily hierarchy with no bespoke resolver code.

``PANTHER<REL>_<organism>`` sequence classifications -> ``panther-members-<REL>.tsv``
    A pruned ``UniProt accession -> PTHR family:SF`` index covering the
    accessions actually cited in the repository. This is what catches a *wrong
    grounding* as opposed to a wrong label: a family descriptor whose declared
    family provably does not contain the very protein it names as its
    representative member.

``panther.obo`` is committed. The member index is a build artifact in the
git-ignored ``.cache/panther/`` (see ``MEMBER_INDEX_RELPATH``): every module PR
used to edit one committed copy, so concurrent PRs conflicted on it. It is built
incrementally by ``just refresh-panther-members`` (run automatically by the
validate-modules and validate-families recipes) from the release-pinned
classification files, which are cached alongside it, so a warm cache needs no
network. Regenerate with ``just build-panther-obo`` /
``just refresh-panther-members --rebuild`` after a PANTHER release bump.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import (
    Callable,
    Dict,
    Final,
    Iterable,
    Iterator,
    List,
    Literal,
    Mapping,
    NamedTuple,
    Optional,
    Set,
    Tuple,
)

import requests
import yaml

from ai_gene_review import uniprot_http

PANTHER_RELEASE = "19.0"


def hmm_url(release: str = PANTHER_RELEASE) -> str:
    """URL of one release's HMM classification file (family and subfamily names).

    >>> hmm_url("20.0").rsplit("/", 2)[1:]
    ['20.0', 'PANTHER20.0_HMM_classifications']
    """
    return f"https://data.pantherdb.org/ftp/hmm_classifications/{release}/PANTHER{release}_HMM_classifications"


def seq_base(release: str = PANTHER_RELEASE) -> str:
    """Folder holding one release's per-organism sequence classification files."""
    return (
        f"https://data.pantherdb.org/ftp/sequence_classifications/{release}/"
        "PANTHER_Sequence_Classification_files"
    )


# Release-pinned paths, not current_release/: the file names embed the release,
# so current_release/ would 404 (or silently change) when PANTHER moves on.
HMM_URL = hmm_url()
SEQ_BASE = seq_base()

# PAINT is published apart from the library, as dated snapshots under each release
# (paint/<release>/<date>/). Pin one: paint/current/ changes without notice, and
# would move to the next release before PANTHER_RELEASE does. Bump both together.
PAINT_SNAPSHOT = "2026-08-28"
PAINT_ROOT = "https://data.pantherdb.org/ftp/downloads/paint"
PAINT_BASE = f"{PAINT_ROOT}/{PANTHER_RELEASE}/{PAINT_SNAPSHOT}"


# The release being left during a PANTHER switch, or None outside one. The bump PR sets
# it; the last remap PR clears it (docs/panther_node_anchoring_plan.md, Phase 2). While
# it is set, validators report an id, label or membership that was right in this
# release, but changed in PANTHER_RELEASE, as unresolved rather than as a failure, so
# remaps can land in batches instead of one PR.
PANTHER_PREVIOUS_RELEASE: Optional[str] = None


def paint_cache_dir(cache_root: Path) -> Path:
    """Folder under ``cache_root`` for files from the pinned PAINT snapshot.

    Keyed by release and snapshot, so a bump downloads afresh instead of reusing
    files fetched from an earlier snapshot.

    >>> paint_cache_dir(Path("c")).name == f"paint-{PANTHER_RELEASE}-{PAINT_SNAPSHOT}"
    True
    """
    return Path(cache_root) / f"paint-{PANTHER_RELEASE}-{PAINT_SNAPSHOT}"

FAMILY_RE = re.compile(r"^PTHR\d+$")
SUBFAMILY_RE = re.compile(r"^(PTHR\d+):(SF\d+)$")
UNIPROT_IN_LONG_ID_RE = re.compile(r"UniProtKB=(\w+)")

# Sequence-classification column indices (0-based). The file is headerless.
_SEQ_COL_LONG_ID = 0
_SEQ_COL_FAMILY_SF = 3


@dataclass(frozen=True)
class PantherEntry:
    """A PANTHER family or subfamily with its official name.

    Attributes:
        accession: Bare accession, e.g. ``PTHR13337`` or ``PTHR13337:SF6``.
        name: The official PANTHER name for that accession.
    """

    accession: str
    name: str

    @property
    def is_subfamily(self) -> bool:
        """True when this entry is a subfamily rather than a family.

        >>> PantherEntry("PTHR13337:SF6", "x").is_subfamily
        True
        >>> PantherEntry("PTHR13337", "x").is_subfamily
        False
        """
        return ":" in self.accession

    @property
    def family(self) -> str:
        """The family accession this entry belongs to (itself, if a family).

        >>> PantherEntry("PTHR13337:SF6", "x").family
        'PTHR13337'
        >>> PantherEntry("PTHR13337", "x").family
        'PTHR13337'
        """
        return self.accession.split(":", 1)[0]


def parse_hmm_classifications(lines: Iterable[str]) -> List[PantherEntry]:
    """Parse ``PANTHER<REL>_HMM_classifications`` into entries.

    The file is a headerless TSV whose first two columns are the accession and
    its name; later columns hold GO/pathway annotations that we ignore. Lines
    that are blank or whose accession is not a PANTHER family/subfamily id are
    skipped.

    >>> rows = [
    ...     "PTHR13337\\tSUCCINATE DEHYDROGENASE\\tmf#GO:1",
    ...     "PTHR13337:SF6\\tSDHD, MITOCHONDRIAL\\t",
    ...     "",
    ...     "NOTAFAMILY\\tignored",
    ... ]
    >>> [ (e.accession, e.name) for e in parse_hmm_classifications(rows) ]
    [('PTHR13337', 'SUCCINATE DEHYDROGENASE'), ('PTHR13337:SF6', 'SDHD, MITOCHONDRIAL')]
    """
    entries: List[PantherEntry] = []
    for line in lines:
        line = line.rstrip("\n").rstrip("\r")
        if not line:
            continue
        columns = line.split("\t")
        if len(columns) < 2:
            continue
        accession, name = columns[0].strip(), columns[1].strip()
        if not name:
            continue
        if not (FAMILY_RE.match(accession) or SUBFAMILY_RE.match(accession)):
            continue
        entries.append(PantherEntry(accession=accession, name=name))
    return entries


def render_obo(entries: Iterable[PantherEntry], release: str = PANTHER_RELEASE) -> Iterator[str]:
    """Render PANTHER entries as OBO stanzas, families first then subfamilies.

    Output is sorted so regeneration produces a stable diff. Each subfamily gets
    an ``is_a`` link to its family, which lets validators check that a declared
    subfamily really sits under a declared family.

    >>> entries = [PantherEntry("PTHR1:SF2", "SUB"), PantherEntry("PTHR1", "FAM")]
    >>> print("\\n".join(render_obo(entries, release="19.0")))
    format-version: 1.2
    ontology: panther
    data-version: 19.0
    <BLANKLINE>
    [Term]
    id: PANTHER:PTHR1
    name: FAM
    <BLANKLINE>
    [Term]
    id: PANTHER:PTHR1:SF2
    name: SUB
    is_a: PANTHER:PTHR1
    """
    yield "format-version: 1.2"
    yield "ontology: panther"
    yield f"data-version: {release}"

    families = sorted(
        (e for e in entries if not e.is_subfamily), key=lambda e: e.accession
    )
    subfamilies = sorted(
        (e for e in entries if e.is_subfamily), key=_subfamily_sort_key
    )
    for entry in families:
        yield ""
        yield "[Term]"
        yield f"id: PANTHER:{entry.accession}"
        yield f"name: {escape_obo_value(entry.name)}"
    for entry in subfamilies:
        yield ""
        yield "[Term]"
        yield f"id: PANTHER:{entry.accession}"
        yield f"name: {escape_obo_value(entry.name)}"
        yield f"is_a: PANTHER:{entry.family}"


def escape_obo_value(value: str) -> str:
    r"""Escape OBO tag-value special characters in a name.

    PANTHER 19.0 contains no ``!`` or ``{`` in any name, so this is currently a
    no-op -- but an unescaped ``!`` starts an OBO trailing comment, which would
    silently truncate a name and turn a *correct* label into a reported
    mismatch. Cheap insurance against a future release.

    >>> escape_obo_value("PLAIN NAME")
    'PLAIN NAME'
    >>> escape_obo_value("A ! B")
    'A \\! B'
    >>> escape_obo_value("X {y}")
    'X \\{y}'
    """
    out = value.replace("\\", "\\\\")
    for char in ("!", "{"):
        out = out.replace(char, "\\" + char)
    return out


def _subfamily_sort_key(entry: PantherEntry) -> Tuple[str, int]:
    """Sort subfamilies by family then numeric SF index (SF2 before SF10)."""
    match = SUBFAMILY_RE.match(entry.accession)
    assert match is not None  # only called for subfamilies
    return (match.group(1), int(match.group(2)[2:]))


def write_panther_obo(
    entries: Iterable[PantherEntry],
    out_path: Path,
    release: str = PANTHER_RELEASE,
) -> Path:
    """Write the PANTHER OBO artifact, returning the path written."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(render_obo(entries, release=release)) + "\n")
    return out_path


def fetch_hmm_classifications(
    cache_dir: Path, force_download: bool = False, url: str = HMM_URL
) -> Path:
    """Download the HMM classification file into ``cache_dir`` (cached)."""
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / url.rsplit("/", 1)[-1]
    if dest.exists() and not force_download:
        return dest
    response = requests.get(url, timeout=300)
    response.raise_for_status()
    dest.write_bytes(response.content)
    return dest


def parse_sequence_classification(lines: Iterable[str]) -> Dict[str, str]:
    """Map UniProt accession -> ``PTHR family:SF`` from a sequence classification.

    The long id column encodes the accession as ``...|UniProtKB=P12345``; entries
    without a UniProt accession or without a family assignment are skipped.

    >>> rows = [
    ...     "HUMAN|HGNC=10683|UniProtKB=O14521\\tO14521\\tSDHD\\tPTHR13337:SF6\\tSDH",
    ...     "HUMAN|HGNC=1|Gene=xyz\\t\\tXYZ\\tPTHR1:SF1\\tX",
    ... ]
    >>> parse_sequence_classification(rows)
    {'O14521': 'PTHR13337:SF6'}
    """
    index: Dict[str, str] = {}
    for line in lines:
        columns = line.rstrip("\n").rstrip("\r").split("\t")
        if len(columns) <= _SEQ_COL_FAMILY_SF:
            continue
        match = UNIPROT_IN_LONG_ID_RE.search(columns[_SEQ_COL_LONG_ID])
        if not match:
            continue
        family_sf = columns[_SEQ_COL_FAMILY_SF].strip()
        if not (FAMILY_RE.match(family_sf) or SUBFAMILY_RE.match(family_sf)):
            continue
        index.setdefault(match.group(1), family_sf)
    return index


def sequence_classification_path(cache_dir: Path, organism: str, release: str) -> Path:
    """Where :func:`fetch_sequence_classification` caches one organism's file.

    >>> sequence_classification_path(Path("c"), "human", "19.0").name
    'PTHR19.0_human'
    """
    return Path(cache_dir) / f"PTHR{release}_{organism}"


def fetch_sequence_classification(
    organism: str,
    cache_dir: Path,
    force_download: bool = False,
    release: str = PANTHER_RELEASE,
) -> Optional[Path]:
    """Download one organism's sequence classification, or None if absent.

    PANTHER publishes these per organism under fixed slugs (``human``,
    ``e_coli``, ``pseudomonas``, ...). An unknown slug 404s, which is reported as
    ``None`` rather than raising so callers can sweep a candidate list. File names
    embed the release, so several releases can share one ``cache_dir``.
    """
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = sequence_classification_path(cache_dir, organism, release)
    if dest.exists() and not force_download:
        return dest
    response = requests.get(f"{seq_base(release)}/{dest.name}", timeout=300)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    dest.write_bytes(response.content)
    return dest


# Organism slugs covering the species curated in this repository. PANTHER
# publishes ~140 of these; fetching all of them to prune down to a few thousand
# accessions is wasteful, so the default set tracks the species actually present
# under genes/ and modules/. Extend with --organism when curating a new clade.
DEFAULT_ORGANISMS: Tuple[str, ...] = (
    "human",
    "mouse",
    "rat",
    "nematode_worm",
    "fruit_fly",
    "budding_yeast",
    "fission_yeast",
    "zebrafish",
    "arabidopsis",
    "black_cottonwood",
    "e_coli",
    "pseudomonas",
    "bacillus_subtilis",
    "salmonella",
    "mycobacterium",
    "dictyostelium",
    "candida",
    "chicken",
    "cow",
    "frog",
    "x_laevis",
)

MEMBER_INDEX_HEADER = [
    "uniprot_accession",
    "panther_family_sf",
    "uniprot_panther_family_sf",
]

# The member index is a derived build artifact, not committed source: every row
# can be rebuilt from PANTHER's release-pinned sequence classifications plus the
# UniProt fallback, and a single committed file that every module PR edited made
# concurrent PRs conflict. It lives in the git-ignored cache next to the
# downloaded classification files, and `just refresh-panther-members` (run by
# the validate-modules / validate-families recipes) builds it incrementally.
# The release is in the file name so that bumping PANTHER_RELEASE starts a fresh
# index instead of incrementally extending rows resolved against the old release.
MEMBER_INDEX_RELPATH = Path(".cache") / "panther" / f"panther-members-{PANTHER_RELEASE}.tsv"


def member_index_path(repo_root: Path) -> Path:
    """Where the PANTHER member index lives for a repository checkout.

    >>> member_index_path(Path("/repo")).as_posix()  # doctest: +ELLIPSIS
    '/repo/.cache/panther/panther-members-....tsv'
    """
    return Path(repo_root) / MEMBER_INDEX_RELPATH


# Two distinct markers, because the two states have different remedies and a
# shared marker silently conflates them. "unresolved" means both PANTHER's
# per-organism files and UniProt were consulted and neither has a family -- a
# permanent fact, nothing to do. "unchecked" means the UniProt fallback was
# skipped, so the status is simply unknown -- rerun without the flag. Using one
# marker for both lets a --no-uniprot-fallback refresh be read as "no family
# exists", which is a false claim in the tool's output rather than in the file.
UNRESOLVED_MARKER = "# unresolved:"
UNCHECKED_MARKER = "# unchecked:"


class MemberIndexGaps(NamedTuple):
    """Accessions a member index holds no family for, split by why."""

    absent: Set[str]
    """Both sources consulted; PANTHER has no family. Permanent."""

    unchecked: Set[str]
    """UniProt was not consulted, so the status is unknown. Rerun to resolve."""


# Outcomes of member_corroboration. A descriptor's members either reach the index
# (whether they agree with its family id is the member check's job), were never looked
# up (a refresh resolves it), were looked up and have no PANTHER family (permanent), or
# do not exist. Consumers branch on it ending in typing.assert_never, so mypy names any
# consumer that misses a new outcome.
MemberCorroboration = Literal["indexed", "not_looked_up", "no_family", "no_members"]
MEMBERS_INDEXED: Final = "indexed"
MEMBERS_NOT_LOOKED_UP: Final = "not_looked_up"
MEMBERS_NO_FAMILY: Final = "no_family"
MEMBERS_NONE: Final = "no_members"


def member_corroboration(
    accessions: Iterable[str], index: Mapping[str, str], gaps: MemberIndexGaps
) -> MemberCorroboration:
    """How far a descriptor's representative members can corroborate its family id.

    Label tools act on the answer. ``MEMBERS_NOT_LOOKED_UP`` (no member in the index,
    and some never looked up) leaves the id alone until the index is refreshed: no
    member can confirm or dispute it yet. ``MEMBERS_NO_FAMILY`` (every member looked
    up, none with a PANTHER family) carries the same risk -- a wrong id behind an
    official name -- but no refresh will ever change it, so skipping would leave the
    label wrong for good; tools relabel it and say so. ``MEMBERS_NONE`` has nothing to
    look up, and nothing could ever confirm the id either, so it is treated the same.

    >>> gaps = MemberIndexGaps(absent={"P3"}, unchecked={"P2"})
    >>> member_corroboration({"P1", "P2"}, {"P1": "PTHR1"}, gaps)
    'indexed'
    >>> member_corroboration({"P2"}, {}, gaps), member_corroboration({"P4"}, {}, gaps)
    ('not_looked_up', 'not_looked_up')
    >>> member_corroboration({"P3", "P4"}, {}, gaps)
    'not_looked_up'
    >>> member_corroboration({"P3"}, {}, gaps), member_corroboration(set(), {}, gaps)
    ('no_family', 'no_members')
    """
    accessions = set(accessions)
    if not accessions:
        return MEMBERS_NONE
    if any(accession in index for accession in accessions):
        return MEMBERS_INDEXED
    return MEMBERS_NOT_LOOKED_UP if accessions - gaps.absent else MEMBERS_NO_FAMILY


def render_member_index(
    index: Dict[str, str],
    unresolved: Optional[Set[str]] = None,
    consulted_uniprot: bool = True,
    alternates: Optional[Dict[str, str]] = None,
) -> Iterator[str]:
    """Render a member index as a sorted TSV.

    ``unresolved`` accessions are recorded as a trailing comment block. Without
    it the file holds only successes, so it cannot distinguish "asked PANTHER
    and UniProt, no family exists" from "never asked" -- and any resolution rate
    read off the artifact is over an unknown denominator.

    ``consulted_uniprot`` must say whether the UniProt fallback actually ran.
    Recording "not found in UniProt" when ``--no-uniprot-fallback`` skipped that
    lookup writes a false claim into the artifact, which is worse than
    the omission this block replaced: a reader can recover from silence, not
    from a confident wrong statement.

    >>> print("\\n".join(render_member_index({"P2": "PTHR2", "P1": "PTHR1:SF3"})))
    uniprot_accession	panther_family_sf	uniprot_panther_family_sf
    P1	PTHR1:SF3
    P2	PTHR2

    >>> for line in render_member_index({"P1": "PTHR1"}, {"P9"}):
    ...     print(line)
    uniprot_accession	panther_family_sf	uniprot_panther_family_sf
    P1	PTHR1
    <BLANKLINE>
    # Accessions cited in modules/ with no PANTHER family in PANTHER's
    # per-organism classifications or in UniProt's xref_panther:
    # unresolved: P9

    The footer carries no count: a count line changes whenever any PR adds or
    resolves an accession, so it would make every concurrent PR conflict on the
    same line. Consumers count the marker lines instead.

    With the fallback skipped, the block says only what was actually checked:

    >>> for line in render_member_index({"P1": "PTHR1"}, {"P9"}, False):
    ...     print(line)
    uniprot_accession	panther_family_sf	uniprot_panther_family_sf
    P1	PTHR1
    <BLANKLINE>
    # Accessions cited in modules/ with no PANTHER family in PANTHER's
    # per-organism classifications. UniProt was NOT consulted
    # (--no-uniprot-fallback), so these are unchecked rather than absent:
    # unchecked: P9

    The marker differs, not just the prose: a shared marker would let a
    consumer read a skipped lookup as a completed one.
    """
    yield "\t".join(MEMBER_INDEX_HEADER)
    alternates = alternates or {}
    for accession in sorted(index):
        alternate = alternates.get(accession)
        if alternate and alternate != index[accession]:
            yield f"{accession}\t{index[accession]}\t{alternate}"
        else:
            yield f"{accession}\t{index[accession]}"
    if unresolved:
        yield ""
        yield "# Accessions cited in modules/ with no PANTHER family in PANTHER's"
        if consulted_uniprot:
            yield "# per-organism classifications or in UniProt's xref_panther:"
            marker = UNRESOLVED_MARKER
        else:
            yield "# per-organism classifications. UniProt was NOT consulted"
            yield "# (--no-uniprot-fallback), so these are unchecked rather than absent:"
            marker = UNCHECKED_MARKER
        for accession in sorted(unresolved):
            yield f"{marker} {accession}"


def load_member_index_gaps(path: Path) -> MemberIndexGaps:
    """Load the accessions a member index holds no family for, split by why.

    The programmatic counterpart to the comment block. Returning one merged set
    would let a consumer read a skipped UniProt lookup as a completed one and
    report "no PANTHER family exists" about a protein nobody asked about --
    moving the false claim out of the artifact and into the tool's output, where
    it is harder to notice.

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = write_member_index({"P1": "PTHR1"}, d / "asked.tsv", {"P9"})
    >>> gaps = load_member_index_gaps(d / "asked.tsv")
    >>> sorted(gaps.absent), sorted(gaps.unchecked)
    (['P9'], [])

    >>> _ = write_member_index({"P1": "PTHR1"}, d / "skipped.tsv", {"P9"}, False)
    >>> gaps = load_member_index_gaps(d / "skipped.tsv")
    >>> sorted(gaps.absent), sorted(gaps.unchecked)
    ([], ['P9'])

    An accession that has a family row is not a gap, even if a stale marker for
    it remains (e.g. in a hand-edited or seeded index):

    >>> _ = (d / "merged.tsv").write_text(
    ...     "uniprot_accession\\tpanther_family_sf\\nP9\\tPTHR9\\n\\n# unresolved: P9\\n"
    ... )
    >>> load_member_index_gaps(d / "merged.tsv").absent
    set()
    """
    path = Path(path)
    if not path.exists():
        return MemberIndexGaps(set(), set())
    absent: Set[str] = set()
    unchecked: Set[str] = set()
    for line in path.read_text().splitlines():
        if line.startswith(UNRESOLVED_MARKER):
            absent.add(line[len(UNRESOLVED_MARKER) :].strip())
        elif line.startswith(UNCHECKED_MARKER):
            unchecked.add(line[len(UNCHECKED_MARKER) :].strip())
    # A stale gap marker for an accession that now has a row: the row wins.
    resolved = set(load_member_index(path))
    return MemberIndexGaps(absent - resolved, unchecked - resolved)


def write_member_index(
    index: Dict[str, str],
    out_path: Path,
    unresolved: Optional[Set[str]] = None,
    consulted_uniprot: bool = True,
    alternates: Optional[Dict[str, str]] = None,
) -> Path:
    """Write the pruned accession -> family index, returning the path written."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        "\n".join(render_member_index(index, unresolved, consulted_uniprot, alternates))
        + "\n"
    )
    return out_path


def panther_assignments_conflict(first: str, second: str) -> bool:
    """Whether two PANTHER assignments for one protein actually disagree.

    A bare family is compatible with any of its own subfamilies: one source simply
    reports less detail. Only different families, or different subfamilies of one
    family, are a disagreement worth recording.

    >>> panther_assignments_conflict("PTHR1:SF2", "PTHR1")
    False
    >>> panther_assignments_conflict("PTHR1:SF2", "PTHR1:SF2")
    False
    >>> panther_assignments_conflict("PTHR1:SF2", "PTHR1:SF3")
    True
    >>> panther_assignments_conflict("PTHR1:SF2", "PTHR9")
    True
    """
    if first == second:
        return False
    first_base, _, first_sf = first.partition(":")
    second_base, _, second_sf = second.partition(":")
    if first_base != second_base:
        return True
    return bool(first_sf and second_sf)


def load_member_index_alternates(path: Path) -> Dict[str, str]:
    """Load UniProt's family for accessions where it disagrees with PANTHER's files.

    The member index's primary family comes from PANTHER's release-pinned sequence
    classification files, falling back to UniProt's ``xref_panther`` only when the
    files do not cover a protein. For some proteins both sources answer and they
    disagree; neither is privileged, so the UniProt value is kept as a third column
    and membership checks accept either, reporting the disagreement instead of
    failing on it.

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = write_member_index({"P1": "PTHR1:SF1", "P2": "PTHR2"}, d / "m.tsv",
    ...                        alternates={"P1": "PTHR9:SF3", "P2": "PTHR2"})
    >>> load_member_index(d / "m.tsv")
    {'P1': 'PTHR1:SF1', 'P2': 'PTHR2'}
    >>> load_member_index_alternates(d / "m.tsv")
    {'P1': 'PTHR9:SF3'}
    """
    path = Path(path)
    if not path.exists():
        return {}
    alternates: Dict[str, str] = {}
    for line_number, line in enumerate(path.read_text().splitlines()):
        if line_number == 0 or not line.strip() or line.startswith("#"):
            continue
        columns = [c.strip() for c in line.split("\t")]
        if len(columns) >= 3 and columns[2] and columns[2] != columns[1]:
            alternates[columns[0]] = columns[2]
    return alternates


class MemberIndexConflict(ValueError):
    """An accession is assigned to two different PANTHER families in one index."""


def load_member_index(path: Path) -> Dict[str, str]:
    """Load a member index TSV written by :func:`write_member_index`.

    Returns an empty mapping when the artifact is absent, so validation degrades
    to "not checkable" rather than failing on a fresh checkout.

    Rows need not be sorted and an identical row may repeat; both are harmless.
    Two rows giving one accession different families are not (a hand-edited or
    concatenated index can contain them), so it raises rather than silently
    keeping whichever row came last.

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = (d / "m.tsv").write_text(
    ...     "uniprot_accession\\tpanther_family_sf\\nP2\\tPTHR2\\nP1\\tPTHR1\\nP2\\tPTHR2\\n"
    ... )
    >>> load_member_index(d / "m.tsv")
    {'P2': 'PTHR2', 'P1': 'PTHR1'}
    >>> _ = (d / "bad.tsv").write_text(
    ...     "uniprot_accession\\tpanther_family_sf\\nP1\\tPTHR1\\nP1\\tPTHR9\\n"
    ... )
    >>> try:
    ...     load_member_index(d / "bad.tsv")
    ... except MemberIndexConflict as err:
    ...     print(err)
    P1 is assigned to both PTHR1 and PTHR9 in bad.tsv; run `just refresh-panther-members --rebuild` to re-resolve it
    """
    path = Path(path)
    if not path.exists():
        return {}
    index: Dict[str, str] = {}
    for line_number, line in enumerate(path.read_text().splitlines()):
        if line_number == 0 or not line.strip() or line.startswith("#"):
            continue
        columns = [c.strip() for c in line.split("\t")]
        if len(columns) < 2 or not columns[1]:
            continue
        accession, family_sf = columns[0], columns[1]
        previous = index.get(accession)
        if previous is not None and previous != family_sf:
            raise MemberIndexConflict(
                f"{accession} is assigned to both {previous} and {family_sf} in "
                f"{path.name}; run `just refresh-panther-members --rebuild` to "
                "re-resolve it"
            )
        index[accession] = family_sf
    return index


def incremental_member_index(
    existing: Dict[str, str],
    accessions: Set[str],
    resolve: Callable[[Set[str]], Dict[str, str]],
    known_absent: Optional[Set[str]] = None,
) -> Dict[str, str]:
    """Extend ``existing`` with families for cited accessions it does not hold.

    The default refresh mode. Existing rows are kept as they are, so a refresh
    adds only the rows a PR actually needs and cannot rewrite rows that other
    open PRs depend on (a full rebuild of this shared file changed ~70 unrelated
    rows in one run). ``resolve`` is called once, with only the missing
    accessions, and not at all when nothing is missing, so a warm cache needs
    no network. ``known_absent`` accessions (both PANTHER and UniProt were
    already consulted and had no family) are not retried; a ``--rebuild``
    re-checks them.

    >>> calls = []
    >>> def fake(acc):
    ...     calls.append(sorted(acc))
    ...     return {a: "PTHR9" for a in acc if a != "P4"}
    >>> incremental_member_index({"P1": "PTHR1"}, {"P1", "P2", "P4"}, fake)
    {'P1': 'PTHR1', 'P2': 'PTHR9'}
    >>> calls
    [['P2', 'P4']]
    >>> incremental_member_index({"P1": "PTHR1"}, {"P1", "P4"}, fake, {"P4"})
    {'P1': 'PTHR1'}
    >>> len(calls)
    1
    """
    index = dict(existing)
    missing = set(accessions) - set(index) - set(known_absent or ())
    if missing:
        index.update(resolve(missing))
    return index


MEMBER_OVERRIDES_HEADER = ["uniprot_accession", "panther_family_sf", "reason"]


def load_member_overrides(path: Path) -> Dict[str, Tuple[str, str]]:
    r"""Load curated member-index overrides as ``accession -> (family_sf, reason)``.

    ``build_member_index`` deliberately prefers PANTHER's per-organism
    classifications over UniProt's ``xref_panther``. Where the two disagree and
    a curator has established which is right, a regeneration would silently
    revert a hand edit to the derived index. The overrides file is the durable,
    reviewable home for those decisions: one row per accession, each with the
    reason it is pinned, applied after every regeneration.

    A missing file means no overrides. Blank lines and ``#`` comments are
    ignored; every data row must carry a non-empty reason, because an override
    without provenance is indistinguishable from a stale value.

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = (d / "o.tsv").write_text(
    ...     "uniprot_accession\tpanther_family_sf\treason\n"
    ...     "# comment\n"
    ...     "P1\tPTHR1:SF2\tUniProt xref and family review agree\n"
    ... )
    >>> load_member_overrides(d / "o.tsv")
    {'P1': ('PTHR1:SF2', 'UniProt xref and family review agree')}
    >>> load_member_overrides(d / "absent.tsv")
    {}
    """
    path = Path(path)
    if not path.exists():
        return {}
    overrides: Dict[str, Tuple[str, str]] = {}
    override_lines: Dict[str, int] = {}
    for line_number, line in enumerate(path.read_text().splitlines(), start=1):
        if not line.strip() or line.startswith("#"):
            continue
        fields = [field.strip() for field in line.split("\t")]
        if fields == MEMBER_OVERRIDES_HEADER:
            continue
        if len(fields) != 3 or not all(fields):
            raise ValueError(
                f"{path}:{line_number}: expected accession, family, non-empty "
                f"reason (tab-separated), got {line!r}"
            )
        accession, family_sf, reason = fields
        if accession in overrides:
            first_line = override_lines[accession]
            raise ValueError(
                f"{path}:{line_number}: duplicate override for {accession!r}; "
                f"first defined on line {first_line}"
            )
        overrides[accession] = (family_sf, reason)
        override_lines[accession] = line_number
    return overrides


def apply_member_overrides(
    index: Dict[str, str],
    overrides: Dict[str, Tuple[str, str]],
    accessions: Set[str],
) -> Dict[str, str]:
    """Return ``index`` with curated overrides applied to the cited accessions.

    Overrides for accessions no longer cited are skipped, so the index stays
    pruned to what the repository actually uses.

    >>> apply_member_overrides(
    ...     {"P1": "PTHR9:SF9", "P2": "PTHR2"},
    ...     {"P1": ("PTHR1:SF2", "why"), "P3": ("PTHR3", "not cited")},
    ...     {"P1", "P2"},
    ... )
    {'P1': 'PTHR1:SF2', 'P2': 'PTHR2'}
    """
    merged = dict(index)
    for accession, (family_sf, _reason) in overrides.items():
        if accession in accessions:
            merged[accession] = family_sf
    return merged


def settle_member_alternates(
    alternates: Dict[str, str],
    index: Dict[str, str],
    overrides: Dict[str, Tuple[str, str]],
) -> Dict[str, str]:
    """Drop alternates that a curated override, or agreement, has settled.

    ``alternates`` holds UniProt's family where it disagrees with PANTHER's own
    classification; membership checks accept either. A curated override settles
    that disagreement in either direction. If it adopts UniProt's value there is
    no conflict left. If it adopts PANTHER's own placement, UniProt's value has
    been rejected, so it must stop passing membership checks as an alternate.

    >>> settle_member_alternates(
    ...     {"P1": "PTHR9:SF9", "P2": "PTHR9:SF9", "P3": "PTHR7:SF1"},
    ...     {"P1": "PTHR1:SF2", "P2": "PTHR9:SF9", "P3": "PTHR3:SF3"},
    ...     {"P1": ("PTHR1:SF2", "PANTHER tree placement adopted"),
    ...      "P2": ("PTHR9:SF9", "UniProt value adopted")},
    ... )
    {'P3': 'PTHR7:SF1'}
    """
    return {
        accession: family_sf
        for accession, family_sf in alternates.items()
        if accession not in overrides
        and (
            accession not in index
            or panther_assignments_conflict(index[accession], family_sf)
        )
    }


def build_member_index(
    accessions: Set[str],
    classification_paths: Iterable[Path],
) -> Dict[str, str]:
    """Build a pruned accession -> family index from organism classifications.

    Only ``accessions`` actually cited in the repository are retained, keeping
    the committed artifact small (a few thousand rows rather than the ~1.5M
    proteins PANTHER classifies).

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = (d / "org").write_text(
    ...     "HUMAN|UniProtKB=O14521\\tO14521\\tSDHD\\tPTHR13337:SF6\\tSDH\\n"
    ...     "HUMAN|UniProtKB=P99999\\tP99999\\tOTHER\\tPTHR1:SF1\\tX\\n"
    ... )
    >>> build_member_index({"O14521"}, [d / "org"])
    {'O14521': 'PTHR13337:SF6'}
    """
    index: Dict[str, str] = {}
    for path in classification_paths:
        path = Path(path)
        if not path.exists():
            continue
        for accession, family_sf in parse_sequence_classification(
            path.read_text(errors="replace").splitlines()
        ).items():
            if accession in accessions:
                index.setdefault(accession, family_sf)
    return index


# --------------------------------------------------------------------------- #
# PAINT slice integrity
# --------------------------------------------------------------------------- #

IBD_GAF_URL = f"{PAINT_BASE}/IBD.gaf"

# GAF columns (0-based) needed to key a node annotation.
_GAF_COL_OBJECT_ID = 1
_GAF_COL_QUALIFIER = 3
_GAF_COL_GO_ID = 4
_GAF_COL_EVIDENCE = 6

PaintRowKey = Tuple[str, str, str, bool]


def fetch_ibd_gaf(cache_dir: Path, force_download: bool = False) -> Path:
    """Download PANTHER's IBD.gaf into ``cache_dir`` (cached)."""
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / "IBD.gaf"
    if dest.exists() and not force_download:
        return dest
    response = requests.get(IBD_GAF_URL, timeout=600)
    response.raise_for_status()
    dest.write_bytes(response.content)
    return dest


def parse_ibd_row_keys(lines: Iterable[str]) -> Set[PaintRowKey]:
    """Extract ``(node, go_id, evidence, negated)`` keys from IBD.gaf lines.

    >>> row = "PANTHER\\tPTN1\\tPTN1\\tNOT\\tGO:1\\tGO_REF:0000033\\tIRD\\t"
    >>> sorted(parse_ibd_row_keys(["!header", row]))
    [('PTN1', 'GO:1', 'IRD', True)]
    """
    keys: Set[PaintRowKey] = set()
    for line in lines:
        if line.startswith("!"):
            continue
        columns = line.rstrip("\n").split("\t")
        if len(columns) <= _GAF_COL_EVIDENCE:
            continue
        keys.add(
            (
                columns[_GAF_COL_OBJECT_ID],
                columns[_GAF_COL_GO_ID],
                columns[_GAF_COL_EVIDENCE],
                columns[_GAF_COL_QUALIFIER].startswith("NOT"),
            )
        )
    return keys


def index_upstream_by_node(keys: Iterable[PaintRowKey]) -> Dict[str, Set[PaintRowKey]]:
    """Group upstream IBD row keys by their PTN node.

    >>> sorted(index_upstream_by_node([("PTN1", "GO:1", "IBD", False)]))
    ['PTN1']
    """
    by_node: Dict[str, Set[PaintRowKey]] = {}
    for key in keys:
        by_node.setdefault(key[0], set()).add(key)
    return by_node


def find_pruned_paint_rows(
    committed: Dict[PaintRowKey, List[str]],
    upstream: Set[PaintRowKey],
) -> Dict[str, Set[PaintRowKey]]:
    """Return upstream rows missing from slices that already carry their node.

    Checking only ``committed - upstream`` is not enough. The loss check
    (``validate_paint_ptns``) can only fire when the slice actually contains the
    ``IRD``/``IKR`` row, so a slice with its loss rows *removed* would defeat it
    while every remaining row still verifies as genuine. Since curation PRs
    commit the very slices their PTN claims are checked against, that omission is
    the more dangerous direction.

    Only nodes already present in a slice are checked -- slices are deliberately
    per-family subsets of PAINT, so absent nodes are not a defect.

    >>> committed = {("PTN1", "GO:1", "IBD", False): ["f.tsv"]}
    >>> upstream = {("PTN1", "GO:1", "IBD", False), ("PTN1", "GO:2", "IRD", True)}
    >>> find_pruned_paint_rows(committed, upstream)
    {'PTN1': {('PTN1', 'GO:2', 'IRD', True)}}
    >>> find_pruned_paint_rows(committed, {("PTN1", "GO:1", "IBD", False)})
    {}
    """
    by_node = index_upstream_by_node(upstream)
    present: Dict[str, Set[PaintRowKey]] = {}
    for key in committed:
        present.setdefault(key[0], set()).add(key)
    pruned: Dict[str, Set[PaintRowKey]] = {}
    for node, rows in present.items():
        missing = by_node.get(node, set()) - rows
        if missing:
            pruned[node] = missing
    return pruned


def load_committed_paint_rows(panther_dir: Path) -> Dict[PaintRowKey, List[str]]:
    """Index committed ``*-paint.tsv`` rows by key -> the files declaring them."""
    import csv

    rows: Dict[PaintRowKey, List[str]] = {}
    for tsv_path in sorted(Path(panther_dir).glob("PTHR*/PTHR*-paint.tsv")):
        with open(tsv_path, newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                node = row.get("node")
                if not node:
                    continue
                key = (
                    node,
                    str(row.get("go_id") or ""),
                    str(row.get("evidence") or ""),
                    str(row.get("negated") or "").lower() == "true",
                )
                rows.setdefault(key, []).append(str(tsv_path))
    return rows


# --------------------------------------------------------------------------- #
# Label repair
# --------------------------------------------------------------------------- #

# Matches both `id: PANTHER:PTHR1` and the list-item form `- id: PANTHER:PTHR1`
# (used by `family_terms`), capturing the indent and whether a dash is present.
_LABEL_ID_RE = re.compile(r"^(\s*)(- )?id:\s*(PANTHER:PTHR\d+(?::SF\d+)?)\s*$")
_LABEL_LINE_RE = re.compile(r"^(\s*)label:\s*(.*)$")
_PLAIN_SCALAR_SAFE = re.compile(r"^[A-Za-z0-9][^:#\n]*$")


def emit_yaml_scalar(value: str) -> str:
    """Render a YAML scalar, quoting only when a plain scalar would be unsafe.

    >>> emit_yaml_scalar("SUCCINATE DEHYDROGENASE")
    'SUCCINATE DEHYDROGENASE'
    >>> emit_yaml_scalar("SDHD: mitochondrial")
    '"SDHD: mitochondrial"'
    """
    if _PLAIN_SCALAR_SAFE.match(value) and not value.endswith(" "):
        return value
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


# Words carrying no discriminating signal when comparing two protein names.
_UNINFORMATIVE_NAME_WORDS = frozenset(
    {
        "protein", "family", "member", "subunit", "related", "domain",
        "containing", "putative", "like", "homolog", "type", "chain",
        "component", "and", "the", "not", "named", "mitochondrial",
        "chloroplastic", "isoform", "factor",
    }
)


def _name_tokens(text: str) -> Set[str]:
    return {
        token
        for token in re.split(r"[^a-z0-9]+", (text or "").lower())
        if token and len(token) > 2 and token not in _UNINFORMATIVE_NAME_WORDS
    }


def label_drift(old: str, new: str) -> str:
    """Classify how far an authored label sits from the official name.

    Returns ``"cosmetic"``, ``"partial"`` or ``"divergent"``. A *divergent*
    label -- one sharing no informative word with the official name -- is a
    signal that the **id** is wrong rather than the label: an id guessed at
    random is still a hallucination even when it happens to resolve, and
    silently rewriting its label to the official name is what would hide it.

    >>> label_drift("ALDO-KETO REDUCTASE", "ALDO/KETO REDUCTASE")
    'cosmetic'
    >>> label_drift("CYTOCHROME P450 FAMILY 7", "Cytochrome P450 monooxygenase")
    'cosmetic'
    >>> label_drift("XANTHINE DEHYDROGENASE OXIDASE",
    ...             "XANTHINE PHOSPHORIBOSYLTRANSFERASE")
    'partial'
    >>> label_drift("SUCCINATE DEHYDROGENASE CYTOCHROME B SMALL SUBUNIT",
    ...             "ACIDIC LEUCINE-RICH NUCLEAR PHOSPHOPROTEIN 32")
    'divergent'
    """
    old_tokens, new_tokens = _name_tokens(old), _name_tokens(new)
    if not old_tokens or not new_tokens:
        return "partial"
    shared = old_tokens & new_tokens
    if not shared:
        return "divergent"
    if len(shared) / min(len(old_tokens), len(new_tokens)) < 0.6:
        return "partial"
    return "cosmetic"


def is_placeholder_label(label: str, curie: str) -> bool:
    """True when a label is just the id repeated, bare or as a CURIE.

    The divergence guard exists to stop a label that *names a different protein*
    being overwritten, because that pattern means the id was guessed. A label
    that merely restates its own id makes no claim about any protein, so there
    is nothing to hide and filling it in is safe. Without this exception the
    guard misfires on the ``label: PTHR13190`` convention -- an id shares no
    words with its official name, so every placeholder reads as divergent.

    >>> is_placeholder_label("PTHR13190", "PANTHER:PTHR13190")
    True
    >>> is_placeholder_label("PANTHER:PTHR13190", "PANTHER:PTHR13190")
    True
    >>> is_placeholder_label("SUCCINATE DEHYDROGENASE", "PANTHER:PTHR13190")
    False
    """
    stripped = label.strip()
    return stripped == curie or stripped == curie.split(":", 1)[-1]


def load_obo_names(path: Path) -> Dict[str, str]:
    """Load ``CURIE -> name`` from an OBO file written by :func:`write_panther_obo`."""
    names: Dict[str, str] = {}
    current: Optional[str] = None
    for line in Path(path).read_text().splitlines():
        if line.startswith("id: "):
            current = line[4:].strip()
        elif line.startswith("name: ") and current:
            names[current] = line[6:].strip()
            current = None
    return names


_SUBFAMILY_COUNT_CACHE: Dict[Path, Dict[str, int]] = {}


def load_subfamily_counts(path: Path) -> Dict[str, int]:
    """Count subfamilies per family from the PANTHER OBO (cached).

    Used to judge how much a family-level grounding actually narrows things
    down: a family split into a hundred subfamilies says little about any one
    member beyond shared ancestry.
    """
    path = Path(path)
    if path in _SUBFAMILY_COUNT_CACHE:
        return _SUBFAMILY_COUNT_CACHE[path]
    counts: Dict[str, int] = {}
    if path.exists():
        for match in re.finditer(
            r"^id: PANTHER:(PTHR\d+):SF\d+$", path.read_text(), re.MULTILINE
        ):
            counts[match.group(1)] = counts.get(match.group(1), 0) + 1
    _SUBFAMILY_COUNT_CACHE[path] = counts
    return counts


# Why rewrite_panther_labels held a label back: the label names a different protein
# than the id's official name, or the id was renamed since the previous release.
DeferralReason = Literal["divergent", "renamed_in_switch"]


class DeferredLabel(NamedTuple):
    """A label :func:`rewrite_panther_labels` held back, and why."""

    curie: str
    old: str
    new: str
    # Consumers branch on it ending in typing.assert_never (cli.fix_panther_labels),
    # so mypy names any consumer that misses a new reason.
    reason: DeferralReason


def rewrite_panther_labels(
    text: str,
    names: Dict[str, str],
    skip_curies: Optional[Set[str]] = None,
    allow_divergent: bool = False,
    previous_names: Optional[Mapping[str, str]] = None,
) -> Tuple[str, List[Tuple[str, str, str]], List[DeferredLabel]]:
    """Rewrite PANTHER family/subfamily labels to their official PANTHER names.

    Returns ``(new_text, applied, deferred)``. Each applied change is a
    ``(curie, old_label, new_label)`` triple; each deferred one a
    :class:`DeferredLabel`, which also says why it was held back.

    Three categories are deliberately NOT rewritten:

    * ``skip_curies`` -- ids whose *grounding* is disputed. Rewriting their
      label would replace an honestly-wrong label with an authoritative one and
      hide the mis-grounding.
    * **divergent** drifts (see :func:`label_drift`), returned in ``deferred``
      unless ``allow_divergent``. When the authored label describes a different
      protein entirely, the likely error is the id, and normalising the label
      would manufacture consistency around a guessed identifier.
    * during a PANTHER switch (``previous_names``, the previous release's names), any
      label on an id whose name changed between the releases, returned in ``deferred``
      (reason ``renamed_in_switch``) even with ``allow_divergent``. The id may now name
      something else, so it is remapped from ``just panther-release-diff``, not
      relabelled; that holds a typo on such an id until the remap too.

    >>> names = {"PANTHER:PTHR1": "ALDO/KETO REDUCTASE"}
    >>> text = "  term:\\n    id: PANTHER:PTHR1\\n    label: ALDO-KETO REDUCTASE\\n"
    >>> new, applied, deferred = rewrite_panther_labels(text, names)
    >>> applied, deferred
    ([('PANTHER:PTHR1', 'ALDO-KETO REDUCTASE', 'ALDO/KETO REDUCTASE')], [])
    >>> print(new, end="")
      term:
        id: PANTHER:PTHR1
        label: ALDO/KETO REDUCTASE

    A divergent label is held back for review instead:

    >>> text = "  term:\\n    id: PANTHER:PTHR1\\n    label: SUCCINATE DEHYDROGENASE\\n"
    >>> new, applied, deferred = rewrite_panther_labels(text, names)
    >>> applied
    []
    >>> [(d.curie, d.old, d.reason) for d in deferred]
    [('PANTHER:PTHR1', 'SUCCINATE DEHYDROGENASE', 'divergent')]
    >>> new == text
    True

    During a switch, a label on an id the switch renamed is held back, whatever it says:

    >>> text = "  term:\\n    id: PANTHER:PTHR1\\n    label: ALDO-KETO REDUCTASE\\n"
    >>> previous = {"PANTHER:PTHR1": "ALDO KETO REDUCTASE"}
    >>> new, applied, deferred = rewrite_panther_labels(
    ...     text, names, allow_divergent=True, previous_names=previous)
    >>> applied, new == text, deferred[0].reason
    ([], True, 'renamed_in_switch')
    """
    skip = skip_curies or set()
    previous = previous_names or {}
    lines = text.splitlines(keepends=True)
    changes: List[Tuple[str, str, str]] = []
    deferred: List[DeferredLabel] = []
    for index, line in enumerate(lines):
        match = _LABEL_ID_RE.match(line.rstrip("\n"))
        if not match or index + 1 >= len(lines):
            continue
        indent, dash, curie = match.group(1), match.group(2), match.group(3)
        if curie in skip:
            continue
        official = names.get(curie)
        if official is None:
            continue
        # A list item's sibling keys are indented past the "- " marker.
        expected_indent = indent + ("  " if dash else "")
        label_match = _LABEL_LINE_RE.match(lines[index + 1].rstrip("\n"))
        if not label_match or label_match.group(1) != expected_indent:
            continue
        current = str(yaml.safe_load(f"v: {label_match.group(2)}")["v"])
        if current.strip() == official:
            continue
        if previous.get(curie, official) != official:
            deferred.append(DeferredLabel(curie, current, official, "renamed_in_switch"))
            continue
        if (
            not allow_divergent
            and not is_placeholder_label(current, curie)
            and label_drift(current, official) == "divergent"
        ):
            deferred.append(DeferredLabel(curie, current, official, "divergent"))
            continue
        lines[index + 1] = f"{expected_indent}label: {emit_yaml_scalar(official)}\n"
        changes.append((curie, current, official))
    return "".join(lines), changes, deferred


# --------------------------------------------------------------------------- #
# UniProt fallback for accessions PANTHER's per-organism files do not cover
# --------------------------------------------------------------------------- #

UNIPROT_ACCESSIONS_URL = "https://rest.uniprot.org/uniprotkb/accessions"
UNIPROT_BATCH_SIZE = 100
#: The one status that says the request itself is unusable rather than untimely.
HTTP_BAD_REQUEST = 400


def _best_panther_xref(cross_references: Iterable[dict]) -> Optional[str]:
    """Pick the most specific PANTHER id from a UniProt cross-reference list.

    UniProt lists both the family and the subfamily; the subfamily is preferred
    because it pins the protein more precisely, and callers only ever compare on
    the family part anyway.

    >>> _best_panther_xref([
    ...     {"database": "PANTHER", "id": "PTHR13337"},
    ...     {"database": "PANTHER", "id": "PTHR13337:SF6"},
    ...     {"database": "Pfam", "id": "PF01127"},
    ... ])
    'PTHR13337:SF6'
    >>> _best_panther_xref([{"database": "Pfam", "id": "PF01127"}]) is None
    True
    """
    ids = [
        xref["id"]
        for xref in cross_references
        if xref.get("database") == "PANTHER" and isinstance(xref.get("id"), str)
    ]
    subfamilies = [i for i in ids if SUBFAMILY_RE.match(i)]
    if subfamilies:
        return sorted(subfamilies)[0]
    families = [i for i in ids if FAMILY_RE.match(i)]
    return sorted(families)[0] if families else None


#: A UniProt chain (``-PRO_0000437526``) or isoform (``-2``) suffix on a cited id.
SEQUENCE_SUFFIX_RE = re.compile(r"-(?:PRO_\d+|\d+)$")


def parent_accession(cited: str) -> str:
    """Strip a chain or isoform suffix, giving the entry ``cited`` belongs to.

    Modules and family reviews legitimately cite UniProt *chain* ids for
    cleavage products (``P57764-PRO_0000437526`` is the gasdermin-D N-terminal
    fragment) and isoform ids for splice variants. Neither is a UniProtKB entry
    accession: ``/uniprotkb/accessions`` rejects the whole request with HTTP 400
    if one appears in it. They also carry no PANTHER cross-reference of their
    own, so the parent entry's family is the answer wanted, not a workaround.

    Stripping a trailing ``-<digits>`` is safe because a UniProtKB accession
    never contains a hyphen: both the six-character form (``P0AEK4``) and the
    ten-character form (``A0A0B4J2F0``) are alphanumeric throughout, so a
    hyphen can only start a suffix.

    >>> parent_accession("P57764-PRO_0000437526")
    'P57764'
    >>> parent_accession("Q9UJF2-2")
    'Q9UJF2'
    >>> parent_accession("P0AEK4")
    'P0AEK4'
    """
    return SEQUENCE_SUFFIX_RE.sub("", cited)


def _request_panther_xrefs(batch: List[str]) -> Dict[str, str]:
    """One ``/uniprotkb/accessions`` call: entry accession -> best PANTHER id."""
    query = urllib.parse.urlencode(
        {
            "accessions": ",".join(batch),
            "fields": "accession,xref_panther",
            "format": "json",
        }
    )
    # Retried with back-off on 429/5xx (#9517); a 400 or a final failure is
    # raised unchanged for _panther_xrefs_tolerating_bad_ids to classify.
    body, _ = uniprot_http.urlopen_read(
        f"{UNIPROT_ACCESSIONS_URL}?{query}", timeout=120
    )
    payload = json.loads(body)
    found: Dict[str, str] = {}
    for record in payload.get("results", []):
        accession = record.get("primaryAccession")
        best = _best_panther_xref(record.get("uniProtKBCrossReferences", []))
        if accession and best:
            found[accession] = best
    return found


def _panther_xrefs_tolerating_bad_ids(batch: List[str]) -> Dict[str, str]:
    """Query ``batch``, retrying one accession at a time if it is rejected.

    The endpoint fails the entire request when any id in it is unusable, so
    without this one bad accession would abort the index build and make
    ``validate-families`` report "membership not indexed yet" for every family
    in the corpus. External interface, hence the tolerance: an id UniProt will
    not answer for is left unresolved (and recorded as absent by the caller)
    rather than taking the build down with it.

    Only a 400 earns that tolerance. The caller writes each accession missing
    from the result under ``UNRESOLVED_MARKER``, which
    :func:`load_member_index_gaps` reads as ``absent`` -- both sources consulted,
    no family -- and :func:`incremental_member_index` then takes as settled and
    does not re-query without ``--rebuild``. A 400 means the id itself is
    unusable, so that record is true; a 429 or 5xx means "ask again later", and
    swallowing it would turn one throttled request into a sticky false absence
    for up to a whole batch. Those propagate, as ``URLError`` and timeouts
    already do, which also keeps a rate-limited batch from immediately firing a
    batch's worth of un-backed-off single requests.
    """
    try:
        return _request_panther_xrefs(batch)
    except urllib.error.HTTPError as err:
        if err.code != HTTP_BAD_REQUEST:
            raise
        if len(batch) == 1:
            return {}
    # Fall through only for a rejected batch of more than one: find out which
    # id the endpoint will not answer for, and keep the rest.
    found: Dict[str, str] = {}
    for accession in batch:
        try:
            found.update(_request_panther_xrefs([accession]))
        except urllib.error.HTTPError as err:
            if err.code != HTTP_BAD_REQUEST:
                raise
    return found


def fetch_panther_from_uniprot(accessions: Iterable[str]) -> Dict[str, str]:
    """Resolve accession -> PANTHER family/subfamily via the UniProt REST API.

    PANTHER's per-organism classification files cover only its ~140 reference
    proteomes, which leaves most curated bacterial accessions unresolvable. Those
    are exactly the entries the family-membership check would otherwise skip, so
    this fills the gap for any organism UniProt knows about.

    Chain and isoform ids are resolved through their parent entry (see
    :func:`parent_accession`) and returned under the id as cited, so the member
    index stays keyed by what the YAML actually says. Each parent is asked for
    once however many of its chains and isoforms are cited.
    """
    cited_by_parent: Dict[str, List[str]] = {}
    for cited in sorted(set(accessions)):
        cited_by_parent.setdefault(parent_accession(cited), []).append(cited)

    parents = sorted(cited_by_parent)
    resolved: Dict[str, str] = {}
    for start in range(0, len(parents), UNIPROT_BATCH_SIZE):
        batch = parents[start : start + UNIPROT_BATCH_SIZE]
        for parent, family_sf in _panther_xrefs_tolerating_bad_ids(batch).items():
            for cited in cited_by_parent.get(parent, ()):
                resolved[cited] = family_sf
    return resolved


# --------------------------------------------------------------------------- #
# Release drift: has PANTHER moved past the pinned release or PAINT snapshot?
# --------------------------------------------------------------------------- #

HMM_ROOT = "https://data.pantherdb.org/ftp/hmm_classifications"
# The PANTHER API host that serves PANTHER_RELEASE. Since PANTHER 20.0 (2026-12-15) the
# live host serves 20 and the archive host serves 19. Point this back at LIVE_API_ROOT
# when PANTHER_RELEASE is bumped to the live release.
LIVE_API_ROOT = "https://pantherdb.org/services/oai/pantherdb"
PANTHER_API_ROOT = "https://archive.pantherdb.org/services/oai/pantherdb"
# Smallest oai endpoint that reports the release an API host serves (as product.version).
API_VERSION_URL = f"{PANTHER_API_ROOT}/supportedannotdatasets"
LIVE_API_VERSION_URL = f"{LIVE_API_ROOT}/supportedannotdatasets"


def _release_key(release: str) -> Tuple[int, ...]:
    """Sort key for a release string.

    >>> _release_key("19.0") < _release_key("20.0") < _release_key("20.10")
    True
    """
    return tuple(int(part) for part in release.split("."))


def same_release(served: object, pinned: str) -> bool:
    """Whether a release reported by the PANTHER API is the pinned one.

    The API reports ``19`` where the FTP paths say ``19.0``.

    >>> same_release(19, "19.0"), same_release("19.0", "19.0"), same_release(20, "19.0")
    (True, True, False)
    """
    text = str(served)
    return _release_key(text if "." in text else f"{text}.0") == _release_key(pinned)


def newer_releases(listing_html: str, pinned: str) -> List[str]:
    """Release folders (``NN.N/``) in an FTP listing that are newer than ``pinned``.

    >>> newer_releases('<a href="18.0/"><a href="19.0/"><a href="20.0/"><a href="current/">', "19.0")
    ['20.0']
    """
    found = set(re.findall(r'href="(\d+\.\d+)/"', listing_html))
    return sorted((r for r in found if _release_key(r) > _release_key(pinned)), key=_release_key)


_SNAPSHOT_HREF = re.compile(r'href="(\d{4}-\d{2}-\d{2})/"')


def newer_snapshots(listing_html: str, pinned: str) -> List[str]:
    """Dated PAINT snapshot folders in an FTP listing that are newer than ``pinned``.

    >>> html = '<a href="2026-06-02/"><a href="2026-08-28/"><a href="2026-11-01/">'
    >>> newer_snapshots(html, "2026-08-28")
    ['2026-11-01']
    """
    return sorted(d for d in set(_SNAPSHOT_HREF.findall(listing_html)) if d > pinned)


def snapshot_present(listing_html: str, pinned: str) -> bool:
    """Whether an FTP listing still holds the ``pinned`` dated PAINT snapshot folder.

    >>> html = '<a href="2026-06-02/"><a href="2026-08-28/">'
    >>> snapshot_present(html, "2026-08-28"), snapshot_present(html, "2026-08-2")
    (True, False)
    """
    return pinned in _SNAPSHOT_HREF.findall(listing_html)


_IBD_HREF = re.compile(r'href="(IBD\.gaf(?:\.gz)?)"')


def ibd_file(listing_html: str) -> Optional[str]:
    """The PAINT node-annotation file (``IBD.gaf``, possibly gzipped) in a snapshot listing.

    A snapshot without one is an interim TreeGrafter-only release.

    >>> ibd_file('<a href="IBD.gaf">'), ibd_file('<a href="IBD.gaf.gz">')
    ('IBD.gaf', 'IBD.gaf.gz')
    >>> ibd_file('<a href="PAINT_TreeGrafter_Annotations_TOTAL.txt.gz"><a href="README">') is None
    True
    """
    match = _IBD_HREF.search(listing_html)
    return match.group(1) if match else None


def panther_release_drift(timeout: int = 60) -> Tuple[List[str], List[str]]:
    """Compare the pinned release and PAINT snapshot with what PANTHER serves now.

    Returns ``(stale, notices)``. ``stale`` lists ways the pinned data is no longer
    what PANTHER serves, which call for a bump: a newer PAINT snapshot, PAINT or the
    pinned API host (``PANTHER_API_ROOT``) on another release. ``notices`` lists newer library releases (family and
    subfamily classifications) that may not be in PAINT or the API yet, and the release
    the live API serves when the pin reads from the archive host. Needs the
    network; raises on an HTTP error rather than reporting "no drift".
    """

    def get(url: str) -> requests.Response:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response

    stale: List[str] = []
    notices: List[str] = []
    snapshots = get(f"{PAINT_ROOT}/{PANTHER_RELEASE}/").text
    if not snapshot_present(snapshots, PAINT_SNAPSHOT):
        stale.append(
            f"the pinned PAINT snapshot {PANTHER_RELEASE}/{PAINT_SNAPSHOT} is not on the FTP "
            "site; check PAINT_SNAPSHOT (bump it together with PANTHER_RELEASE)"
        )
    for snapshot in newer_snapshots(snapshots, PAINT_SNAPSHOT):
        stale.append(
            f"PAINT snapshot {PANTHER_RELEASE}/{snapshot} is newer than the pinned {PAINT_SNAPSHOT}"
        )
    for release in newer_releases(get(f"{PAINT_ROOT}/").text, PANTHER_RELEASE):
        dated = sorted(set(_SNAPSHOT_HREF.findall(get(f"{PAINT_ROOT}/{release}/").text)))
        if not dated:
            state = "no dated snapshot yet"
        else:
            ibd = ibd_file(get(f"{PAINT_ROOT}/{release}/{dated[-1]}/").text)
            state = (
                f"snapshot {dated[-1]} has {ibd}"
                if ibd
                else f"snapshot {dated[-1]} has no IBD.gaf, so it is interim"
            )
        stale.append(
            f"PAINT has a {release} folder, newer than the pinned {PANTHER_RELEASE} ({state})"
        )
    if f"Pthr_GO_{PANTHER_RELEASE}.tsv" not in get(f"{PAINT_ROOT}/current/").text:
        stale.append(f"paint/current/ no longer holds PANTHER {PANTHER_RELEASE} data")
    served = get(API_VERSION_URL).json()["search"]["product"]["version"]
    if not same_release(served, PANTHER_RELEASE):
        stale.append(
            f"the PANTHER API at {PANTHER_API_ROOT} serves release {served}, "
            f"not the pinned {PANTHER_RELEASE}"
        )
    if PANTHER_API_ROOT != LIVE_API_ROOT:
        live = get(LIVE_API_VERSION_URL).json()["search"]["product"]["version"]
        if not same_release(live, PANTHER_RELEASE):
            notices.append(
                f"the live PANTHER API serves release {live}; the pinned "
                f"{PANTHER_RELEASE} is read from {PANTHER_API_ROOT}"
            )
    for release in newer_releases(get(f"{HMM_ROOT}/").text, PANTHER_RELEASE):
        notices.append(
            f"PANTHER {release} family classifications are published; "
            "PAINT and the tree API may not serve it yet"
        )
    return stale, notices


# --------------------------------------------------------------------------- #
# Transition window: the previous release's names and memberships
# --------------------------------------------------------------------------- #


def panther_cache_dir(repo_root: Path) -> Path:
    """The git-ignored folder holding PANTHER downloads and the member index.

    >>> panther_cache_dir(Path("/repo")).as_posix()
    '/repo/.cache/panther'
    """
    return Path(repo_root) / MEMBER_INDEX_RELPATH.parent


def hmm_classifications_path(cache_dir: Path, release: str) -> Path:
    """Where :func:`fetch_hmm_classifications` caches one release's names file.

    >>> hmm_classifications_path(Path("c"), "19.0").name
    'PANTHER19.0_HMM_classifications'
    """
    return Path(cache_dir) / hmm_url(release).rsplit("/", 1)[-1]


def previous_release_names(cache_dir: Path, release: str) -> Dict[str, str]:
    r"""``PANTHER:<id> -> name`` for every family and subfamily in ``release``.

    Read from that release's HMM classification file (downloaded into ``cache_dir``
    once if absent). Keys and values match :func:`load_obo_names` on an OBO written by
    :func:`write_panther_obo`: names go through :func:`escape_obo_value`, as they do in
    the committed artifact, so the two can be compared directly.

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = hmm_classifications_path(d, "99.0").write_text("PTHR1:SF1\tA ! B\n")
    >>> previous_release_names(d, "99.0")
    {'PANTHER:PTHR1:SF1': 'A \\! B'}
    """
    path = fetch_hmm_classifications(cache_dir, url=hmm_url(release))
    entries = parse_hmm_classifications(path.read_text(errors="replace").splitlines())
    return {f"PANTHER:{entry.accession}": escape_obo_value(entry.name) for entry in entries}


def previous_release_members(
    cache_dir: Path,
    release: str,
    organisms: Iterable[str] = DEFAULT_ORGANISMS,
    cached_only: bool = False,
) -> Dict[str, str]:
    """UniProt accession -> ``PTHR family:SF`` in ``release``, for the given organisms.

    Not pruned to cited accessions: it backs a temporary allowance, and every
    accession a review cites must be answerable from it. For the default organisms
    that means about 305 MB of classification files on a cold cache and about 300,000
    accessions in memory (measured for 19.0), paid once per validation process during
    a switch.
    ``cached_only`` reads only files already in ``cache_dir`` and downloads nothing,
    so a validator never depends on the network.
    """
    index: Dict[str, str] = {}
    for organism in organisms:
        if cached_only:
            cached = sequence_classification_path(cache_dir, organism, release)
            path: Optional[Path] = cached if cached.exists() else None
        else:
            path = fetch_sequence_classification(organism, cache_dir, release=release)
        if path is None:
            continue
        for accession, family_sf in parse_sequence_classification(
            path.read_text(errors="replace").splitlines()
        ).items():
            index.setdefault(accession, family_sf)
    return index


# --------------------------------------------------------------------------- #
# Loaded artifacts: the current release's, and during a switch the previous one's
# --------------------------------------------------------------------------- #


class PantherArtifacts(NamedTuple):
    """The pinned release's PANTHER artifacts, as the validators use them."""

    # Read-only: the lru_cache in panther_artifacts hands every caller the same objects.
    names: Mapping[str, str]  # PANTHER:<id> -> official name, from panther.obo
    members: Mapping[str, str]  # UniProt accession -> PTHR family:SF, from the member index
    gaps: MemberIndexGaps
    alternates: Mapping[str, str]


def panther_artifacts(panther_dir: Path) -> PantherArtifacts:
    """Load ``panther.obo`` and the member index once per ``interpro/panther`` directory.

    ``panther_dir`` is ``<repo>/interpro/panther``. Cached per resolved directory,
    because ``panther.obo`` is 13.8 MB and validators call this once per file. The
    member index is a build artifact in ``<repo>/.cache/panther``; on a fresh checkout
    its loaders return empty mappings rather than raising, and ``gaps`` tells an
    accession PANTHER has no family for from one whose lookup was never done.
    """
    return _panther_artifacts_cached(Path(panther_dir).resolve())


@lru_cache(maxsize=None)
def _panther_artifacts_cached(panther_dir: Path) -> PantherArtifacts:
    members = member_index_path(panther_dir.parents[1])
    return PantherArtifacts(
        load_obo_names(panther_dir / "panther.obo"),
        load_member_index(members),
        load_member_index_gaps(members),
        load_member_index_alternates(members),
    )


class PreviousLabels(NamedTuple):
    """The names of the PANTHER release being left during a switch.

    ``labels`` maps ``PANTHER:<id>`` to that release's name, escaped as in the OBO. It
    is read-only: the cached copy is shared with :class:`PreviousRelease`.
    """

    release: str
    labels: Mapping[str, str]


class PreviousRelease(NamedTuple):
    """The PANTHER release being left during a switch (``PANTHER_PREVIOUS_RELEASE``).

    ``labels`` maps ``PANTHER:<id>`` to that release's name; ``members`` maps a UniProt
    accession to its ``PTHR family:SF`` there. While a switch is in progress, an id,
    label or membership that matches this release but not the current one is reported
    as UNRESOLVED (remap pending) instead of FAIL.
    """

    release: str
    labels: Mapping[str, str]  # read-only, shared with the cached PreviousLabels
    members: Mapping[str, str]  # read-only, shared through the lru_cache


def switch_release() -> Optional[str]:
    """The release being left during a PANTHER switch, or None outside one.

    >>> switch_release() == PANTHER_PREVIOUS_RELEASE  # None outside a switch
    True
    """
    if PANTHER_PREVIOUS_RELEASE is not None and PANTHER_PREVIOUS_RELEASE == PANTHER_RELEASE:
        raise ValueError(
            f"PANTHER_PREVIOUS_RELEASE equals PANTHER_RELEASE ({PANTHER_RELEASE}); "
            "set it to the release being left, or to None outside a switch"
        )
    return PANTHER_PREVIOUS_RELEASE


def load_previous_labels(repo_root: Path, release: str) -> Optional[PreviousLabels]:
    """Load ``release``'s names from the PANTHER cache, offline, or None if not cached.

    ``repo_root`` is the repository root (the cache is ``<repo>/.cache/panther``), not
    the ``interpro/panther`` directory that :func:`previous_release_labels` takes.
    Nothing is downloaded: ``just ensure-panther-members`` caches the names file while
    a switch is on. When it is absent this warns once and returns None, so checks run
    as they would without the switch allowance rather than depending on the network.
    Tools that must not run without the allowance check :func:`switch_release` too.
    """
    cache = panther_cache_dir(repo_root)
    if not hmm_classifications_path(cache, release).exists():
        print(
            f"warning: PANTHER {release} classifications are not cached in {cache}, so the "
            "switch allowance is off; run `just ensure-panther-members`",
            file=sys.stderr,
        )
        return None
    return PreviousLabels(release, previous_release_names(cache, release))


def load_previous_release(repo_root: Path, release: str) -> Optional[PreviousRelease]:
    """Load ``release``'s names and memberships from the PANTHER cache, offline.

    ``repo_root`` is the repository root, as for :func:`load_previous_labels`. The names
    come from :func:`load_previous_labels` (and are None with it). Organisms
    whose classification file is not cached are named in a warning and checked
    without the allowance.
    """
    return _with_members(repo_root, load_previous_labels(repo_root, release))


def _with_members(repo_root: Path, labels: Optional[PreviousLabels]) -> Optional[PreviousRelease]:
    if labels is None:
        return None
    cache = panther_cache_dir(repo_root)
    missing = [
        organism
        for organism in DEFAULT_ORGANISMS
        if not sequence_classification_path(cache, organism, labels.release).exists()
    ]
    if missing:
        print(
            f"warning: PANTHER {labels.release} classifications for {', '.join(missing)} are "
            f"not cached in {cache}, so memberships in those organisms are checked without "
            "the switch allowance; run `just ensure-panther-members`",
            file=sys.stderr,
        )
    members = previous_release_members(cache, labels.release, cached_only=True)
    return PreviousRelease(labels.release, labels.labels, members)


@lru_cache(maxsize=None)
def _previous_labels_cached(repo_root: Path, release: str) -> Optional[PreviousLabels]:
    return load_previous_labels(repo_root, release)


@lru_cache(maxsize=None)
def _previous_release_cached(repo_root: Path, release: str) -> Optional[PreviousRelease]:
    # Built on the labels cache, so a process that both validates and fixes labels
    # parses the names file once.
    return _with_members(repo_root, _previous_labels_cached(repo_root, release))


def previous_release_labels(panther_dir: Path) -> Optional[PreviousLabels]:
    """The previous release's names during a switch, or None.

    ``panther_dir`` is ``<repo>/interpro/panther``, as for :func:`panther_artifacts`.
    None outside a switch, and also when the names file is not cached; callers that
    must tell those apart check :func:`switch_release`. Reads only the names file, not
    the per-organism member map. Cached per resolved repository, shared with
    :func:`previous_release`.
    """
    release = switch_release()
    if release is None:
        return None
    return _previous_labels_cached(Path(panther_dir).resolve().parents[1], release)


def previous_release(panther_dir: Path) -> Optional[PreviousRelease]:
    """The previous release's names and memberships during a switch, or None.

    For the validators. Cached per resolved repository, so callers that spell the path
    differently share one load.
    """
    release = switch_release()
    if release is None:
        return None
    return _previous_release_cached(Path(panther_dir).resolve().parents[1], release)
