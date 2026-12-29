"""Export reconciled gene-function records for one organism.

The output conforms to gemgo's ``GeneFunctionSet`` schema, vendored at
``schema/external/gemgo_gene_function.yaml``. One record per UniProt entry
combines:

* UniProt catalytic activities (Rhea, EC) and subcellular locations;
* GOA molecular-function and cellular-component rows (QuickGO);
* GO-CAM activities from the repository's ``gocams/`` cache;
* this repository's gene reviews.

Every statement keeps the supports it came from, so that a consumer can rebuild
each single-source view by filtering on ``support.source``. An activity is one
distinct combination of Rhea reaction set, GO molecular-function term and
qualifier; activities from different sources merge only when all three agree,
so a source view never picks up a reaction its source did not state.

The reviews are read with the view logic of the ``aigr`` source of the
reaction-alignment script ``gem_reaction_alignment.py``, which is not in this
tree: it is added by PR #8081 (branch ``cmungall/gem-reaction-alignment``) under
``projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/``. Kept rows (ACCEPT,
KEEP_AS_NON_CORE, TOO_GENERAL), NEW rows, MODIFY replacement terms and core
functions each get an ``AIGR_REVIEW`` support.

Statuses are keyed the way statements are: an activity's status comes from
review rows on the same term and activity qualifier, a location's from review
rows on the same term and location qualifier. A review row that states no
qualifier judges the term under every qualifier.

For the fly, FlyBase's own UniProt table adds ``FlyBase:`` gene ids that UniProt
does not cross-reference. Those ids are used for the GO-CAM join as well. The
table is many-to-many, so when one FBgn reaches several entries the reviewed
ones are preferred, as for every GO-CAM id. Where FlyBase and UniProt map an
entry to different FBgns both are kept, UniProt's first; the export counts
these entries (``flybase_uniprot_disagreements``).
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Optional

import yaml

SCHEMA_PATH = (
    Path(__file__).resolve().parent / "schema" / "external" / "gemgo_gene_function.yaml"
)
DEFAULT_CACHE_DIR = Path.home() / ".cache" / "gem-reaction-alignment" / "aigr-export"

RHEA_BASE = "https://ftp.expasy.org/databases/rhea/tsv"
RHEA_REACTION = re.compile(r"RHEA:\d+")
GO_OBO_URL = "https://purl.obolibrary.org/obo/go/go-basic.obo"
UNIPROT_LOCATIONS_URL = (
    "https://rest.uniprot.org/locations/stream?"
    + urllib.parse.urlencode(
        {"query": "*", "format": "tsv", "fields": "id,name,gene_ontologies"}
    )
)
UNIPROT_FIELDS = (
    "accession,gene_names,xref_geneid,xref_flybase,xref_ensembl,xref_sgd,"
    "xref_pombase,ec,rhea,cc_catalytic_activity,cc_subcellular_location"
)
# FlyBase's own UniProt table, pinned to a release so the export is reproducible.
FLYBASE_RELEASE = "2026_04"
FLYBASE_UNIPROT_URL = (
    f"https://s3ftp.flybase.org/releases/FB{FLYBASE_RELEASE}/precomputed_files/"
    f"genes/fbgn_NAseq_Uniprot_fb_{FLYBASE_RELEASE}.tsv.gz"
)
# GO_REFs whose annotations are derived from UniProt's own records: EC2GO
# (GO_REF:0000003) and Rhea2GO (GO_REF:0000116) for activities, UniProtKB
# keyword mapping (GO_REF:0000043) and UniProtKB subcellular-location mapping
# (GO_REF:0000044) for locations and keywords.
DERIVED_GO_REFS = frozenset(
    {"GO_REF:0000003", "GO_REF:0000043", "GO_REF:0000044", "GO_REF:0000116"}
)
# Electronic annotations merged from several pipelines (GO_REF:0000120). The
# with/from column names each row's sources; a row whose sources are all
# UniProt's own EC numbers, Rhea reactions, subcellular locations or keywords
# is derived from UniProt too. Same rule as gemgo (issue 5 there).
MERGED_GO_REF = "GO_REF:0000120"
UNIPROT_OWN_SOURCES = ("EC:", "RHEA:", "UniProtKB-SubCell:", "UniProtKB-KW:")


def derived_from_uniprot(reference: str, with_from: str) -> bool:
    """Whether a GO annotation rests only on UniProt's own annotations.

    A merged row counts as derived only when every source it cites is UniProt's
    own. A row citing an EC number or Rhea reaction beside an InterPro or PANTHER
    signature is not derived: the signature is independent support, so a
    consumer that removes derived rows to avoid counting UniProt twice still
    keeps such a row.

    >>> derived_from_uniprot("GO_REF:0000003", "EC:4.2.3.1")
    True
    >>> derived_from_uniprot("GO_REF:0000120", "RHEA:24902|EC:3.1.4.52")
    True
    >>> derived_from_uniprot("GO_REF:0000120", "UniProtKB-SubCell:SL-0086")
    True
    >>> derived_from_uniprot("GO_REF:0000120", "ARBA:ARBA00087628|RHEA:10840|EC:4.2.3.1")
    False
    >>> derived_from_uniprot("GO_REF:0000120", "")
    False
    >>> derived_from_uniprot("PMID:6316258", "")
    False
    """
    if reference == MERGED_GO_REF and with_from:
        sources = re.split(r"[|,]", with_from)
        return all(x.startswith(UNIPROT_OWN_SOURCES) for x in sources)
    return reference in DERIVED_GO_REFS


KEPT_ACTIONS = {"ACCEPT", "KEEP_AS_NON_CORE", "TOO_GENERAL"}
ACTION_STATUS = {
    "ACCEPT": "ASSERTED",
    "KEEP_AS_NON_CORE": "NON_CORE",
    "TOO_GENERAL": "NON_CORE",
    "NEW": "ASSERTED",
    "MARK_AS_OVER_ANNOTATED": "OVER_ANNOTATED",
    "REMOVE": "REMOVED",
    # The essence of a MODIFYed term is sound but a better term exists, so the
    # term itself is "real in some sense but an over-annotation"; the
    # replacement terms are ASSERTED.
    "MODIFY": "OVER_ANNOTATED",
}
# When several review rows judge the same term, the most favourable wins, so
# that the ASSERTED and NON_CORE terms are exactly the terms the aigr view used.
STATUS_RANK = {"ASSERTED": 0, "NON_CORE": 1, "OVER_ANNOTATED": 2, "REMOVED": 3}

HAS_INPUT = "RO:0002233"
HAS_OUTPUT = "RO:0002234"
MF_QUALIFIERS = {"enables", "contributes_to"}
CC_QUALIFIERS = {"located_in", "is_active_in", "part_of", "colocalizes_with"}


@dataclass(frozen=True)
class TaxonConfig:
    """How to export one organism."""

    taxon: int
    label: str
    genes_dir: str
    reviewed_only: bool = False
    # Add FlyBase genes from FlyBase's UniProt table, since some fly entries
    # carry no FlyBase cross-reference.
    flybase_table: bool = False


TAXA: dict[int, TaxonConfig] = {
    c.taxon: c
    for c in (
        TaxonConfig(83333, "Escherichia coli K-12", "ECOLI"),
        TaxonConfig(559292, "Saccharomyces cerevisiae S288C", "yeast"),
        TaxonConfig(9606, "Homo sapiens", "human", reviewed_only=True),
        TaxonConfig(272630, "Methylorubrum extorquens AM1", "METEA"),
        TaxonConfig(284812, "Schizosaccharomyces pombe 972h-", "SCHPO"),
        TaxonConfig(7227, "Drosophila melanogaster", "DROME", flybase_table=True),
    )
}


# ---------------------------------------------------------------------------
# Downloads


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()


def sidecar(path: Path) -> Path:
    """Where the provenance of a cached file is kept.

    >>> sidecar(Path("/c/rhea2go.tsv")).name
    'rhea2go.tsv.source.yaml'
    """
    return path.with_name(path.name + ".source.yaml")


def fetch(
    name: str,
    url: str,
    dest: Path,
    headers: Optional[dict[str, str]] = None,
    refresh: bool = False,
    version: Optional[str] = None,
) -> tuple[Path, dict[str, Any]]:
    """Download ``url`` to ``dest`` once and return it with its source record.

    The file is written under a temporary name and renamed when complete. The
    URL, retrieval date, SHA-256 and release (UniProt's response header, or
    ``version`` for a pinned release) are kept in a sidecar; a file placed in
    the cache by hand gets a sidecar on first use.
    """
    if refresh or not dest.exists() or dest.stat().st_size == 0:
        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"downloading {url}", file=sys.stderr)
        req = urllib.request.Request(
            url, headers={"User-Agent": "ai-gene-review", **(headers or {})}
        )
        part = dest.with_name(dest.name + ".part")
        with urllib.request.urlopen(req) as resp, part.open("wb") as out:
            release = resp.headers.get("X-UniProt-Release")
            while chunk := resp.read(1 << 20):
                out.write(chunk)
        part.replace(dest)
        meta: dict[str, Any] = {
            "url": url,
            "retrieved": datetime.now(timezone.utc).date().isoformat(),
            "sha256": sha256_file(dest),
        }
        if release or version:
            meta["version"] = release or version
        sidecar(dest).write_text(yaml.safe_dump(meta, sort_keys=False))
    side = sidecar(dest)
    if side.exists():
        meta = yaml.safe_load(side.read_text())
    else:
        mtime = datetime.fromtimestamp(dest.stat().st_mtime, timezone.utc)
        meta = {
            "url": url,
            "retrieved": mtime.date().isoformat(),
            "sha256": sha256_file(dest),
        }
    if version and "version" not in meta:
        meta["version"] = version
    if not side.exists() or yaml.safe_load(side.read_text()) != meta:
        side.write_text(yaml.safe_dump(meta, sort_keys=False))
    record = {"name": name, **meta}
    if dest.name.endswith(".obo") and "version" not in record:
        record["version"] = obo_data_version(dest)
    return dest, {k: v for k, v in record.items() if v is not None}


def fetch_inputs(
    cfg: TaxonConfig, cache: Path, refresh: bool = False
) -> tuple["InputFiles", list[dict[str, Any]]]:
    """Download (or reuse) every remote input for ``cfg``."""
    query = f"organism_id:{cfg.taxon}"
    if cfg.reviewed_only:
        query += " AND reviewed:true"
    uniprot_url = "https://rest.uniprot.org/uniprotkb/stream?" + urllib.parse.urlencode(
        {"query": query, "fields": UNIPROT_FIELDS, "format": "json"}
    )
    goa_url = (
        "https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?"
        + urllib.parse.urlencode(
            {
                "taxonId": cfg.taxon,
                "taxonUsage": "exact",
                "aspect": "molecular_function,cellular_component",
                "geneProductType": "protein",
                "selectedFields": "geneProductId,symbol,qualifier,goId,goAspect,"
                "goEvidence,reference,withFrom,assignedBy",
                "downloadLimit": 2000000,
            }
        )
    )
    specs = [
        ("uniprot", "UniProtKB", uniprot_url, f"uniprot_{cfg.taxon}.json", None),
        (
            "uniprot_locations",
            "UniProt subcellular locations",
            UNIPROT_LOCATIONS_URL,
            "uniprot_locations.tsv",
            None,
        ),
        (
            "goa",
            "GOA (QuickGO)",
            goa_url,
            f"goa_{cfg.taxon}_mf_cc.tsv",
            {"Accept": "text/tsv"},
        ),
        (
            "rhea_directions",
            "Rhea rhea-directions",
            f"{RHEA_BASE}/rhea-directions.tsv",
            "rhea-directions.tsv",
            None,
        ),
        ("rhea2go", "Rhea rhea2go", f"{RHEA_BASE}/rhea2go.tsv", "rhea2go.tsv", None),
        ("rhea2ec", "Rhea rhea2ec", f"{RHEA_BASE}/rhea2ec.tsv", "rhea2ec.tsv", None),
        ("go", "GO go-basic", GO_OBO_URL, "go-basic.obo", None),
    ]
    paths: dict[str, Path] = {}
    sources = []
    for key, name, url, fname, headers in specs:
        path, record = fetch(name, url, cache / fname, headers, refresh)
        paths[key] = path
        sources.append(record)
    if cfg.flybase_table:
        path, record = fetch(
            "FlyBase fbgn_NAseq_Uniprot",
            FLYBASE_UNIPROT_URL,
            cache / f"fbgn_NAseq_Uniprot_fb_{FLYBASE_RELEASE}.tsv.gz",
            None,
            refresh,
            version=f"FB{FLYBASE_RELEASE}",
        )
        paths["flybase_uniprot"] = path
        sources.append(record)
    return InputFiles(**paths), sources


FLYBASE_COLUMNS = (
    "organism_abbreviation",
    "primary_FBgn#",
    "UniprotKB/Swiss-Prot/TrEMBL_accession",
)


def load_flybase_uniprot(path: Path) -> dict[str, list[str]]:
    """UniProt accession -> ``FlyBase:`` gene ids, from FlyBase's table.

    Columns are found by name in the ``## gene_symbol ...`` header line, which
    must name every column in ``FLYBASE_COLUMNS``; only ``Dmel`` rows are read.
    """
    out: dict[str, set[str]] = defaultdict(set)
    index: Optional[dict[str, int]] = None
    with gzip.open(path, "rt") as fh:
        for line in fh:
            if line.startswith("## gene_symbol\t"):
                header = line[3:].rstrip("\n").split("\t")
                missing = [c for c in FLYBASE_COLUMNS if c not in header]
                if missing:
                    raise ValueError(f"{path}: header lacks columns {missing}")
                index = {c: header.index(c) for c in FLYBASE_COLUMNS}
                continue
            if line.startswith("#"):
                continue
            if index is None:
                raise ValueError(f"{path}: data before the column header line")
            cols = line.rstrip("\n").split("\t")
            org, fbgn, acc = (cols[index[c]] for c in FLYBASE_COLUMNS)
            if org == "Dmel" and acc:
                out[acc].add(f"FlyBase:{fbgn}")
    if index is None:
        raise ValueError(f"{path}: no column header line")
    return {acc: sorted(ids) for acc, ids in out.items()}


def add_gene_ids(
    entries: list["UniProtEntry"], extra: dict[str, list[str]]
) -> tuple[int, int]:
    """Append ids from ``extra`` that an entry lacks.

    New ids go after the entry's own cross-references and before its symbol.
    Returns the number of entries changed, and of those, how many already had
    an id with the same prefix (the two sources disagree).
    """
    changed = disagree = 0
    for e in entries:
        new = [i for i in extra.get(e.accession, []) if i not in e.gene_ids]
        if new:
            prefixes = {i.split(":", 1)[0] for i in new}
            disagree += any(i.split(":", 1)[0] in prefixes for i in e.gene_ids)
            symbols = [i for i in e.gene_ids if i.startswith("symbol:")]
            rest = [i for i in e.gene_ids if not i.startswith("symbol:")]
            e.gene_ids = rest + new + symbols
            changed += 1
    return changed, disagree


@dataclass
class InputFiles:
    """Local copies of the remote inputs."""

    uniprot: Path
    uniprot_locations: Path
    goa: Path
    rhea_directions: Path
    rhea2go: Path
    rhea2ec: Path
    go: Path
    flybase_uniprot: Optional[Path] = None


# ---------------------------------------------------------------------------
# Reference tables


def obo_data_version(path: Path) -> Optional[str]:
    with path.open() as fh:
        for line in fh:
            if line.startswith("data-version:"):
                return line.split(":", 1)[1].strip()
            if line.startswith("[Term]"):
                break
    return None


def load_go_terms(path: Path) -> dict[str, tuple[str, str]]:
    """GO id (and alt id) -> (label, namespace) from an OBO file."""
    terms: dict[str, tuple[str, str]] = {}
    cur: dict[str, Any] = {}

    def flush() -> None:
        if cur.get("id", "").startswith("GO:") and "name" in cur:
            entry = (cur["name"], cur.get("namespace", ""))
            for tid in [cur["id"], *cur.get("alt_id", [])]:
                terms[tid] = entry

    with path.open() as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("["):
                flush()
                cur = {} if line == "[Term]" else {"skip": True}
            elif cur.get("skip") or ": " not in line:
                continue
            else:
                tag, value = line.split(": ", 1)
                if tag == "alt_id":
                    cur.setdefault("alt_id", []).append(value)
                elif tag in ("id", "name", "namespace"):
                    cur[tag] = value
    flush()
    return terms


@dataclass
class Rhea:
    """Rhea master ids, GO and EC mappings."""

    master: dict[str, str] = field(default_factory=dict)
    rhea_go: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    go_rhea: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    rhea_ec: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))

    @classmethod
    def load(cls, directions: Path, rhea2go: Path, rhea2ec: Path) -> "Rhea":
        rhea = cls()
        with directions.open() as fh:
            next(fh)
            for line in fh:
                ids = line.split()
                for i in ids:
                    rhea.master[i] = ids[0]
        with rhea2go.open() as fh:
            next(fh)
            for row in csv.reader(fh, delimiter="\t"):
                rhea.rhea_go[row[2]].add(row[3])
                rhea.go_rhea[row[3]].add(row[2])
        with rhea2ec.open() as fh:
            next(fh)
            for row in csv.reader(fh, delimiter="\t"):
                rhea.rhea_ec[row[2]].add(row[3])
        return rhea

    def norm(self, curie: str) -> str:
        """Master Rhea id as a CURIE.

        >>> Rhea(master={"10117": "10116"}).norm("RHEA:10117")
        'RHEA:10116'
        """
        rid = curie.split(":")[-1]
        return f"RHEA:{self.master.get(rid, rid)}"

    def reactions_for_go(self, go_id: str) -> list[str]:
        return sorted(f"RHEA:{r}" for r in self.go_rhea.get(go_id, ()))

    def single_go(self, rhea_curie: str) -> Optional[str]:
        """The GO term of a reaction when rhea2go gives exactly one."""
        terms = self.rhea_go.get(rhea_curie.split(":")[-1], set())
        return next(iter(terms)) if len(terms) == 1 else None

    def ecs(self, reactions: Iterable[str]) -> list[str]:
        return sorted(
            {
                f"EC:{e}"
                for r in reactions
                for e in self.rhea_ec.get(r.split(":")[-1], ())
            }
        )


def load_uniprot_locations(path: Path) -> dict[str, list[str]]:
    """UniProt subcellular location id -> GO ids UniProt cross-references.

    The ``Gene Ontologies`` column holds ``GO:id:label`` items joined by ``; ``.
    """
    out: dict[str, list[str]] = {}
    with path.open() as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            gos = re.findall(r"GO:\d{7}", row.get("Gene Ontologies") or "")
            if gos:
                out[row["Subcellular location ID"]] = gos
    return out


# ---------------------------------------------------------------------------
# UniProt


@dataclass
class CatalyticActivity:
    reactions: list[str]
    ec: Optional[str]
    name: str
    evidence: list[tuple[Optional[str], Optional[str]]]


@dataclass
class UniProtEntry:
    accession: str
    reviewed: bool
    symbol: Optional[str]
    gene_ids: list[str]
    xrefs: dict[str, list[str]]
    ecs: list[str]
    activities: list[CatalyticActivity]
    locations: list[tuple[str, list[tuple[Optional[str], Optional[str]]]]]


def evidences(
    items: Optional[list[dict[str, Any]]],
) -> list[tuple[Optional[str], Optional[str]]]:
    """(ECO code, reference CURIE) pairs of UniProt evidences.

    >>> evidences([{"evidenceCode": "ECO:0000269", "source": "PubMed", "id": "1"},
    ...            {"evidenceCode": "ECO:0000305"}])
    [('ECO:0000269', 'PMID:1'), ('ECO:0000305', None)]
    """
    out = []
    for ev in items or []:
        ref = f"PMID:{ev['id']}" if ev.get("source") == "PubMed" else None
        out.append((ev["evidenceCode"], ref))
    return out


def _ec_numbers(desc: Any) -> Iterator[str]:
    if isinstance(desc, dict):
        for key, value in desc.items():
            if key == "ecNumbers":
                yield from (e["value"] for e in value)
            else:
                yield from _ec_numbers(value)
    elif isinstance(desc, list):
        for item in desc:
            yield from _ec_numbers(item)


def is_rhea_reaction(xref: dict[str, Any]) -> bool:
    """Whether a catalytic-activity cross-reference is a Rhea reaction.

    UniProt lists Rhea compound ids (``RHEA-COMP:``) under database ``Rhea``
    too; they are participants, not reactions.

    >>> is_rhea_reaction({"database": "Rhea", "id": "RHEA:10116"})
    True
    >>> is_rhea_reaction({"database": "Rhea", "id": "RHEA-COMP:9566"})
    False
    """
    return xref["database"] == "Rhea" and bool(RHEA_REACTION.fullmatch(xref["id"]))


def parse_uniprot_entry(raw: dict[str, Any], rhea: Rhea) -> UniProtEntry:
    """Read the fields used here from one UniProt JSON entry."""
    genes = raw.get("genes") or []
    symbol = next((g["geneName"]["value"] for g in genes if "geneName" in g), None)
    gene_ids: list[str] = []
    for g in genes:
        gene_ids += [f"OLN:{n['value']}" for n in g.get("orderedLocusNames", [])]
        gene_ids += [f"ORF:{n['value']}" for n in g.get("orfNames", [])]
    xrefs: dict[str, list[str]] = defaultdict(list)
    for x in raw.get("uniProtKBCrossReferences") or []:
        db = x["database"]
        if db == "Ensembl":
            props = {p["key"]: p["value"] for p in x.get("properties", [])}
            gene = props.get("GeneId", "").split(".")[0]
            if gene and gene not in xrefs[db]:
                xrefs[db].append(gene)
        elif x["id"] not in xrefs[db]:
            xrefs[db].append(x["id"])
    prefixes = {
        "GeneID": "NCBIGene",
        "FlyBase": "FlyBase",
        "Ensembl": "ENSEMBL",
        "SGD": "SGD",
        "PomBase": "PomBase",
    }
    for db, prefix in prefixes.items():
        gene_ids += [f"{prefix}:{i}" for i in xrefs.get(db, [])]
    if symbol:
        gene_ids.append(f"symbol:{symbol}")
    activities = []
    locations = []
    for c in raw.get("comments") or []:
        if c.get("commentType") == "CATALYTIC ACTIVITY":
            r = c["reaction"]
            rheas = sorted(
                {
                    rhea.norm(x["id"])
                    for x in r.get("reactionCrossReferences", [])
                    if is_rhea_reaction(x)
                }
            )
            activities.append(
                CatalyticActivity(
                    rheas, r.get("ecNumber"), r["name"], evidences(r.get("evidences"))
                )
            )
        elif c.get("commentType") == "SUBCELLULAR LOCATION":
            for loc in c.get("subcellularLocations", []):
                place = loc.get("location") or {}
                if place.get("id"):
                    locations.append((place["id"], evidences(place.get("evidences"))))
    return UniProtEntry(
        accession=raw["primaryAccession"],
        reviewed="unreviewed" not in raw.get("entryType", ""),
        symbol=symbol,
        gene_ids=list(dict.fromkeys(gene_ids)),
        xrefs=dict(xrefs),
        ecs=sorted(set(_ec_numbers(raw.get("proteinDescription")))),
        activities=activities,
        locations=locations,
    )


def load_uniprot(path: Path, rhea: Rhea) -> list[UniProtEntry]:
    with path.open() as fh:
        data = json.load(fh)
    return [parse_uniprot_entry(r, rhea) for r in data["results"]]


# ---------------------------------------------------------------------------
# GOA


@dataclass(frozen=True)
class GoaRow:
    accession: str
    qualifier: str
    term: str
    aspect: str
    evidence: str
    reference: str
    with_from: str
    assigned_by: str

    @property
    def record(self) -> str:
        return "|".join(
            [
                f"UniProtKB:{self.accession}",
                self.qualifier,
                self.term,
                self.evidence,
                self.reference,
                self.with_from,
                self.assigned_by,
            ]
        )


def load_goa(path: Path) -> list[GoaRow]:
    """GOA rows, NOT rows dropped, isoform accessions folded to the entry."""
    rows = []
    with path.open() as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for r in reader:
            if r["QUALIFIER"].startswith("NOT"):
                continue
            rows.append(
                GoaRow(
                    accession=r["GENE PRODUCT ID"].split(":")[-1].split("-")[0],
                    qualifier=r["QUALIFIER"],
                    term=r["GO TERM"],
                    aspect=r["GO ASPECT"],
                    evidence=r["GO EVIDENCE CODE"],
                    reference=r["REFERENCE"],
                    with_from=r.get("WITH/FROM") or "",
                    assigned_by=r.get("ASSIGNED BY") or "",
                )
            )
    return rows


# ---------------------------------------------------------------------------
# Reviews


@dataclass
class ReviewStatement:
    """One term a review judges for a gene."""

    term: str
    aspect: str  # "F" or "C"
    action: Optional[str]
    status: Optional[str]
    kept: bool  # gets an AIGR_REVIEW support (the aigr view)
    qualifier: str
    record: str
    evidence: Optional[str] = None
    reference: Optional[str] = None
    goa_match: bool = False  # the row is a GOA row whose support carries the action


def term_aspect(
    term: str, qualifier: Optional[str], go: dict[str, tuple[str, str]]
) -> Optional[str]:
    """``F`` or ``C`` for a review term, from GO, else from its qualifier.

    >>> term_aspect("GO:1", "enables", {})
    'F'
    >>> term_aspect("GO:2", None, {"GO:2": ("cytosol", "cellular_component")})
    'C'
    """
    ns = go.get(term, ("", ""))[1]
    if ns == "molecular_function":
        return "F"
    if ns == "cellular_component":
        return "C"
    if ns:
        return None
    if qualifier in MF_QUALIFIERS:
        return "F"
    if qualifier in CC_QUALIFIERS:
        return "C"
    return None


def review_statements(
    doc: dict[str, Any], go: dict[str, tuple[str, str]]
) -> list[ReviewStatement]:
    """The molecular-function and cellular-component judgements of a review.

    The kept statements are exactly the terms ``review_terms()`` in the
    reaction-alignment script credits to the gene.

    >>> go = {f"GO:{i}": ("t", "molecular_function") for i in range(1, 8)}
    >>> st = review_statements({"existing_annotations": [
    ...   {"term": {"id": "GO:1"}, "review": {"action": "ACCEPT"}},
    ...   {"term": {"id": "GO:2"}, "review": {"action": "REMOVE"}},
    ...   {"term": {"id": "GO:3"}, "review": {"action": "MODIFY",
    ...        "proposed_replacement_terms": [{"id": "GO:4"}]}},
    ...   {"term": {"id": "GO:5"}, "negated": True, "review": {"action": "ACCEPT"}}],
    ...  "core_functions": [{"molecular_function": {"id": "GO:6"}},
    ...                     {"contributes_to_molecular_function": {"id": "GO:7"}}]}, go)
    >>> sorted(s.term for s in st if s.kept)
    ['GO:1', 'GO:4', 'GO:6', 'GO:7']
    >>> [(s.term, s.status) for s in st if not s.kept]
    [('GO:2', 'REMOVED'), ('GO:3', 'OVER_ANNOTATED')]
    """
    out: list[ReviewStatement] = []
    for i, row in enumerate(doc.get("existing_annotations") or []):
        if row.get("negated"):
            continue
        rev = row.get("review") or {}
        action = rev.get("action")
        tid = (row.get("term") or {}).get("id") or ""
        qual = row.get("qualifier") or ""
        aspect = term_aspect(tid, qual, go) if tid.startswith("GO:") else None
        base = f"existing_annotations[{i}]"
        if aspect:
            out.append(
                ReviewStatement(
                    term=tid,
                    aspect=aspect,
                    action=action,
                    status=ACTION_STATUS.get(action or ""),
                    kept=action in KEPT_ACTIONS or action == "NEW",
                    qualifier=qual,
                    record=base,
                    evidence=row.get("evidence_type"),
                    reference=row.get("original_reference_id"),
                    goa_match=action != "NEW",
                )
            )
        if action == "MODIFY":
            for j, t in enumerate(rev.get("proposed_replacement_terms") or []):
                rid = t.get("id") or ""
                if not rid.startswith("GO:"):
                    continue
                r_aspect = term_aspect(rid, qual, go)
                if r_aspect:
                    out.append(
                        ReviewStatement(
                            term=rid,
                            aspect=r_aspect,
                            action=action,
                            status="ASSERTED",
                            kept=True,
                            qualifier=qual,
                            record=f"{base}.review.proposed_replacement_terms[{j}]",
                        )
                    )
    for i, cf in enumerate(doc.get("core_functions") or []):
        for slot, qual in (
            ("molecular_function", "enables"),
            ("contributes_to_molecular_function", "contributes_to"),
        ):
            mf = (cf.get(slot) or {}).get("id")
            if mf:
                out.append(
                    ReviewStatement(
                        mf,
                        "F",
                        None,
                        "ASSERTED",
                        True,
                        qual,
                        f"core_functions[{i}].{slot}",
                    )
                )
        for j, loc in enumerate(cf.get("locations") or []):
            if (loc or {}).get("id"):
                out.append(
                    ReviewStatement(
                        loc["id"],
                        "C",
                        None,
                        "ASSERTED",
                        True,
                        "",  # the slot states no relation: judged under every qualifier
                        f"core_functions[{i}].locations[{j}]",
                    )
                )
    return out


def best_status(statuses: Iterable[Optional[str]]) -> Optional[str]:
    """The most favourable of several review statuses.

    >>> best_status(["REMOVED", None, "NON_CORE"])
    'NON_CORE'
    >>> best_status([None]) is None
    True
    """
    ranked = sorted((s for s in statuses if s), key=STATUS_RANK.__getitem__)
    return ranked[0] if ranked else None


def index_reviews(genes_dir: Path) -> dict[str, Path]:
    """UniProt accession -> review file, read from each review's ``id:`` line."""
    index = {}
    for path in sorted(genes_dir.glob("*/*-ai-review.yaml")):
        with path.open() as fh:
            for line in fh:
                if line.startswith("id:"):
                    index[line.split(":", 1)[1].strip().strip("'\"")] = path
                    break
    return index


# ---------------------------------------------------------------------------
# GO-CAM


@dataclass
class GoCamActivity:
    gene_product: str
    qualifier: str
    record: str  # "<model id>|<activity id>"; some models reuse activity ids
    term: str
    occurs_in: list[str]
    participants: list[tuple[str, Optional[str], str]]
    evidence: list[tuple[Optional[str], Optional[str]]]


def fold_isoform(curie: str) -> str:
    """A UniProtKB isoform id folded to its entry; other ids unchanged.

    >>> fold_isoform("UniProtKB:P14618-1"), fold_isoform("FB:FBgn0037526")
    ('UniProtKB:P14618', 'FB:FBgn0037526')
    """
    return curie.split("-")[0] if curie.startswith("UniProtKB:") else curie


def iter_gocam_activities(gocam_dir: Path, wanted: set[str]) -> Iterator[GoCamActivity]:
    """Activities enabled by a gene product in ``wanted``, or by a complex
    with such a member (qualifier ``contributes_to``).

    UniProtKB isoform ids are folded to their entry before matching, and the
    activity names the entry. Models are read only when their text mentions a
    wanted id.
    """
    from ai_gene_review.etl.gocam import load_cached_model

    term_re = re.compile(r"term: (\S+)")
    for path in sorted(gocam_dir.glob("*/*-src.yaml")):
        mentioned = {fold_isoform(t) for t in term_re.findall(path.read_text())}
        if not wanted.intersection(mentioned):
            continue
        model = load_cached_model(path.parent.name, gocam_dir)
        if model is None:
            continue
        molecules = {m.id: m.term for m in model.molecules or []}
        labels = {o.id: o.label for o in model.objects or []}
        for act in model.activities or []:
            eb = act.enabled_by
            if eb is None or act.molecular_function is None:
                continue
            mf = act.molecular_function.term
            if not mf:
                continue
            products: list[tuple[str, str]] = []
            if eb.term and fold_isoform(eb.term) in wanted:
                products.append((fold_isoform(eb.term), "enables"))
            for part in getattr(eb, "has_part", None) or []:
                if part.term and fold_isoform(part.term) in wanted:
                    products.append((fold_isoform(part.term), "contributes_to"))
            if not products:
                continue
            participants = []
            for ma in act.molecular_associations or []:
                role = {HAS_INPUT: "INPUT", HAS_OUTPUT: "OUTPUT"}.get(ma.predicate)
                chem = molecules.get(ma.molecule or "")
                if role and chem and chem.startswith("CHEBI:"):
                    participants.append((chem, labels.get(chem), role))
            occurs = (
                [act.occurs_in.term] if act.occurs_in and act.occurs_in.term else []
            )
            ev = [(e.term, e.reference) for e in act.molecular_function.evidence or []]
            for gp, qual in products:
                yield GoCamActivity(
                    gp, qual, f"{model.id}|{act.id}", mf, occurs, participants, ev
                )


# ---------------------------------------------------------------------------
# Assembly


def term(tid: str, go: dict[str, tuple[str, str]]) -> dict[str, str]:
    label = go.get(tid, (None, None))[0]
    return {"id": tid, "label": label} if label else {"id": tid}


def _support(**kw: Any) -> dict[str, Any]:
    return {k: v for k, v in kw.items() if v is not None and v != ""}


def _add_support(supports: list[dict[str, Any]], sup: dict[str, Any]) -> None:
    if sup not in supports:
        supports.append(sup)


def qualifier_enum(q: str) -> str:
    """Map a GO qualifier to the activity qualifier.

    >>> qualifier_enum("contributes_to"), qualifier_enum("enables")
    ('CONTRIBUTES_TO', 'ENABLES')
    """
    return "CONTRIBUTES_TO" if q == "contributes_to" else "ENABLES"


LOCATION_QUALIFIERS = {
    "located_in": "LOCATED_IN",
    "part_of": "PART_OF",
    "is_active_in": "IS_ACTIVE_IN",
    "colocalizes_with": "COLOCALIZES_WITH",
}


def location_qualifier(q: Optional[str]) -> str:
    """Map a GO cellular-component qualifier to the location qualifier.

    Sources that state no relation (UniProt subcellular location, core-function
    locations) are ``LOCATED_IN``.

    >>> location_qualifier("colocalizes_with"), location_qualifier(None)
    ('COLOCALIZES_WITH', 'LOCATED_IN')
    """
    return LOCATION_QUALIFIERS.get(q or "", "LOCATED_IN")


StatusTable = dict[tuple[str, Optional[str]], Optional[str]]


class GeneBuilder:
    """Accumulates the activities and locations of one gene product."""

    def __init__(self, entry: UniProtEntry, go: dict[str, tuple[str, str]], rhea: Rhea):
        self.entry = entry
        self.go = go
        self.rhea = rhea
        self.activities: dict[tuple[Any, ...], dict[str, Any]] = {}
        self.locations: dict[tuple[str, str], dict[str, Any]] = {}
        self.review: Optional[str] = None
        # (term, qualifier) -> status; qualifier None for review rows that
        # state no qualifier, which judge the term under every qualifier.
        self.mf_status: StatusTable = {}
        self.cc_status: StatusTable = {}

    def activity(
        self,
        reactions: list[str],
        mf: Optional[str],
        qualifier: str,
        ecs: Optional[list[str]] = None,
    ) -> dict[str, Any]:
        key: tuple[Any, ...] = (tuple(reactions), mf, qualifier)
        if not reactions and not mf:
            key += (tuple(ecs or []),)
        if key not in self.activities:
            act: dict[str, Any] = {}
            if mf:
                act["molecular_function"] = term(mf, self.go)
            act.update(reactions=list(reactions), ec_numbers=[], qualifier=qualifier)
            act.update(participants=[], occurs_in=[], support=[])
            self.activities[key] = act
        return self.activities[key]

    def location(self, tid: str, qualifier: str = "LOCATED_IN") -> dict[str, Any]:
        """The location for a term and qualifier; locations with different
        qualifiers are kept apart, as activities are."""
        key = (tid, qualifier)
        if key not in self.locations:
            self.locations[key] = {"term": term(tid, self.go), "support": []}
        return self.locations[key]

    def add_uniprot(self, locations_go: dict[str, list[str]]) -> None:
        acc = self.entry.accession
        stated: set[str] = set()
        for ca in self.entry.activities:
            mf = (
                self.rhea.single_go(ca.reactions[0]) if len(ca.reactions) == 1 else None
            )
            ecs = [f"EC:{ca.ec}"] if ca.ec else []
            stated.update(ecs)
            act = self.activity(ca.reactions, mf, "ENABLES", ecs)
            act.setdefault("_uniprot_ec", set()).update(ecs)
            for eco, ref in ca.evidence or [(None, None)]:
                _add_support(
                    act["support"],
                    _support(
                        source="UNIPROT_CATALYTIC_ACTIVITY",
                        evidence_code=eco,
                        reference=ref,
                        record=f"UniProtKB:{acc} CATALYTIC ACTIVITY: {ca.name}",
                    ),
                )
        # EC numbers in the protein name that no catalytic activity states.
        for ec in self.entry.ecs:
            if f"EC:{ec}" in stated:
                continue
            act = self.activity([], None, "ENABLES", [f"EC:{ec}"])
            act.setdefault("_uniprot_ec", set()).add(f"EC:{ec}")
            _add_support(
                act["support"],
                _support(
                    source="UNIPROT_CATALYTIC_ACTIVITY",
                    record=f"UniProtKB:{acc} protein name EC {ec}",
                ),
            )
        for sl, evs in self.entry.locations:
            for go_id in locations_go.get(sl, []):
                loc = self.location(go_id)
                for eco, ref in evs or [(None, None)]:
                    _add_support(
                        loc["support"],
                        _support(
                            source="UNIPROT_SUBCELLULAR_LOCATION",
                            evidence_code=eco,
                            reference=ref,
                            record=f"UniProtKB:{acc} SUBCELLULAR LOCATION: {sl}",
                        ),
                    )

    def add_goa(self, row: GoaRow, action: Optional[str]) -> None:
        sup = _support(
            source="GOA",
            evidence_code=row.evidence,
            reference=row.reference,
            record=row.record,
            derived_from_uniprot=derived_from_uniprot(row.reference, row.with_from),
            review_action=action,
        )
        if row.aspect == "F":
            act = self.activity(
                self.rhea.reactions_for_go(row.term),
                row.term,
                qualifier_enum(row.qualifier),
            )
            _add_support(act["support"], sup)
        elif row.aspect == "C":
            loc = self.location(row.term, location_qualifier(row.qualifier))
            _add_support(loc["support"], sup)

    def add_gocam(self, ga: GoCamActivity) -> None:
        act = self.activity(
            self.rhea.reactions_for_go(ga.term), ga.term, qualifier_enum(ga.qualifier)
        )
        # Each participant keeps the GO-CAM activity it came from: activities
        # with the same GO term merge here, and their chemicals belong to
        # different reactions.
        for chem, label, role in ga.participants:
            p = _support(chemical=chem, label=label, role=role, record=ga.record)
            if p not in act["participants"]:
                act["participants"].append(p)
        for cc in ga.occurs_in:
            t = term(cc, self.go)
            if t not in act["occurs_in"]:
                act["occurs_in"].append(t)
        for eco, ref in ga.evidence or [(None, None)]:
            _add_support(
                act["support"],
                _support(
                    source="GOCAM",
                    evidence_code=eco,
                    reference=ref,
                    record=ga.record,
                ),
            )

    def add_review(self, path: str, statements: list[ReviewStatement]) -> None:
        self.review = path
        mf: dict[tuple[str, Optional[str]], list[Optional[str]]] = defaultdict(list)
        cc: dict[tuple[str, Optional[str]], list[Optional[str]]] = defaultdict(list)
        for st in statements:
            if st.aspect == "F":
                q = qualifier_enum(st.qualifier) if st.qualifier else None
                mf[(st.term, q)].append(st.status)
            else:
                q = location_qualifier(st.qualifier) if st.qualifier else None
                cc[(st.term, q)].append(st.status)
            if not st.kept:
                continue
            sup = _support(
                source="AIGR_REVIEW",
                evidence_code=st.evidence,
                reference=st.reference,
                record=f"{path}#{st.record}",
                review_action=st.action or "CORE_FUNCTION",
            )
            if st.aspect == "F":
                act = self.activity(
                    self.rhea.reactions_for_go(st.term),
                    st.term,
                    qualifier_enum(st.qualifier),
                )
                _add_support(act["support"], sup)
            else:
                for loc in self.review_locations(st):
                    _add_support(loc["support"], sup)
        self.mf_status = {t: best_status(s) for t, s in mf.items()}
        self.cc_status = {t: best_status(s) for t, s in cc.items()}

    def review_locations(self, st: ReviewStatement) -> list[dict[str, Any]]:
        """The locations a kept review statement supports.

        A statement with a qualifier supports the location under that qualifier.
        One without (a core-function location) supports every location the gene
        already has for the term, other than colocalizes_with, and a located_in
        one only when there is none.
        """
        if st.qualifier:
            return [self.location(st.term, location_qualifier(st.qualifier))]
        existing = [
            loc
            for (tid, qualifier), loc in self.locations.items()
            if tid == st.term and qualifier != "COLOCALIZES_WITH"
        ]
        return existing or [self.location(st.term)]

    def status(self, tid: Optional[str], qualifier: str, table: StatusTable) -> str:
        """The review status of a term under a qualifier."""
        if self.review is None or not tid:
            return "UNREVIEWED"
        judged = [table.get((tid, qualifier)), table.get((tid, None))]
        return best_status(judged) or "UNREVIEWED"

    def build(self) -> dict[str, Any]:
        acts = []
        for act in self.activities.values():
            uniprot_ec = act.pop("_uniprot_ec", None)
            act["ec_numbers"] = (
                sorted(uniprot_ec)
                if uniprot_ec is not None
                else self.rhea.ecs(act["reactions"])
            )
            tid = (act.get("molecular_function") or {}).get("id")
            act["status"] = self.status(tid, act["qualifier"], self.mf_status)
            acts.append({k: v for k, v in act.items() if v not in ([], None)})
        locs = []
        for (tid, qualifier), loc in self.locations.items():
            locs.append(
                {
                    "term": loc["term"],
                    "qualifier": qualifier,
                    "status": self.status(tid, qualifier, self.cc_status),
                    "support": loc["support"],
                }
            )
        rec: dict[str, Any] = {"id": f"UniProtKB:{self.entry.accession}"}
        if self.entry.symbol:
            rec["symbol"] = self.entry.symbol
        if self.entry.gene_ids:
            rec["gene_ids"] = self.entry.gene_ids
        if self.review:
            rec["review"] = self.review
        rec["reviewed"] = self.review is not None
        if acts:
            rec["activities"] = acts
        if locs:
            rec["locations"] = locs
        return rec


GOCAM_PREFIXES = {"FlyBase": "FB", "SGD": "SGD", "PomBase": "PomBase"}


def gocam_product_ids(entry: UniProtEntry) -> list[str]:
    """Ids by which GO-CAM models name this entry's gene product.

    Read from ``gene_ids``, so FlyBase ids added from FlyBase's table count.
    """
    ids = [f"UniProtKB:{entry.accession}"]
    for gid in entry.gene_ids:
        prefix, local = gid.split(":", 1)
        if prefix in GOCAM_PREFIXES:
            ids.append(f"{GOCAM_PREFIXES[prefix]}:{local}")
    return ids


def _git(repo: Path, *args: str) -> Optional[str]:
    res = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True
    )
    return res.stdout.strip() if res.returncode == 0 else None


def git_commit(repo: Path) -> Optional[str]:
    return _git(repo, "rev-parse", "HEAD")


def git_describe(repo: Path) -> Optional[str]:
    """The repository version, e.g. ``v0.1.1-9108-geec1093c8d36`` (``-dirty``
    when the tree has local changes)."""
    return _git(repo, "describe", "--tags", "--always", "--dirty", "--abbrev=12")


@dataclass
class ExportStats:
    goa_rows_unmatched_accession: int = 0
    reviews_unmatched_accession: list[str] = field(default_factory=list)
    gocam_activities: int = 0
    flybase_ids_added: int = 0
    flybase_uniprot_disagreements: int = 0


def build_gene_function_set(
    cfg: TaxonConfig,
    inputs: InputFiles,
    genes_dir: Path,
    gocam_dir: Path,
    sources: Optional[list[dict[str, Any]]] = None,
    repo_root: Optional[Path] = None,
    stats: Optional[ExportStats] = None,
) -> dict[str, Any]:
    """Build the ``GeneFunctionSet`` for one organism from local inputs."""
    stats = stats if stats is not None else ExportStats()
    rhea = Rhea.load(inputs.rhea_directions, inputs.rhea2go, inputs.rhea2ec)
    go = load_go_terms(inputs.go)
    sl_go = load_uniprot_locations(inputs.uniprot_locations)
    entries = load_uniprot(inputs.uniprot, rhea)
    if inputs.flybase_uniprot is not None:
        stats.flybase_ids_added, stats.flybase_uniprot_disagreements = add_gene_ids(
            entries, load_flybase_uniprot(inputs.flybase_uniprot)
        )
    builders = {e.accession: GeneBuilder(e, go, rhea) for e in entries}
    for b in builders.values():
        b.add_uniprot(sl_go)

    # Reviews first, so that GOA supports can carry the review's action.
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    root = repo_root or genes_dir.parent
    actions: dict[tuple[str, str, str, str], set[str]] = defaultdict(set)
    reviewed: dict[str, tuple[str, list[ReviewStatement]]] = {}
    for acc, path in index_reviews(genes_dir).items():
        if acc not in builders:
            stats.reviews_unmatched_accession.append(acc)
            continue
        with path.open() as fh:
            doc = yaml.load(fh, Loader=loader) or {}
        statements = review_statements(doc, go)
        rel = path.resolve().relative_to(root.resolve()) if root else path
        reviewed[acc] = (str(rel), statements)
        for st in statements:
            if st.goa_match and st.action:
                actions[(acc, st.term, st.evidence or "", st.reference or "")].add(
                    st.action
                )

    for row in load_goa(inputs.goa):
        builder = builders.get(row.accession)
        if builder is None:
            stats.goa_rows_unmatched_accession += 1
            continue
        acts = actions.get((row.accession, row.term, row.evidence, row.reference))
        builder.add_goa(row, "|".join(sorted(acts)) if acts else None)

    for acc, (review_path, statements) in reviewed.items():
        builders[acc].add_review(review_path, statements)

    # GO-CAM gene products: prefer reviewed entries when an id maps to several.
    by_id: dict[str, list[UniProtEntry]] = defaultdict(list)
    for e in entries:
        for gid in gocam_product_ids(e):
            by_id[gid].append(e)
    for gid, es in by_id.items():
        if len(es) > 1 and any(e.reviewed for e in es):
            by_id[gid] = [e for e in es if e.reviewed]
    for ga in iter_gocam_activities(gocam_dir, set(by_id)):
        for e in by_id.get(ga.gene_product, []):
            builders[e.accession].add_gocam(ga)
            stats.gocam_activities += 1

    commit = git_commit(root) if root else None
    srcs = list(sources or [])
    for name, path in (
        ("ai-gene-review GO-CAM cache", gocam_dir),
        ("ai-gene-review gene reviews", genes_dir),
    ):
        rec: dict[str, Any] = {"name": name, "url": str(path)}
        if commit:
            rec["version"] = commit
        srcs.append(rec)
    from ai_gene_review._version import __version__

    described = git_describe(root) if root else None
    return {
        "taxon": {"id": f"NCBITaxon:{cfg.taxon}", "label": cfg.label},
        "generated_by": "ai-gene-review export-gene-functions "
        + (described or __version__),
        "generated_on": date.today().isoformat(),
        "sources": srcs,
        "genes": [builders[a].build() for a in sorted(builders)],
    }


def summarize(gfs: dict[str, Any]) -> dict[str, Any]:
    """Counts of genes, activities, locations and supports by source.

    >>> summarize({"genes": [{"id": "x", "activities": [{"support": [
    ...     {"source": "GOA"}, {"source": "GOA"}]}], "locations": []}]})
    {'genes': 1, 'genes_with_activities': 1, 'genes_reviewed': 0, 'activities': 1, 'locations': 0, 'activity_supports': {'GOA': 2}, 'location_supports': {}, 'activity_status': {'None': 1}, 'location_status': {}}
    """
    act_src: dict[str, int] = defaultdict(int)
    loc_src: dict[str, int] = defaultdict(int)
    act_status: dict[str, int] = defaultdict(int)
    loc_status: dict[str, int] = defaultdict(int)
    n_act = n_loc = with_act = reviewed = 0
    for g in gfs["genes"]:
        acts = g.get("activities") or []
        locs = g.get("locations") or []
        with_act += bool(acts)
        reviewed += "review" in g
        n_act += len(acts)
        n_loc += len(locs)
        for a in acts:
            act_status[str(a.get("status"))] += 1
            for s in a.get("support") or []:
                act_src[s["source"]] += 1
        for loc in locs:
            loc_status[str(loc.get("status"))] += 1
            for s in loc.get("support") or []:
                loc_src[s["source"]] += 1
    return {
        "genes": len(gfs["genes"]),
        "genes_with_activities": with_act,
        "genes_reviewed": reviewed,
        "activities": n_act,
        "locations": n_loc,
        "activity_supports": dict(sorted(act_src.items())),
        "location_supports": dict(sorted(loc_src.items())),
        "activity_status": dict(sorted(act_status.items())),
        "location_status": dict(sorted(loc_status.items())),
    }


def write_gene_function_set(gfs: dict[str, Any], output: Path) -> None:
    """Write as JSON when ``output`` ends in ``.json``, else as YAML."""
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w") as fh:
        if output.suffix == ".json":
            json.dump(gfs, fh, indent=1)
        else:
            dumper = getattr(yaml, "CSafeDumper", yaml.SafeDumper)
            yaml.dump(gfs, fh, Dumper=dumper, sort_keys=False, allow_unicode=True)


def export_gene_functions(
    taxon: int,
    output: Path,
    cache_dir: Path = DEFAULT_CACHE_DIR,
    genes_root: Path = Path("genes"),
    gocam_dir: Path = Path("gocams"),
    refresh: bool = False,
) -> dict[str, Any]:
    """Fetch inputs, build and write the set for ``taxon``; return a summary."""
    cfg = TAXA[taxon]
    inputs, sources = fetch_inputs(cfg, cache_dir, refresh)
    stats = ExportStats()
    gfs = build_gene_function_set(
        cfg,
        inputs,
        genes_root / cfg.genes_dir,
        gocam_dir,
        sources=sources,
        repo_root=genes_root.resolve().parent,
        stats=stats,
    )
    write_gene_function_set(gfs, output)
    summary = summarize(gfs)
    summary["goa_rows_skipped_no_uniprot_entry"] = stats.goa_rows_unmatched_accession
    summary["reviews_skipped_no_uniprot_entry"] = len(stats.reviews_unmatched_accession)
    summary["gocam_activity_assignments"] = stats.gocam_activities
    if cfg.flybase_table:
        summary["genes_gaining_flybase_id"] = stats.flybase_ids_added
        summary["flybase_uniprot_disagreements"] = stats.flybase_uniprot_disagreements
    return summary
