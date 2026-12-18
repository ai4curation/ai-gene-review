"""Pinned inputs for time-split benchmarks: GO release GAFs, GO release ontologies, UniProt.

Everything is read from a local cache (``.cache/benchmark`` by default) so a
benchmark can be rechecked offline once its sources are fetched. GO release
files are addressed by release date, which pins them; UniProt is current-only
and its release is recorded from the response header.

GAF dates are not creation dates: GO re-stamps the date column when a row is
re-exported (an IPI from a 2021 paper carries 20260725 in the 2026-08-05
release), so newness is decided by absence from the baseline release, never by
the date column.
"""

from __future__ import annotations

import gzip
import hashlib
import math
from collections import defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import requests

DEFAULT_CACHE = Path(".cache/benchmark")
GO_RELEASE_BASE = "https://release.geneontology.org"
UNIPROT_REST = "https://rest.uniprot.org/uniprotkb"

#: CAFA's experimental evidence codes.
CAFA_EVIDENCE = ("EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "TAS", "IC")
#: Codes treated as experimental knowledge when judging novelty and knowledge category.
EXPERIMENTAL_EVIDENCE = frozenset(
    {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
    | {"TAS", "IC", "NAS"}
)
ASPECT_ROOTS = {"F": "GO:0003674", "P": "GO:0008150", "C": "GO:0005575"}
NAMESPACE_ASPECT = {
    "molecular_function": "F",
    "biological_process": "P",
    "cellular_component": "C",
}


@dataclass(frozen=True)
class Annotation:
    """One GAF 2.2 row, reduced to the fields benchmarks use.

    >>> row = "UniProtKB\\tP1\\tABC\\tenables\\tGO:0004672\\tPMID:1\\tIDA\\t\\tF\\tname\\t\\tprotein\\ttaxon:9606\\t20250101\\tUniProt"
    >>> a = Annotation.from_gaf_line(row)
    >>> (a.protein, a.term, a.evidence, a.negated, a.aspect)
    ('UniProtKB:P1', 'GO:0004672', 'IDA', False, 'F')
    >>> Annotation.from_gaf_line(row.replace("enables", "NOT|enables")).negated
    True
    """

    protein: str
    symbol: str
    qualifier: str
    negated: bool
    term: str
    reference: str
    evidence: str
    with_from: str
    aspect: str
    name: str
    date: str
    assigned_by: str

    @classmethod
    def from_gaf_line(cls, line: str) -> "Annotation":
        """Parse a tab-separated GAF row (GAF 2.1/2.2)."""
        f = line.rstrip("\n").split("\t")
        qualifiers = f[3].split("|") if f[3] else []
        return cls(
            protein=f"{f[0]}:{f[1]}",
            symbol=f[2],
            qualifier="|".join(q for q in qualifiers if q != "NOT"),
            negated="NOT" in qualifiers,
            term=f[4],
            reference=f[5].split("|")[0],
            evidence=f[6],
            with_from=f[7],
            aspect=f[8],
            name=f[9],
            date=f[13],
            assigned_by=f[14],
        )

    @property
    def experimental(self) -> bool:
        """True when the evidence code counts as experimental knowledge."""
        return self.evidence in EXPERIMENTAL_EVIDENCE


def read_gaf(path: Path) -> list[Annotation]:
    """Read a (possibly gzipped) GAF into annotations."""
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as handle:
        return [
            Annotation.from_gaf_line(line)
            for line in handle
            if line.strip() and not line.startswith("!")
        ]


def sha256(path: Path) -> str:
    """Hex SHA-256 of a file."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def gaf_urls(release: str, gaf_code: str) -> list[str]:
    """Candidate URLs for a species GAF in a GO release, newest layout first.

    GO moved per-species files to ``annotations/gaf/<CODE>-uniprot.gaf.gz`` in
    2026; earlier releases use ``annotations/goa_<code>.gaf.gz``.

    >>> gaf_urls("2025-06-01", "HUMAN")[1]
    'https://release.geneontology.org/2025-06-01/annotations/goa_human.gaf.gz'
    """
    base = f"{GO_RELEASE_BASE}/{release}/annotations"
    return [
        f"{base}/gaf/{gaf_code.upper()}-uniprot.gaf.gz",
        f"{base}/goa_{gaf_code.lower()}.gaf.gz",
    ]


def ontology_url(release: str) -> str:
    """URL of go-basic.obo in a GO release."""
    return f"{GO_RELEASE_BASE}/{release}/ontology/go-basic.obo"


def _download(url: str, dest: Path) -> bool:
    """Download ``url`` to ``dest``; return False on HTTP 404."""
    response = requests.get(url, stream=True, timeout=120)
    if response.status_code == 404:
        return False
    response.raise_for_status()
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    with open(tmp, "wb") as handle:
        for chunk in response.iter_content(1 << 20):
            handle.write(chunk)
    tmp.rename(dest)
    return True


@dataclass
class ReleaseFiles:
    """Local paths of one GO release's species GAF and ontology."""

    release: str
    gaf: Path
    gaf_url: str
    ontology: Path
    ontology_url: str


def release_dir(cache: Path, release: str) -> Path:
    """Cache folder for a GO release."""
    return cache / "go-release" / release


def fetch_release(
    release: str, gaf_code: str, cache: Path = DEFAULT_CACHE
) -> ReleaseFiles:
    """Fetch (if absent) a GO release's species GAF and go-basic.obo into the cache."""
    folder = release_dir(cache, release)
    gaf = folder / f"{gaf_code.upper()}.gaf.gz"
    url_record = folder / f"{gaf_code.upper()}.gaf.url"
    if not gaf.exists():
        for url in gaf_urls(release, gaf_code):
            if _download(url, gaf):
                url_record.write_text(url)
                break
        else:
            raise FileNotFoundError(f"no {gaf_code} GAF in GO release {release}")
    obo = folder / "go-basic.obo"
    if not obo.exists() and not _download(ontology_url(release), obo):
        raise FileNotFoundError(f"no go-basic.obo in GO release {release}")
    return ReleaseFiles(
        release=release,
        gaf=gaf,
        gaf_url=url_record.read_text().strip()
        if url_record.exists()
        else gaf_urls(release, gaf_code)[0],
        ontology=obo,
        ontology_url=ontology_url(release),
    )


def snapshot(name: str, url: str, path: Path, release: str) -> dict:
    """SourceSnapshot record for a pinned file."""
    return {
        "name": name,
        "url": url,
        "release": release,
        "sha256": sha256(path),
        "retrieved": date.fromtimestamp(path.stat().st_mtime).isoformat(),
    }


@dataclass
class Ontology:
    """The parts of a go-basic.obo release that benchmark checks need.

    >>> obo = '''[Term]
    ... id: GO:0000001
    ... name: root
    ... namespace: molecular_function
    ...
    ... [Term]
    ... id: GO:0000002
    ... name: child
    ... namespace: molecular_function
    ... alt_id: GO:0000009
    ... is_a: GO:0000001 ! root
    ...
    ... [Term]
    ... id: GO:0000003
    ... name: old
    ... namespace: molecular_function
    ... is_obsolete: true
    ... replaced_by: GO:0000002
    ... '''
    >>> o = Ontology.parse(obo.splitlines())
    >>> sorted(o.ancestors("GO:0000002"))
    ['GO:0000001', 'GO:0000002']
    >>> o.resolve("GO:0000009"), o.resolve("GO:0000003"), o.aspect("GO:0000002")
    ('GO:0000002', 'GO:0000002', 'F')
    """

    names: dict[str, str] = field(default_factory=dict)
    namespaces: dict[str, str] = field(default_factory=dict)
    parents: dict[str, set[str]] = field(default_factory=dict)
    obsolete: set[str] = field(default_factory=set)
    replaced_by: dict[str, str] = field(default_factory=dict)
    alt_ids: dict[str, str] = field(default_factory=dict)
    _ancestors: dict[str, frozenset[str]] = field(default_factory=dict, repr=False)

    @classmethod
    def parse(cls, lines: Iterable[str]) -> "Ontology":
        """Parse OBO lines; only [Term] stanzas, is_a and part_of edges."""
        onto = cls()
        current: str | None = None
        in_term = False
        for raw in lines:
            line = raw.strip()
            if line.startswith("["):
                in_term = line == "[Term]"
                current = None
                continue
            if not in_term or ": " not in line:
                continue
            tag, value = line.split(": ", 1)
            value = value.split(" ! ")[0].strip()
            if tag == "id":
                current = value
                onto.parents.setdefault(current, set())
            elif current is None:
                continue
            elif tag == "name":
                onto.names[current] = value
            elif tag == "namespace":
                onto.namespaces[current] = value
            elif tag == "is_a":
                onto.parents[current].add(value)
            elif tag == "relationship" and value.startswith("part_of "):
                onto.parents[current].add(value.split()[1])
            elif tag == "is_obsolete" and value == "true":
                onto.obsolete.add(current)
            elif tag == "replaced_by":
                onto.replaced_by[current] = value
            elif tag == "alt_id":
                onto.alt_ids[value] = current
        return onto

    @classmethod
    def load(cls, path: Path) -> "Ontology":
        """Load a go-basic.obo file."""
        with open(path) as handle:
            return cls.parse(handle)

    def resolve(self, term: str) -> str:
        """Map an alt_id or replaced obsolete id to the live primary id, following chains."""
        seen = set()
        term = self.alt_ids.get(term, term)
        while term in self.replaced_by and term not in seen:
            seen.add(term)
            term = self.alt_ids.get(self.replaced_by[term], self.replaced_by[term])
        return term

    def ancestors(self, term: str) -> frozenset[str]:
        """Reflexive is_a/part_of ancestors of a term."""
        cached = self._ancestors.get(term)
        if cached is not None:
            return cached
        result = {term}
        for parent in self.parents.get(term, ()):
            result |= self.ancestors(parent)
        frozen = frozenset(result)
        self._ancestors[term] = frozen
        return frozen

    def aspect(self, term: str) -> str | None:
        """F, P or C for a term, or None when unknown."""
        return NAMESPACE_ASPECT.get(self.namespaces.get(term, ""))

    def label(self, term: str) -> str | None:
        """Term name."""
        return self.names.get(term)


@dataclass
class InformationContent:
    """Annotation-frequency information content over a GAF, with is_a/part_of closure.

    IC(t) = -log2((n(t) + 1) / (N + 1)), where n(t) counts proteins annotated
    to t or a descendant and N counts proteins annotated in t's aspect.

    >>> o = Ontology(parents={"R": set(), "A": {"R"}, "B": {"R"}}, namespaces={k: "molecular_function" for k in "RAB"})
    >>> ic = InformationContent.from_terms(o, {"p1": {"A"}, "p2": {"A"}, "p3": {"B"}, "p4": {"B"}})
    >>> round(ic.ic("A"), 3), round(ic.ic("R"), 3)
    (0.737, 0.0)
    >>> round(ic.lin("A", "B"), 3), ic.lin("A", "A")
    (0.0, 1.0)
    """

    ontology: Ontology
    counts: dict[str, int]
    totals: dict[str, int]

    @classmethod
    def from_terms(
        cls, ontology: Ontology, protein_terms: dict[str, set[str]]
    ) -> "InformationContent":
        """Build from protein -> annotated terms."""
        counts: dict[str, int] = defaultdict(int)
        totals: dict[str, int] = defaultdict(int)
        for terms in protein_terms.values():
            closure: set[str] = set()
            for term in terms:
                closure |= ontology.ancestors(ontology.resolve(term))
            for term in closure:
                counts[term] += 1
            for aspect in {ontology.aspect(t) for t in closure} - {None}:
                totals[aspect] += 1  # type: ignore[index]
        return cls(ontology, dict(counts), dict(totals))

    def ic(self, term: str) -> float:
        """Information content in bits; a term outside the three aspects is an error."""
        aspect = self.ontology.aspect(term)
        if aspect is None:
            raise ValueError(f"{term} has no GO namespace in this ontology release")
        total = self.totals.get(aspect, 0)
        return abs(math.log2((self.counts.get(term, 0) + 1) / (total + 1)))

    def lin(self, a: str, b: str) -> float:
        """Lin similarity: 2 IC(MICA) / (IC(a) + IC(b))."""
        if a == b:
            return 1.0
        common = self.ontology.ancestors(a) & self.ontology.ancestors(b)
        denominator = self.ic(a) + self.ic(b)
        if not common or denominator == 0:
            return 0.0
        return 2 * max(self.ic(t) for t in common) / denominator


def uniprot_stream(
    query: str, fields: str, cache: Path, name: str
) -> tuple[list[dict[str, str]], str]:
    """Run a UniProtKB stream query (TSV); return rows and UniProt release.

    The cache file is named by ``name`` plus a hash of the query and fields,
    so editing a query misses the cache instead of reusing stale rows.
    """
    folder = cache / "uniprot"
    key = hashlib.sha256(f"{query}\t{fields}".encode()).hexdigest()[:12]
    path = folder / f"{name}-{key}.tsv"
    release_path = folder / f"{name}-{key}.release"
    if not path.exists():
        response = requests.get(
            f"{UNIPROT_REST}/stream",
            params={"query": query, "fields": fields, "format": "tsv"},
            timeout=300,
        )
        response.raise_for_status()
        folder.mkdir(parents=True, exist_ok=True)
        path.write_text(response.text)
        release_path.write_text(response.headers.get("X-UniProt-Release", "unknown"))
    lines = path.read_text().splitlines()
    header = lines[0].split("\t")
    rows = [dict(zip(header, line.split("\t"))) for line in lines[1:] if line]
    return rows, release_path.read_text().strip()


def uniprot_entry(accession: str, cache: Path) -> str:
    """Current UniProtKB flat-file text for an accession, cached."""
    path = cache / "uniprot" / "entries" / f"{accession}.txt"
    if not path.exists():
        response = requests.get(f"{UNIPROT_REST}/{accession}.txt", timeout=60)
        response.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(response.text)
    return path.read_text()


def panther_subfamilies(rows: Iterable[dict[str, str]]) -> dict[str, str]:
    """Map UniProtKB:acc -> PANTHER subfamily from a UniProt TSV with a PANTHER column.

    >>> panther_subfamilies([{"Entry": "P1", "PANTHER": "PTHR1:SF2;PTHR1;"}])
    {'UniProtKB:P1': 'PTHR1:SF2'}
    """
    result = {}
    for row in rows:
        subfamilies = [p for p in row.get("PANTHER", "").split(";") if ":SF" in p]
        if subfamilies:
            result[f"UniProtKB:{row['Entry']}"] = subfamilies[0]
    return result


def by_protein(annotations: Iterable[Annotation]) -> dict[str, list[Annotation]]:
    """Group annotations by protein."""
    grouped: dict[str, list[Annotation]] = defaultdict(list)
    for annotation in annotations:
        grouped[annotation.protein].append(annotation)
    return dict(grouped)


def iter_positive(annotations: Iterable[Annotation]) -> Iterator[Annotation]:
    """Annotations without the NOT qualifier."""
    return (a for a in annotations if not a.negated)


UNIPROT_RECORD_FIELDS = "accession,id,protein_name,gene_primary,organism_name,organism_id,sequence_version,sequence"


def uniprot_records(
    accessions: Iterable[str], cache: Path
) -> dict[str, dict[str, str]]:
    """Current UniProtKB name, sequence and sequence version per accession, cached per accession."""
    folder = cache / "uniprot" / "records"
    folder.mkdir(parents=True, exist_ok=True)
    wanted = sorted(set(accessions))
    missing = [acc for acc in wanted if not (folder / f"{acc}.tsv").exists()]
    for start in range(0, len(missing), 100):
        chunk = missing[start : start + 100]
        response = requests.get(
            f"{UNIPROT_REST}/stream",
            params={
                "query": " OR ".join(f"accession:{acc}" for acc in chunk),
                "fields": UNIPROT_RECORD_FIELDS,
                "format": "tsv",
            },
            timeout=300,
        )
        response.raise_for_status()
        lines = response.text.splitlines()
        for line in lines[1:]:
            accession = line.split("\t", 1)[0]
            (folder / f"{accession}.tsv").write_text(lines[0] + "\n" + line + "\n")
    records = {}
    for acc in wanted:
        path = folder / f"{acc}.tsv"
        if path.exists():
            header, row = path.read_text().splitlines()[:2]
            records[acc] = dict(zip(header.split("\t"), row.split("\t")))
    return records


def parse_sortpubdate(value: str) -> str | None:
    """ISO date from PubMed's sortpubdate.

    >>> parse_sortpubdate("2025/06/03 00:00")
    '2025-06-03'
    >>> parse_sortpubdate("") is None
    True
    """
    return value[:10].replace("/", "-") if value else None


def parse_epubdate(value: str) -> str | None:
    """ISO date from PubMed's epubdate ("2026 Aug 3"); a missing day or month is the first.

    >>> parse_epubdate("2026 Aug 3")
    '2026-08-03'
    >>> parse_epubdate("2026 Aug")
    '2026-08-01'
    >>> parse_epubdate("") is None
    True
    """
    import re

    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    m = re.fullmatch(r"(\d{4})(?: ([A-Z][a-z]{2})(?: (\d{1,2}))?)?", value.strip())
    if not m or (m[2] and m[2] not in months):
        return None
    month = months.index(m[2]) + 1 if m[2] else 1
    return f"{m[1]}-{month:02d}-{int(m[3] or 1):02d}"


def earliest_pubdate(summary: dict) -> str | None:
    """The earlier of sortpubdate and epubdate from one PubMed esummary record.

    sortpubdate follows the issue date, which for an article published online
    ahead of print can lie months after it became readable, even in the future.

    >>> earliest_pubdate({"sortpubdate": "2027/01/01 00:00", "epubdate": "2026 Aug 3"})
    '2026-08-03'
    >>> earliest_pubdate({"sortpubdate": "1996/10/01 00:00", "epubdate": ""})
    '1996-10-01'
    >>> earliest_pubdate({}) is None
    True
    """
    found = [
        d
        for d in (
            parse_sortpubdate(summary.get("sortpubdate", "")),
            parse_epubdate(summary.get("epubdate", "")),
        )
        if d
    ]
    return min(found) if found else None


def pubmed_dates(pmids: Iterable[str], cache: Path) -> dict[str, str]:
    """PubMed publication dates for bare PMIDs (earliest_pubdate), cached in one JSON file."""
    import json

    path = cache / "pubmed-earliest-dates.json"
    known: dict[str, str | None] = json.loads(path.read_text()) if path.exists() else {}
    missing = sorted(set(pmids) - set(known))
    for start in range(0, len(missing), 200):
        chunk = missing[start : start + 200]
        response = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
            params={
                "db": "pubmed",
                "id": ",".join(chunk),
                "retmode": "json",
                "tool": "ai-gene-review",
            },
            timeout=120,
        )
        response.raise_for_status()
        payload = response.json()["result"]
        for pmid in chunk:
            known[pmid] = earliest_pubdate(payload.get(pmid) or {})
    if missing:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(known, indent=0, sort_keys=True))
    return {pmid: d for pmid in pmids if (d := known.get(pmid))}


#: Non-experimental evidence codes from PAINT (PAN-GO) phylogenetic inference.
PHYLOGENETIC_EVIDENCE = frozenset({"IBA", "IBD", "IRD", "IKR"})


@dataclass(frozen=True)
class HomologSource:
    """Where one species' baseline annotations come from, for the homolog measure.

    GO releases from 2026 key every species file by UniProtKB
    (``annotations/gaf/<CODE>-uniprot.gaf.gz``). Earlier releases key model
    organism files by the database's own gene ids (``mgi.gaf.gz``), which
    are mapped to UniProtKB through the UniProt cross-reference named by
    ``uniprot_xref``. A species without a mapping is checked only in releases
    with the UniProtKB-keyed layout.
    """

    taxon: str
    code: str
    legacy_stem: str | None = None
    legacy_db: str | None = None
    uniprot_xref: str | None = None

    def native_id(self, xref: str) -> str:
        """GAF protein key (``db:id``) for a UniProt cross-reference value of this species.

        >>> HOMOLOG_SOURCES["NCBITaxon:10090"].native_id("MGI:87986")
        'MGI:MGI:87986'
        """
        return f"{self.legacy_db}:{xref}"


#: Reference species read for homologs unless a spec lists its own homolog_taxa.
HOMOLOG_SOURCES = {
    s.taxon: s
    for s in (
        HomologSource("NCBITaxon:9606", "HUMAN", "goa_human", "UniProtKB", None),
        HomologSource("NCBITaxon:10090", "MOUSE", "mgi", "MGI", "xref_mgi"),
        HomologSource("NCBITaxon:10116", "RAT", "rgd", "RGD", "xref_rgd"),
        HomologSource("NCBITaxon:7955", "DANRE", "zfin", "ZFIN", "xref_zfin"),
        HomologSource("NCBITaxon:7227", "DROME", "fb", "FB", "xref_flybase"),
        HomologSource("NCBITaxon:6239", "CAEEL"),
        HomologSource("NCBITaxon:559292", "YEAST", "sgd", "SGD", "xref_sgd"),
        HomologSource("NCBITaxon:284812", "SCHPO", "pombase", "PomBase", "xref_pombase"),
        HomologSource("NCBITaxon:44689", "DICDI", "dictybase", "dictyBase", "xref_dictybase"),
        HomologSource("NCBITaxon:3702", "ARATH", "tair", "AGI_LocusCode", "xref_araport"),
        HomologSource("NCBITaxon:83333", "ECOLI"),
    )
}


def homolog_source(taxon: dict) -> HomologSource:
    """The HomologSource for a spec Taxon (known species, or a UniProtKB-keyed code).

    >>> homolog_source({"id": "NCBITaxon:10090"}).legacy_stem
    'mgi'
    >>> homolog_source({"id": "NCBITaxon:9031", "gaf_code": "CHICK"}).code
    'CHICK'
    """
    known = HOMOLOG_SOURCES.get(taxon["id"])
    if known:
        return known
    if not taxon.get("gaf_code"):
        raise ValueError(f"homolog taxon {taxon['id']} needs a gaf_code")
    return HomologSource(taxon["id"], taxon["gaf_code"].upper())


def fetch_species_gaf(
    release: str, source: HomologSource, cache: Path
) -> tuple[Path, str, bool] | None:
    """Fetch a species GAF from a GO release: (path, url, keyed by UniProtKB), or None.

    Tries the UniProtKB-keyed layout first, then the legacy model organism
    file when the species has a UniProt mapping for it.
    """
    folder = release_dir(cache, release)
    candidates = [
        (f"{GO_RELEASE_BASE}/{release}/annotations/gaf/{source.code}-uniprot.gaf.gz", True)
    ]
    if source.legacy_stem and (source.uniprot_xref or source.legacy_db == "UniProtKB"):
        candidates.append(
            (f"{GO_RELEASE_BASE}/{release}/annotations/{source.legacy_stem}.gaf.gz", source.legacy_db == "UniProtKB")
        )
    for url, uniprot_keyed in candidates:
        name = url.rsplit("/", 1)[1]
        path = folder / "species" / name
        missing = folder / "species" / f"{name}.missing"
        if path.exists():
            return path, url, uniprot_keyed
        if missing.exists():
            continue
        if _download(url, path):
            return path, url, uniprot_keyed
        missing.parent.mkdir(parents=True, exist_ok=True)
        missing.write_text(url)
    return None


def read_experimental(path: Path) -> dict[str, list[Annotation]]:
    """Positive experimental rows of a GAF, by protein key (``db:id``)."""
    opener = gzip.open if path.suffix == ".gz" else open
    out: dict[str, list[Annotation]] = defaultdict(list)
    with opener(path, "rt") as handle:
        for line in handle:
            if line.startswith("!") or not line.strip():
                continue
            f = line.split("\t", 7)
            if f[6] in EXPERIMENTAL_EVIDENCE and "NOT" not in f[3].split("|"):
                a = Annotation.from_gaf_line(line)
                out[a.protein].append(a)
    return dict(out)


@dataclass(frozen=True)
class Member:
    """A reviewed member of a PANTHER family: accession, taxon, PANTHER assignment, xrefs."""

    protein: str
    taxon: str
    panther: str
    xrefs: tuple[tuple[str, str], ...] = ()

    @property
    def family(self) -> str:
        return self.panther.split(":")[0]


def panther_assignment(value: str) -> str | None:
    """Subfamily if UniProt gives one, else the family, from a PANTHER column.

    >>> panther_assignment("PTHR1:SF2;PTHR1;"), panther_assignment("PTHR3;"), panther_assignment("")
    ('PTHR1:SF2', 'PTHR3', None)
    """
    ids = [p for p in value.split(";") if p]
    return next((p for p in ids if ":SF" in p), ids[0] if ids else None)


#: UniProt TSV column header of each cross-reference field used for homologs.
XREF_COLUMNS = {
    "xref_mgi": "MGI",
    "xref_rgd": "RGD",
    "xref_zfin": "ZFIN",
    "xref_flybase": "FlyBase",
    "xref_sgd": "SGD",
    "xref_pombase": "PomBase",
    "xref_dictybase": "dictyBase",
    "xref_araport": "Araport",
}


def family_members(family: str, cache: Path) -> tuple[list[Member], str]:
    """Reviewed UniProtKB members of a PANTHER family in every species, and the UniProt release."""
    fields = "accession,organism_id,xref_panther," + ",".join(XREF_COLUMNS)
    rows, release = uniprot_stream(
        f"xref:panther-{family} AND reviewed:true", fields, cache, f"panther-family-{family}"
    )
    members = []
    for row in rows:
        assignment = panther_assignment(row.get("PANTHER", ""))
        if not assignment or assignment.split(":")[0] != family:
            continue
        xrefs = tuple(
            (field, value)
            for field, column in XREF_COLUMNS.items()
            for value in row.get(column, "").split(";")
            if value.strip()
        )
        members.append(
            Member(f"UniProtKB:{row['Entry']}", f"NCBITaxon:{row['Organism (ID)']}", assignment, xrefs)
        )
    return members, release


def gene_ids(accessions: Iterable[str], cache: Path) -> dict[str, list[str]]:
    """NCBI Gene ids per UniProtKB accession (UniProt GeneID cross-references)."""
    wanted = sorted(set(accessions))
    out: dict[str, list[str]] = {}
    for start in range(0, len(wanted), 100):
        chunk = wanted[start : start + 100]
        rows, _ = uniprot_stream(
            " OR ".join(f"accession:{a}" for a in chunk),
            "accession,xref_geneid",
            cache,
            f"geneid-{chunk[0]}",
        )
        for row in rows:
            out[row["Entry"]] = [g for g in row.get("GeneID", "").split(";") if g.strip()]
    return out


def gene2pubmed(ids: Iterable[str], cache: Path) -> dict[str, list[str]]:
    """PMIDs NCBI links to each Gene id (E-utilities elink gene_pubmed), cached per gene."""
    import json

    folder = cache / "ncbi" / "gene2pubmed"
    folder.mkdir(parents=True, exist_ok=True)
    wanted = sorted(set(ids))
    missing = [g for g in wanted if not (folder / f"{g}.json").exists()]
    for start in range(0, len(missing), 40):
        chunk = missing[start : start + 40]
        response = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi",
            # Repeating id= makes elink return one linkset per gene.
            params=[
                ("dbfrom", "gene"),
                ("db", "pubmed"),
                ("linkname", "gene_pubmed"),
                ("retmode", "json"),
                ("tool", "aigr-benchmark"),
            ]
            + [("id", gene) for gene in chunk],
            timeout=300,
        )
        response.raise_for_status()
        found: dict[str, list[str]] = {}
        for linkset in response.json().get("linksets", []):
            gene = str(linkset["ids"][0])
            found[gene] = sorted(
                str(p) for db in linkset.get("linksetdbs", []) for p in db.get("links", [])
            )
        absent = sorted(set(chunk) - set(found))
        if absent:
            # Caching these as "no papers" would make a partial response permanent.
            raise ValueError(f"elink returned no linkset for Gene ids {absent}")
        for gene, pmids in found.items():
            (folder / f"{gene}.json").write_text(json.dumps(pmids))
    return {g: json.loads((folder / f"{g}.json").read_text()) for g in wanted}


UNISAVE = "https://rest.uniprot.org/unisave"


def unisave_versions(accession: str, cache: Path) -> list[dict]:
    """UniSave entry versions of an accession, oldest first, cached."""
    import json

    path = cache / "uniprot" / "unisave" / f"{accession}.json"
    if not path.exists():
        response = requests.get(f"{UNISAVE}/{accession}", params={"format": "json"}, timeout=120)
        response.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(response.text)
    return sorted(json.loads(path.read_text())["results"], key=lambda r: r["entryVersion"])


def unisave_text(accession: str, version: int, cache: Path) -> str:
    """Flat-file text of one UniSave entry version, cached."""
    path = cache / "uniprot" / "unisave" / f"{accession}.{version}.txt"
    if not path.exists():
        import time

        for attempt in range(5):
            response = requests.get(
                f"{UNISAVE}/{accession}", params={"format": "txt", "versions": str(version)}, timeout=120
            )
            if response.status_code not in (429, 500, 502, 503):
                break
            time.sleep(2**attempt)
        response.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(response.text)
    return path.read_text()


def unisave_release_date(text: str) -> str:
    """ISO date of a UniSave release date (``24-Nov-2009``).

    >>> unisave_release_date("24-Nov-2009")
    '2009-11-24'
    """
    from datetime import datetime

    return datetime.strptime(text, "%d-%b-%Y").date().isoformat()


@dataclass
class HomologIndex:
    """Reviewed PANTHER family members in every species, and the baseline rows of the species read.

    The benchmark species' own rows come from the Context baseline; other
    species are read from the same GO release, once, on first use. Members of
    a species that could not be read are left out, and ``covered`` says which
    species were read.
    """

    release: str
    cache: Path
    taxon: str
    species: list[HomologSource]
    families: dict[str, list[Member]] = field(default_factory=dict)
    uniprot_release: str = ""
    loaded: dict[str, tuple[HomologSource, Path, str, bool]] = field(default_factory=dict)
    _rows: dict[str, dict[str, list[Annotation]]] = field(default_factory=dict, repr=False)
    _species_read: bool = False

    def prepare(self, families: Iterable[str]) -> None:
        """Fetch members of these families, and read every configured species' GAF once."""
        for family in sorted(set(families) - set(self.families)):
            self.families[family], self.uniprot_release = family_members(family, self.cache)
        if self._species_read:
            return
        self._species_read = True
        for source in self.species:
            if source.taxon == self.taxon:
                continue
            fetched = fetch_species_gaf(self.release, source, self.cache)
            if fetched is None:
                continue
            path, url, uniprot_keyed = fetched
            self.loaded[source.taxon] = (source, path, url, uniprot_keyed)
            self._rows[source.taxon] = read_experimental(path)

    @property
    def covered(self) -> frozenset[str]:
        """Taxa whose baseline rows are read (the benchmark taxon included)."""
        return frozenset(self.loaded) | {self.taxon}

    def members(self, family: str) -> list[Member]:
        """Members of a family in covered taxa."""
        covered = self.covered
        return [m for m in self.families.get(family, []) if m.taxon in covered]

    def rows(self, member: Member) -> list[Annotation]:
        """Baseline experimental rows of a member of a non-benchmark species."""
        if member.taxon not in self.loaded:
            return []
        source, _, _, uniprot_keyed = self.loaded[member.taxon]
        rows = self._rows[member.taxon]
        if uniprot_keyed:
            return rows.get(member.protein, [])
        return [
            a
            for xref_field, value in member.xrefs
            if xref_field == source.uniprot_xref
            for a in rows.get(source.native_id(value), [])
        ]

    def snapshots(self) -> list[dict]:
        """SourceSnapshot records for the species GAFs read and the family queries."""
        out = [
            snapshot(f"homolog_gaf_{source.code}", url, path, self.release)
            for source, path, url, _ in (self.loaded[t] for t in sorted(self.loaded))
        ]
        if self.families:
            out.append(
                {
                    "name": "panther_family_members",
                    "url": "https://rest.uniprot.org/uniprotkb/stream",
                    "release": self.uniprot_release,
                    "query": f"xref:panther-<family> AND reviewed:true for {len(self.families)} families "
                    "(accession, organism, PANTHER and model organism cross-references)",
                }
            )
        return out
