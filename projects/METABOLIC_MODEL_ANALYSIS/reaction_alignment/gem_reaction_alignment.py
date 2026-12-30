#!/usr/bin/env python3
"""Reaction-level alignment of genome-scale metabolic models with gene annotations.

For every gene in a model's gene rules, the reactions the model assigns to it
are compared with the reactions its annotations name. Annotations come from
three sources, each turned into a set of Rhea reactions:

* ``uniprot``: the Rhea reactions in the UniProt catalytic-activity comments.
* ``go``: GO molecular-function annotations (QuickGO), mapped to Rhea through
  rhea2go. ``go_independent`` drops the rows GO derives from UniProt's EC and
  Rhea annotations (GO_REF:0000003 EC2GO, GO_REF:0000116 Rhea2GO).
* ``aigr``: the AI Gene Review assessment of the gene, where one exists:
  accepted and kept terms, replacement terms of MODIFY rows, NEW terms and
  core functions, again mapped through rhea2go.

Each model reaction is matched against the source's reactions at the first of
these levels that succeeds:

``RHEA``
    the model reaction carries a Rhea cross-reference that is the same reaction,
    or a parent or child in Rhea's is_a hierarchy.
``MNXR``
    the model reaction and an annotated reaction map to the same MetaNetX
    reaction.
``CHEMICAL``
    the same compounds on each side, after mapping both to MetaNetX compounds
    and ChEBI, treating protonation states, tautomers and stereo or anomer
    variants as the same compound, and ignoring H+, water, compartments,
    stoichiometric coefficients and direction. For transport reactions the
    transported compounds must also agree.
``CHEMICAL_CLASS`` and ``CHEMICAL_LOOSE``
    as CHEMICAL, but some compounds pair only through a ChEBI class (a specific
    lipid and the generic Rhea compound) or only by formula. See
    ``Reference.chem_match``.
``CHEMICAL_PARTIAL``
    at least half of the non-currency compounds are shared (Jaccard >= 0.5).
``EC``
    no reaction-level match, but a full four-part EC number is shared.
``NONE``
    nothing matches.

The levels down to CHEMICAL_LOOSE count as a match. Usage::

    uv run python projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/gem_reaction_alignment.py \
        --cache-dir ~/.cache/gem-reaction-alignment

Downloads go to ``--cache-dir``; results are written as YAML to ``--out-dir``.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import re
import sys
import urllib.parse
import urllib.request
from collections import ChainMap, Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, MutableMapping

import typer
import yaml

REPO = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent

MNX_VERSION = "4.5"
MNX_BASE = f"https://www.metanetx.org/ftp/{MNX_VERSION}"
RHEA_BASE = "https://ftp.expasy.org/databases/rhea/tsv"
BIGG_BASE = "http://bigg.ucsd.edu/static/models"
IRP911_ESM = (
    "https://static-content.springer.com/esm/art%3A10.1186%2F1752-0509-5-189/"
    "MediaObjects/12918_2011_782_MOESM{n}_ESM.XLSX"
)

# GO_REF ids for GO annotations derived from UniProt's own EC/Rhea annotations.
DERIVED_GO_REFS = {"GO_REF:0000003", "GO_REF:0000116"}

# Compounds ignored altogether (H+, water) and compounds treated as currency
# metabolites when scoring partial chemical overlap. ChEBI ids, mapped to
# MetaNetX at load time.
IGNORED_CHEBI = {"15378", "15377"}
CURRENCY_CHEBI = {
    "30616",  # ATP
    "456216",  # ADP
    "456215",  # AMP
    "33019",  # diphosphate
    "43474",  # phosphate
    "57540",  # NAD+
    "57945",  # NADH
    "58349",  # NADP+
    "57783",  # NADPH
    "16526",  # CO2
    "57287",  # CoA
    "15379",  # O2
    "28938",  # NH4+
    "16240",  # H2O2
    "17544",  # hydrogencarbonate
}

MATCH_LEVELS = [
    "RHEA",
    "MNXR",
    "CHEMICAL",
    "CHEMICAL_CLASS",
    "CHEMICAL_LOOSE",
    "CHEMICAL_PARTIAL",
    "EC",
    "NONE",
    "UNMAPPED",
]
MATCHED = {"RHEA", "MNXR", "CHEMICAL", "CHEMICAL_CLASS", "CHEMICAL_LOOSE"}
# Compound relations, strongest first.
RELATIONS = ["SAME", "ISOMER", "CLASS", "FORMULA", "UNRESOLVED"]
CHEBI_URL = "https://ftp.ebi.ac.uk/pub/databases/chebi/ontology/chebi_core.obo.gz"
CHEBI_NAMES_URL = "https://ftp.ebi.ac.uk/pub/databases/chebi/flat_files/names.tsv.gz"
# ChEBI links treated as "same compound": conjugate acid/base and tautomer.
CHEBI_LATERAL = {"RO:0018033", "RO:0018034", "RO:0018036"}

SOURCES = ["uniprot", "go", "go_independent", "aigr"]


@dataclass(frozen=True)
class OrganismConfig:
    model: str
    organism: str
    taxon: int
    genes_dir: str
    reviewed_only: bool = False


ORGANISMS = {
    "iML1515": OrganismConfig(
        "iML1515", "Escherichia coli K-12 MG1655", 83333, "ECOLI"
    ),
    "iMM904": OrganismConfig(
        "iMM904", "Saccharomyces cerevisiae S288C", 559292, "yeast"
    ),
    "Recon3D": OrganismConfig(
        "Recon3D", "Homo sapiens", 9606, "human", reviewed_only=True
    ),
    "iRP911": OrganismConfig("iRP911", "Methylorubrum extorquens AM1", 272630, "METEA"),
}


class NoAliasDumper(yaml.SafeDumper):
    def ignore_aliases(self, data: Any) -> bool:
        return True


# ---------------------------------------------------------------------------
# Downloads


# Files used in this run: path -> source URL. Reported in summary.yaml.
FETCHED: dict[Path, str] = {}
# Re-download even when a cached copy exists (``--refresh``).
REFRESH = False
RECORDED_HEADERS = (
    "Last-Modified",
    "ETag",
    "X-UniProt-Release",
    "X-UniProt-Release-Date",
)


def sidecar(dest: Path) -> Path:
    """Where the provenance of a downloaded file is kept.

    >>> sidecar(Path("/c/rhea2go.tsv")).name
    'rhea2go.tsv.source.yaml'
    """
    return dest.with_name(dest.name + ".source.yaml")


def download(
    url: str,
    dest: Path,
    keep_line: Any = None,
    headers: dict[str, str] | None = None,
) -> Path:
    """Download ``url`` to ``dest`` unless a cached copy exists.

    The file is written under a temporary name and renamed only when complete,
    so an interrupted download is never mistaken for a cached file. The URL,
    retrieval time, size, SHA-256 and the server's release headers are written
    to a ``.source.yaml`` sidecar. ``keep_line`` optionally filters and rewrites
    text lines (used to slim the MetaNetX tables).
    """
    FETCHED[dest] = url
    if dest.exists() and dest.stat().st_size > 0 and not REFRESH:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading {url}", file=sys.stderr)
    req = urllib.request.Request(
        url, headers={"User-Agent": "gem-reaction-alignment", **(headers or {})}
    )
    part = dest.with_name(dest.name + ".part")
    digest = hashlib.sha256()
    with urllib.request.urlopen(req) as resp, part.open("wb") as out:
        meta = {h: resp.headers[h] for h in RECORDED_HEADERS if resp.headers.get(h)}
        if keep_line is None:
            while chunk := resp.read(1 << 20):
                digest.update(chunk)
                out.write(chunk)
        else:
            for raw in resp:
                line = keep_line(raw.decode("utf-8"))
                if line is not None:
                    data = line.encode("utf-8")
                    digest.update(data)
                    out.write(data)
    part.replace(dest)
    record = {
        "url": url,
        "retrieved": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bytes": dest.stat().st_size,
        "sha256": digest.hexdigest(),
        **({"filtered": True} if keep_line is not None else {}),
        **({"headers": meta} if meta else {}),
    }
    sidecar(dest).write_text(yaml.safe_dump(record, sort_keys=False))
    return dest


def file_provenance(path: Path, url: str) -> dict[str, Any]:
    """The sidecar record of a cached file, or what can be read from the file."""
    side = sidecar(path)
    if side.exists():
        return {"file": path.name, **yaml.safe_load(side.read_text())}
    mtime = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
    record = {
        "url": url,
        "retrieved": "unrecorded; cached before provenance was kept "
        f"(file modified {mtime.strftime('%Y-%m-%dT%H:%M:%SZ')})",
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }
    side.write_text(yaml.safe_dump(record, sort_keys=False))
    return {"file": path.name, **record}


def fetch(url: str, dest: Path) -> Path:
    """Download ``url`` to ``dest`` once; later calls reuse the file."""
    return download(url, dest)


def fetch_chem_xref_slim(cache: Path) -> Path:
    """Keep only the ChEBI, KEGG compound and BiGG rows of MetaNetX chem_xref."""
    keep = ("chebi:", "kegg.compound:", "bigg.metabolite:", "rheaG:", "rheaP:")

    def slim(line: str) -> str | None:
        if not line.startswith(keep):
            return None
        cols = line.split("\t")
        return f"{cols[0]}\t{cols[1]}\n"

    return download(
        f"{MNX_BASE}/chem_xref.tsv", cache / "mnx45_chem_xref_slim.tsv", slim
    )


def fetch_chem_prop_slim(cache: Path) -> Path:
    """Keep id, formula and charge from MetaNetX chem_prop."""

    def slim(line: str) -> str | None:
        if line.startswith("#"):
            return None
        cols = line.split("\t")
        return f"{cols[0]}\t{cols[3]}\t{cols[4]}\n"

    return download(
        f"{MNX_BASE}/chem_prop.tsv", cache / "mnx45_chem_prop_slim.tsv", slim
    )


def fetch_uniprot(cache: Path, cfg: OrganismConfig) -> Path:
    query = f"organism_id:{cfg.taxon}"
    if cfg.reviewed_only:
        query += " AND reviewed:true"
    params = urllib.parse.urlencode(
        {
            "query": query,
            "fields": "accession,gene_oln,gene_primary,xref_geneid,ec,rhea",
            "format": "tsv",
        }
    )
    return fetch(
        f"https://rest.uniprot.org/uniprotkb/stream?{params}",
        cache / f"uniprot_{cfg.taxon}.tsv",
    )


def fetch_goa(cache: Path, cfg: OrganismConfig) -> Path:
    params = urllib.parse.urlencode(
        {
            "taxonId": cfg.taxon,
            "taxonUsage": "exact",
            "aspect": "molecular_function",
            "geneProductType": "protein",
            "selectedFields": "geneProductId,symbol,qualifier,goId,evidenceCode,reference",
            "downloadLimit": 2000000,
        }
    )
    return download(
        f"https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?{params}",
        cache / f"goa_{cfg.taxon}_mf.tsv",
        headers={"Accept": "text/tsv"},
    )


# ---------------------------------------------------------------------------
# Parsing helpers


def parse_mnx_equation(eq: str) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """Parse a MetaNetX equation into (compound, compartment) pairs per side.

    >>> parse_mnx_equation("1 chebi:30616@rheaC:comp + 2 chebi:15378@rheaC:in <?> 1 chebi:15378@rheaC:out")
    ([('chebi:30616', 'comp'), ('chebi:15378', 'in')], [('chebi:15378', 'out')])
    >>> parse_mnx_equation(" = ")
    ([], [])
    """
    parts = re.split(r"\s(?:<\?>|-->|<--|<=>|=)\s", f" {eq} ", maxsplit=1)
    sides: list[list[tuple[str, str]]] = []
    for side in parts:
        items = []
        for term in side.split(" + "):
            term = term.strip()
            if not term:
                continue
            species = term.split()[-1]
            cpd, _, comp = species.partition("@")
            items.append((cpd, comp.split(":")[-1]))
        sides.append(items)
    while len(sides) < 2:
        sides.append([])
    return sides[0], sides[1]


def parse_gpr(rule: str) -> ast.AST | None:
    """Parse a gene rule into a Python AST with genes as quoted strings.

    Gene ids are not always valid identifiers (Recon3D uses ``2539_AT1``), so
    each one is quoted before parsing.

    >>> tree = parse_gpr("(2539_AT1 or b0001) and b0002")
    >>> sorted(gpr_genes(tree))
    ['2539_AT1', 'b0001', 'b0002']
    >>> parse_gpr("") is None
    True
    """
    rule = rule.strip()
    if not rule:
        return None
    tokens = re.findall(r"\(|\)|[^\s()]+", rule)
    out = []
    for tok in tokens:
        low = tok.lower()
        if tok in "()" or low in ("and", "or"):
            out.append(low if low in ("and", "or") else tok)
        else:
            out.append(repr(tok))
    return ast.parse(" ".join(out), mode="eval").body


def gpr_genes(node: ast.AST | None) -> set[str]:
    if node is None:
        return set()
    return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant)}


def complex_partners(node: ast.AST | None, gene: str) -> set[str]:
    """Genes joined to ``gene`` by an ``and`` (subunits of the same complex).

    >>> sorted(complex_partners(parse_gpr("(a and b) or (c and d)"), "a"))
    ['b']
    >>> sorted(complex_partners(parse_gpr("a or b"), "a"))
    []
    """
    partners: set[str] = set()
    if node is None:
        return partners
    for n in ast.walk(node):
        if isinstance(n, ast.BoolOp) and isinstance(n.op, ast.And):
            members = [gpr_genes(v) for v in n.values]
            if any(gene in m for m in members):
                for m in members:
                    if gene not in m:
                        partners |= m
    return partners


def ec_full(ecs: Iterable[str]) -> set[str]:
    """Keep complete four-part EC numbers.

    >>> sorted(ec_full(["1.1.1.1", "2.7.1.-", " 3.5.1.9 "]))
    ['1.1.1.1', '3.5.1.9']
    """
    return {e.strip() for e in ecs if re.fullmatch(r"\d+\.\d+\.\d+\.\d+", e.strip())}


def ec_category(model_ecs: set[str], uniprot_ecs: set[str]) -> str:
    """The EC-string comparison used before this analysis.

    >>> ec_category({"1.1.1.1"}, {"1.1.1.1"})
    'EXACT'
    >>> ec_category({"1.1.1.2"}, {"1.1.1.1"})
    'SAME_CLASS_EC_DIFF'
    >>> ec_category({"5.3.3.1"}, {"1.1.1.170"})
    'CLASS_CHANGE'
    >>> ec_category(set(), {"1.1.1.1"})
    'GEM_MISSING_EC'
    """
    if not model_ecs and not uniprot_ecs:
        return "NO_EC_EITHER"
    if not model_ecs:
        return "GEM_MISSING_EC"
    if not uniprot_ecs:
        return "UNIPROT_MISSING_EC"
    if model_ecs & uniprot_ecs:
        return "EXACT"
    if {e.split(".")[0] for e in model_ecs} & {e.split(".")[0] for e in uniprot_ecs}:
        return "SAME_CLASS_EC_DIFF"
    return "CLASS_CHANGE"


def norm_name(name: str) -> str:
    """Normalise a compound name for exact lookup.

    >>> norm_name("D-glyceraldehyde-3-phosphate") == norm_name("D-glyceraldehyde 3-phosphate")
    True
    """
    return re.sub(r"[^a-z0-9]", "", name.lower())


def neutral_formula(formula: str, charge: str) -> str | None:
    """Formula with hydrogens adjusted to charge 0, so protonation states compare equal.

    >>> neutral_formula("C5H9O8P", "-2")
    'C5H11O8P'
    >>> neutral_formula("C5H11O8P", "0")
    'C5H11O8P'
    >>> neutral_formula("", "0") is None
    True
    """
    if not formula or not re.fullmatch(r"(?:[A-Z][a-z]?\d*)+", formula):
        return None
    try:
        q = int(charge or 0)
    except ValueError:
        return None
    counts: dict[str, int] = {}
    order: list[str] = []
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        if el not in counts:
            order.append(el)
            counts[el] = 0
        counts[el] += int(n) if n else 1
    if "H" not in counts:
        order.append("H")
        counts["H"] = 0
    counts["H"] -= q
    return "".join(
        f"{el}{counts[el] if counts[el] != 1 else ''}" for el in order if counts[el] > 0
    )


# ---------------------------------------------------------------------------
# Reference data: MetaNetX and Rhea


@dataclass
class Signature:
    """Compounds of a reaction with compartments removed."""

    left: frozenset[str]
    right: frozenset[str]
    transported: frozenset[str]
    complete: bool

    def key(self) -> tuple[frozenset[str], frozenset[str], frozenset[str]]:
        a, b = sorted([self.left, self.right], key=lambda s: sorted(s))
        return (a, b, self.transported)

    def compounds(self) -> frozenset[str]:
        return self.left | self.right | self.transported


def make_signature(
    left: list[tuple[str | None, str]],
    right: list[tuple[str | None, str]],
    ignored: set[str],
) -> Signature:
    """Build a compartment-free signature from mapped (compound, compartment) pairs.

    A compound present on both sides in different compartments is transported.

    >>> s = make_signature([("A", "out"), ("ATP", "in")], [("A", "in"), ("ADP", "in")], set())
    >>> sorted(s.transported), sorted(s.left), sorted(s.right)
    (['A'], ['ATP'], ['ADP'])
    """
    complete = all(c is not None for c, _ in left + right)
    lc = {c: comp for c, comp in left if c and c not in ignored}
    rc = {c: comp for c, comp in right if c and c not in ignored}
    transported = frozenset(c for c in lc if c in rc and lc[c] != rc[c])
    both = set(lc) & set(rc)
    return Signature(
        frozenset(set(lc) - both),
        frozenset(set(rc) - both),
        transported,
        complete,
    )


def load_chebi(path: Path) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    """Read is_a parents and lateral (conjugate, tautomer) links from ChEBI OBO."""
    import gzip

    parents: dict[str, set[str]] = defaultdict(set)
    lateral: dict[str, set[str]] = defaultdict(set)
    cur = None
    with gzip.open(path, "rt") as fh:
        for line in fh:
            if line.startswith("[Term]"):
                cur = None
            elif line.startswith("id: CHEBI:"):
                cur = line[4:].strip()
            elif cur and line.startswith("is_a: CHEBI:"):
                parents[cur].add(line.split()[1])
            elif cur and line.startswith("relationship: "):
                rel, target = line.split()[1:3]
                if rel in CHEBI_LATERAL and target.startswith("CHEBI:"):
                    lateral[cur].add(target)
                    lateral[target].add(cur)
    return parents, lateral


def pair_sides(xs: Iterable[str], ys: Iterable[str], relation: Any) -> set[str] | None:
    """Pair the compounds of two reaction sides one to one.

    Compounds on one side that are forms of each other (SAME or ISOMER: anomers,
    protonation states) are grouped first, because coefficients are not kept: a
    trehalase writes "2 glucose" where Rhea writes alpha- plus beta-D-glucose.
    The groups must then pair one to one. Returns the relations used by such a
    pairing, preferring the strongest relations, or None. Two different
    specific compounds can therefore never both pair with one generic compound.

    >>> def rel(a, b):
    ...     if a == b:
    ...         return "SAME"
    ...     if a == "glc" and b in ("a-glc", "b-glc") or b == "glc" and a in ("a-glc", "b-glc"):
    ...         return "ISOMER"
    ...     return "CLASS" if b == "lipid" else None
    >>> sorted(pair_sides({"A", "PA16"}, {"A", "lipid"}, rel))
    ['CLASS', 'SAME']
    >>> pair_sides({"PA16", "PA18"}, {"lipid"}, rel) is None
    True
    >>> pair_sides({"PA16", "PA18"}, {"lipid", "B"}, rel) is None
    True
    >>> sorted(pair_sides({"glc"}, {"a-glc", "b-glc"}, rel))
    ['ISOMER']
    """

    forms = ("SAME", "ISOMER")

    def groups(items: Iterable[str], other: Iterable[str]) -> list[list[str]]:
        # Two compounds are one group if they are forms of each other, or both
        # forms of one compound on the other side (alpha- and beta-glucose
        # against glucose).
        other = list(other)

        def together(a: str, b: str) -> bool:
            return relation(a, b) in forms or any(
                relation(a, o) in forms and relation(b, o) in forms for o in other
            )

        out: list[list[str]] = []
        for x in sorted(items):
            for g in out:
                if any(together(x, y) for y in g):
                    g.append(x)
                    break
            else:
                out.append([x])
        return out

    xs, ys = list(xs), list(ys)
    gx, gy = groups(xs, ys), groups(ys, xs)
    if len(gx) != len(gy):
        return None
    rels: dict[tuple[int, int], list[str]] = {
        (i, j): [r for r in (relation(x, y) for x in a for y in b) if r]
        for i, a in enumerate(gx)
        for j, b in enumerate(gy)
    }
    for limit in range(len(RELATIONS)):
        allowed = set(RELATIONS[: limit + 1])
        partner: dict[int, int] = {}  # group in ys -> group in xs

        def augment(i: int, seen: set[int]) -> bool:
            for j in range(len(gy)):
                if j not in seen and allowed & set(rels[(i, j)]):
                    seen.add(j)
                    if j not in partner or augment(partner[j], seen):
                        partner[j] = i
                        return True
            return False

        if all(augment(i, set()) for i in range(len(gx))):
            return {
                min((r for r in rels[(i, j)] if r in allowed), key=RELATIONS.index)
                for j, i in partner.items()
            }
    return None


class Reference:
    """MetaNetX and Rhea lookups shared by all models."""

    def __init__(self, cache: Path) -> None:
        reac_xref = fetch(f"{MNX_BASE}/reac_xref.tsv", cache / "mnx45_reac_xref.tsv")
        chem_xref = fetch_chem_xref_slim(cache)
        directions = fetch(
            f"{RHEA_BASE}/rhea-directions.tsv", cache / "rhea-directions.tsv"
        )
        rhea2go = fetch(f"{RHEA_BASE}/rhea2go.tsv", cache / "rhea2go.tsv")
        rhea2ec = fetch(f"{RHEA_BASE}/rhea2ec.tsv", cache / "rhea2ec.tsv")
        relationships = fetch(
            f"{RHEA_BASE}/rhea-relationships.tsv", cache / "rhea-relationships.tsv"
        )

        self.chem: dict[str, str] = {}
        with chem_xref.open() as fh:
            for line in fh:
                src, mnxm = line.rstrip("\n").split("\t")
                self.chem[src] = mnxm
        base_formula: dict[str, str] = {}
        with fetch_chem_prop_slim(cache).open() as fh:
            for line in fh:
                mnxm, formula, charge = (line.rstrip("\n").split("\t") + ["", ""])[:3]
                nf = neutral_formula(formula, charge)
                if nf:
                    base_formula[mnxm] = nf
        isom = fetch(f"{MNX_BASE}/chem_isom.tsv", cache / "mnx45_chem_isom.tsv")
        isom_parents: dict[str, set[str]] = defaultdict(set)
        with isom.open() as fh:
            for line in fh:
                if line.startswith("#"):
                    continue
                parent, child = line.split("\t")[:2]
                isom_parents[child].add(parent)
        # compound -> every isomeric ancestor and descendant (stereo/anomer variants)
        self.isom_related: dict[str, set[str]] = defaultdict(set)
        for child in list(isom_parents):
            stack, seen = list(isom_parents[child]), set()
            while stack:
                p = stack.pop()
                if p not in seen:
                    seen.add(p)
                    stack.extend(isom_parents.get(p, ()))
            for p in seen:
                self.isom_related[child].add(p)
                self.isom_related[p].add(child)
        base_chebi: dict[str, set[str]] = defaultdict(set)
        for src, mnxm in self.chem.items():
            if src.startswith("chebi:"):
                base_chebi[mnxm].add("CHEBI:" + src.split(":", 1)[1])
        # Formulas and ChEBI ids from MetaNetX, plus a per-model layer for what a
        # model adds for its own compounds (see ``start_model``).
        self._base_formula = base_formula
        self._base_chebi = dict(base_chebi)
        self.formula: MutableMapping[str, str] = ChainMap({}, self._base_formula)
        self.mnx_chebi: MutableMapping[str, set[str]] = ChainMap({}, self._base_chebi)
        self.chebi_parents, self.chebi_lateral = load_chebi(
            fetch(CHEBI_URL, cache / "chebi_core.obo.gz")
        )
        self.cache = cache
        self._names: dict[str, set[str]] | None = None  # normalised name -> ChEBI ids
        self.last_resolution = ""
        self._eq: dict[str, frozenset[str]] = {}
        self._up: dict[str, frozenset[str]] = {}
        self.ignored = {self.chem[f"chebi:{c}"] for c in IGNORED_CHEBI}
        self.currency = {self.chem[f"chebi:{c}"] for c in CURRENCY_CHEBI}

        self.master: dict[str, str] = {}
        with directions.open() as fh:
            next(fh)
            for line in fh:
                ids = line.split()
                for i in ids:
                    self.master[i] = ids[0]

        self.bigg_mnxr: dict[str, str] = {}
        self.rhea_mnxr: dict[str, str] = {}
        self.rhea_eq: dict[str, str] = {}
        with reac_xref.open() as fh:
            for line in fh:
                if line.startswith("#"):
                    continue
                cols = line.rstrip("\n").split("\t")
                src, mnxr = cols[0], cols[1]
                desc = cols[2] if len(cols) > 2 else ""
                if src.startswith("bigg.reaction:") and mnxr != "EMPTY":
                    self.bigg_mnxr[src.split(":", 1)[1]] = mnxr
                elif src.startswith("rhea:"):
                    rid = src.split(":", 1)[1]
                    if rid == self.master.get(rid, rid):
                        if mnxr != "EMPTY":
                            self.rhea_mnxr[rid] = mnxr
                        self.rhea_eq[rid] = desc.split("||")[-1]

        self.go2rhea: dict[str, set[str]] = defaultdict(set)
        with rhea2go.open() as fh:
            next(fh)
            for row in csv.reader(fh, delimiter="\t"):
                self.go2rhea[row[3]].add(row[2])

        self.rhea_ec: dict[str, set[str]] = defaultdict(set)
        with rhea2ec.open() as fh:
            next(fh)
            for row in csv.reader(fh, delimiter="\t"):
                self.rhea_ec[row[2]].add(row[3])

        parents: dict[str, set[str]] = defaultdict(set)
        with relationships.open() as fh:
            next(fh)
            for row in csv.reader(fh, delimiter="\t"):
                if row[1] == "is_a":
                    parents[self.norm_rhea(row[0])].add(self.norm_rhea(row[2]))
        self.rhea_related: dict[str, set[str]] = defaultdict(set)
        for child in list(parents):
            stack, seen = list(parents[child]), set()
            while stack:
                p = stack.pop()
                if p in seen:
                    continue
                seen.add(p)
                stack.extend(parents.get(p, ()))
            for p in seen:
                self.rhea_related[child].add(p)
                self.rhea_related[p].add(child)

        self._rhea_sig: dict[str, Signature] = {}

    def start_model(self) -> None:
        """Discard what the previous model added, so results do not depend on
        the order in which models are aligned."""
        self.formula = ChainMap({}, self._base_formula)
        self.mnx_chebi = ChainMap({}, self._base_chebi)
        self._eq.clear()
        self._up.clear()

    def chebi_by_name(self, name: str) -> set[str]:
        """ChEBI ids whose name or synonym equals ``name``.

        Model-specific qualifiers are tried away too: "Phosphatidylinositol
        4,5-bisphosphate (Homo sapiens)" is looked up with and without the
        parenthesis. More than three hits counts as ambiguous.
        """
        if self._names is None:
            import gzip

            hits: dict[str, set[str]] = defaultdict(set)
            path = fetch(CHEBI_NAMES_URL, self.cache / "chebi_names.tsv.gz")
            with gzip.open(path, "rt") as fh:
                for row in csv.DictReader(fh, delimiter="\t"):
                    hits[norm_name(row["ascii_name"] or row["name"])].add(
                        f"CHEBI:{row['compound_id']}"
                    )
            self._names = hits
        variants = [
            name,
            re.sub(r"\s*\((?:homo sapiens|human)[^)]*\)\s*$", "", name, flags=re.I),
        ]
        for v in variants:
            found = self._names.get(norm_name(v), set())
            if 0 < len(found) <= 3:
                return set(found)
        return set()

    def informative(self, mnxm: str | None) -> bool:
        """A MetaNetX compound with a structure-level identity (ChEBI or formula)."""
        return bool(mnxm) and (bool(self.mnx_chebi.get(mnxm)) or mnxm in self.formula)  # type: ignore[arg-type]

    def resolve_compound(
        self,
        xrefs: list[str],
        name: str,
        formula: str | None,
        fallback_id: str,
    ) -> str:
        """Map a model compound to a MetaNetX compound.

        Tries each cross-reference in turn, preferring one that has a ChEBI
        identity or formula over MetaNetX's structure-less model-specific
        entries; then an exact ChEBI name; then keeps the model's own id. The
        model's formula fills in a missing formula. ``last_resolution`` records
        which route was used.
        """
        hits = [self.chem[x] for x in xrefs if x in self.chem]
        mnxm = next((h for h in hits if self.informative(h)), None)
        self.last_resolution = "xref"
        if mnxm is None and name:
            chebis = self.chebi_by_name(name)
            if chebis:
                # sorted: a set's order follows PYTHONHASHSEED, which made the
                # choice (and Recon3D's results) vary from run to run
                named = [
                    self.chem[f"chebi:{c.split(':')[1]}"]
                    for c in sorted(chebis)
                    if f"chebi:{c.split(':')[1]}" in self.chem
                ]
                mnxm = named[0] if named else (hits[0] if hits else fallback_id)
                self.add_chebi(mnxm, chebis)
                self.last_resolution = "name"
        if mnxm is None:
            mnxm = hits[0] if hits else fallback_id
            self.last_resolution = "xref_without_structure" if hits else "model_only"
        if formula and mnxm not in self.formula:
            self.formula[mnxm] = formula
            if self.last_resolution in ("xref_without_structure", "model_only"):
                self.last_resolution += "_with_formula"
        return mnxm

    def add_chebi(self, mnxm: str, chebis: Iterable[str]) -> None:
        """Add ChEBI ids a model gives for a compound that MetaNetX lacks."""
        new = {"CHEBI:" + c.split(":")[-1] for c in chebis} - self.mnx_chebi.get(
            mnxm, set()
        )
        if new:
            self.mnx_chebi[mnxm] = set(self.mnx_chebi.get(mnxm, set())) | new
            self._eq.pop(mnxm, None)
            self._up.pop(mnxm, None)

    def _equivalents(self, m: str) -> frozenset[str]:
        """ChEBI ids of a MetaNetX compound plus its conjugate acids/bases and tautomers."""
        if m not in self._eq:
            stack, seen = list(self.mnx_chebi.get(m, ())), set()
            while stack:
                c = stack.pop()
                if c not in seen:
                    seen.add(c)
                    stack.extend(self.chebi_lateral.get(c, ()))
            self._eq[m] = frozenset(seen)
        return self._eq[m]

    def _ancestors(self, m: str) -> frozenset[str]:
        """Every ChEBI class above the compound (is_a, crossing lateral links)."""
        if m not in self._up:
            stack, seen = list(self._equivalents(m)), set()
            while stack:
                c = stack.pop()
                if c in seen:
                    continue
                seen.add(c)
                stack.extend(self.chebi_parents.get(c, ()))
                stack.extend(self.chebi_lateral.get(c, ()))
            self._up[m] = frozenset(seen)
        return self._up[m]

    def relation(self, a: str, b: str) -> str | None:
        """How two MetaNetX compounds relate.

        SAME (identical id), ISOMER (MetaNetX stereo/anomer variants, or ChEBI
        conjugate acid/base and tautomer forms), CLASS (one is a ChEBI subclass
        of the other: a specific lipid and the generic Rhea compound), FORMULA
        (same neutral formula: ring and open-chain forms, polymer
        representations), UNRESOLVED (neither has a formula or ChEBI link:
        generic proteins and polymers), or None.
        """
        if a == b:
            return "SAME"
        if b in self.isom_related.get(a, ()) or (
            self._equivalents(a) & self._equivalents(b)
        ):
            return "ISOMER"
        if (self._equivalents(b) & self._ancestors(a)) or (
            self._equivalents(a) & self._ancestors(b)
        ):
            return "CLASS"
        fa, fb = self.formula.get(a), self.formula.get(b)
        if fa and fa == fb:
            return "FORMULA"
        if (
            not fa
            and not fb
            and not self.mnx_chebi.get(a)
            and not self.mnx_chebi.get(b)
        ):
            return "UNRESOLVED"
        return None

    def _sides_match(self, xs: frozenset[str], ys: frozenset[str]) -> set[str] | None:
        """Relations used if the two sides pair compound for compound."""
        return pair_sides(xs, ys, self.relation)

    def chem_match(self, a: Signature, b: Signature) -> str | None:
        """Compare two reactions compound by compound, in either direction.

        CHEMICAL if every compound pairs as SAME or ISOMER; CHEMICAL_CLASS if
        some pair only through a ChEBI class; CHEMICAL_LOOSE if some pair only by
        formula or as unresolved generics, provided at least one non-currency
        compound pairs as SAME, ISOMER or CLASS. None otherwise.
        """
        if not (a.complete and b.complete):
            return None
        best = None
        for bl, br in ((b.left, b.right), (b.right, b.left)):
            parts = [
                self._sides_match(a.left, bl),
                self._sides_match(a.right, br),
                self._sides_match(a.transported, b.transported),
            ]
            if any(p is None for p in parts):
                continue
            used: set[str] = set().union(*parts)  # type: ignore[arg-type]
            if used <= {"SAME", "ISOMER"}:
                return "CHEMICAL"
            if used <= {"SAME", "ISOMER", "CLASS"}:
                best = "CHEMICAL_CLASS"
                continue
            anchored = any(
                self.relation(x, y) in ("SAME", "ISOMER", "CLASS")
                for x in a.compounds() - self.currency
                for y in b.compounds() - self.currency
            )
            # Without an identity anchor, accept formula pairings only when the
            # two sides differ in formula, so that the pairing is informative
            # (an isomerase A = B would otherwise match any C = D).
            fl = {self.formula.get(x) for x in a.left - self.currency}
            fr = {self.formula.get(x) for x in a.right - self.currency}
            informative = bool(fl) and bool(fr) and None not in fl | fr and fl != fr
            anchored = anchored or informative
            if anchored and best is None:
                best = "CHEMICAL_LOOSE"
        return best

    def norm_rhea(self, rid: str) -> str:
        rid = rid.replace("RHEA:", "").strip()
        return self.master.get(rid, rid)

    def comparable_rhea(self, rid: str) -> bool:
        """Whether a Rhea reaction can be compared other than by cross-reference:
        it has a MetaNetX reaction or an equation whose compounds all map."""
        sig = self.rhea_signature(rid)
        return bool(self.rhea_mnxr.get(rid)) or (sig is not None and sig.complete)

    def rhea_signature(self, rid: str) -> Signature | None:
        if rid in self._rhea_sig:
            return self._rhea_sig[rid]
        eq = self.rhea_eq.get(rid)
        if not eq:
            return None
        left, right = parse_mnx_equation(eq)
        sig = make_signature(
            [(self.chem.get(c), comp) for c, comp in left],
            [(self.chem.get(c), comp) for c, comp in right],
            self.ignored,
        )
        self._rhea_sig[rid] = sig
        return sig


# ---------------------------------------------------------------------------
# Models


@dataclass
class ModelReaction:
    id: str
    name: str
    genes: set[str]
    gpr: ast.AST | None
    rule: str
    ecs: set[str]
    rheas: set[str]
    mnxr: str | None
    signature: Signature
    equation: str


def mark_comparable(sig: Signature, model_id: str, ref: Reference) -> Signature:
    """A model reaction is comparable unless a compound has neither a MetaNetX
    match nor a formula."""
    sig.complete = sig.complete and not any(
        c.startswith(f"{model_id}:") and c not in ref.formula for c in sig.compounds()
    )
    return sig


def is_boundary(rid: str, n_left: int, n_right: int) -> bool:
    return (
        n_left == 0
        or n_right == 0
        or rid.upper().startswith(("EX_", "DM_", "SK_", "BIOMASS", "EX-"))
    )


def load_bigg(cache: Path, model_id: str, ref: Reference) -> list[ModelReaction]:
    path = fetch(f"{BIGG_BASE}/{model_id}.json", cache / f"{model_id}.json")
    data = json.loads(path.read_text())
    mets = {}
    for m in data["metabolites"]:
        base = m["id"][: -(len(m["compartment"]) + 1)]
        ann = m.get("annotation", {})
        chebis = ann.get("chebi", [])
        chebis = [chebis] if isinstance(chebis, str) else chebis
        keggs = ann.get("kegg.compound", [])
        keggs = [keggs] if isinstance(keggs, str) else keggs
        mnxm = ref.resolve_compound(
            [f"bigg.metabolite:{base}"]
            + [f"chebi:{c.split(':')[-1]}" for c in chebis]
            + [f"kegg.compound:{k}" for k in keggs],
            name=m.get("name", ""),
            formula=neutral_formula(m.get("formula", ""), str(m.get("charge", 0))),
            fallback_id=f"{model_id}:{base}",
        )
        ref.add_chebi(mnxm, chebis)
        MAPPING[model_id][ref.last_resolution] += 1
        mets[m["id"]] = (mnxm, m["compartment"])
    out = []
    for r in data["reactions"]:
        left = [mets[m] for m, c in r["metabolites"].items() if c < 0]
        right = [mets[m] for m, c in r["metabolites"].items() if c > 0]
        if is_boundary(r["id"], len(left), len(right)) or not r.get(
            "gene_reaction_rule"
        ):
            continue
        ann = r.get("annotation", {})
        ecs = ann.get("ec-code", [])
        rheas = ann.get("rhea", [])
        rule = r["gene_reaction_rule"]
        if model_id == "Recon3D":
            # Recon3D names transcripts (2539_AT1, 2539_AT2); collapse to the gene.
            rule = re.sub(r"\b(\d+)_AT\d+\b", r"\1", rule)
        tree = parse_gpr(rule)
        eq = " + ".join(m for m, c in r["metabolites"].items() if c < 0)
        eq += " -> " + " + ".join(m for m, c in r["metabolites"].items() if c > 0)
        out.append(
            ModelReaction(
                id=r["id"],
                name=r.get("name", ""),
                genes=gpr_genes(tree),
                gpr=tree,
                rule=rule,
                ecs=ec_full([ecs] if isinstance(ecs, str) else ecs),
                rheas={
                    ref.norm_rhea(x)
                    for x in ([rheas] if isinstance(rheas, str) else rheas)
                },
                mnxr=ref.bigg_mnxr.get(r["id"]),
                signature=mark_comparable(
                    make_signature(left, right, ref.ignored), model_id, ref
                ),
                equation=eq,
            )
        )
    return out


def irp911_gpr(text: str) -> str:
    """Convert iRP911's ``[ P-0080 ( META1_4535 and META1_4538 ) ] or ...`` to a rule.

    >>> irp911_gpr("[ P-0080 ( META1_4535 and META1_4538 ) ] or [ P-0802 ( META1-1740 ) ]")
    '( META1_4535 and META1_4538 ) or ( META1_1740 )'
    """
    rule = re.sub(r"\[\s*P-\d+\s*", "", text or "")
    rule = rule.replace("]", "")
    rule = re.sub(r"META(\d)-(\d+)", r"META\1_\2", rule)
    return re.sub(r"\s+", " ", rule).strip()


def parse_irp911_equation(
    eq: str,
) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """Split an iRP911 equation into (metabolite name, compartment) pairs.

    >>> parse_irp911_equation("2 NADH + O2[e] = NAD")
    ([('NADH', 'c'), ('O2', 'e')], [('NAD', 'c')])
    """
    sides = []
    for side in eq.split(" = ", 1) if " = " in eq else [eq, ""]:
        items = []
        for term in side.split(" + "):
            term = term.strip()
            if not term:
                continue
            term = re.sub(r"^\d+(\.\d+)?\s+", "", term)
            comp = "c"
            m = re.match(r"^(.*)\[(\w+)\]$", term)
            if m:
                term, comp = m.group(1), m.group(2)
            items.append((term.strip(), comp))
        sides.append(items)
    return sides[0], sides[1] if len(sides) > 1 else []


MAPPING: dict[str, Counter[str]] = defaultdict(Counter)
# How model compounds were resolved (``Reference.resolve_compound``). Every
# route is reported, including those no compound took: a model whose
# compounds all resolve through MetaNetX or carry a formula has no reaction
# that can be UNMAPPED.
RESOLUTIONS = [
    "xref",
    "name",
    "xref_without_structure",
    "xref_without_structure_with_formula",
    "model_only",
    "model_only_with_formula",
]


def load_irp911(cache: Path, ref: Reference) -> list[ModelReaction]:
    import openpyxl

    rxn_path = fetch(IRP911_ESM.format(n=2), cache / "irp911_xlsx" / "S2.xlsx")
    met_path = fetch(IRP911_ESM.format(n=3), cache / "irp911_xlsx" / "S3.xlsx")
    met_rows = list(
        openpyxl.load_workbook(met_path, read_only=True)
        .worksheets[0]
        .iter_rows(values_only=True)
    )
    met_map: dict[str, str | None] = {}
    for row in met_rows[1:]:
        name = str(row[0]).strip() if row[0] else None
        if not name:
            continue
        kegg = str(row[3] or "").replace("\xa0", "").strip()
        chebi = str(row[5] or "").replace("\xa0", "").strip()
        xrefs = []
        if chebi:
            xrefs.append(f"chebi:{chebi.split('.')[0]}")
        if kegg:
            xrefs.append(f"kegg.compound:{kegg}")
        mnxm = ref.resolve_compound(
            xrefs,
            name=name,
            formula=neutral_formula(str(row[1] or "").strip(), "0"),
            fallback_id=f"iRP911:{name}",
        )
        MAPPING["iRP911"][ref.last_resolution] += 1
        met_map[name] = mnxm
    rxn_rows = list(
        openpyxl.load_workbook(rxn_path, read_only=True)
        .worksheets[0]
        .iter_rows(values_only=True)
    )
    out = []
    for row in rxn_rows[1:]:
        if not row[0] or not row[2]:
            continue
        rid, name, eq, ec, gpr_text = (
            row[0],
            row[1] or "",
            row[2],
            row[5] or "",
            row[8] or "",
        )
        left, right = parse_irp911_equation(eq)
        rule = irp911_gpr(gpr_text)
        if is_boundary(rid, len(left), len(right)) or not rule:
            continue
        tree = parse_gpr(rule)
        out.append(
            ModelReaction(
                id=rid,
                name=name,
                genes=gpr_genes(tree),
                gpr=tree,
                rule=rule,
                ecs=ec_full(re.split(r"[,;/\s]+", str(ec))),
                rheas=set(),
                mnxr=None,
                signature=mark_comparable(
                    make_signature(
                        [(met_map.get(n), c) for n, c in left],
                        [(met_map.get(n), c) for n, c in right],
                        ref.ignored,
                    ),
                    "iRP911",
                    ref,
                ),
                equation=eq,
            )
        )
    return out


# ---------------------------------------------------------------------------
# Gene annotations


@dataclass
class GeneAnnotation:
    accessions: list[str] = field(default_factory=list)
    symbol: str = ""
    uniprot_ec: set[str] = field(default_factory=set)
    rheas: dict[str, set[str]] = field(default_factory=dict)
    review: str | None = None


def model_gene_key(model_id: str, gene: str) -> str:
    """Key used to join a model gene to UniProt.

    >>> model_gene_key("Recon3D", "2539")
    '2539'
    >>> model_gene_key("iRP911", "META1_0898")
    'MexAM1_META1p0898'
    """
    if model_id == "Recon3D":
        return gene.split("_")[0]
    if model_id == "iRP911":
        m = re.fullmatch(r"META(\d)_(\d+)", gene)
        return f"MexAM1_META{m.group(1)}p{m.group(2)}" if m else gene
    return gene


def load_uniprot(path: Path, model_id: str) -> dict[str, list[dict[str, Any]]]:
    by_key: dict[str, list[dict[str, Any]]] = defaultdict(list)
    with path.open() as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            rec = {
                "accession": row["Entry"],
                "symbol": row["Gene Names (primary)"],
                "ec": {e.strip() for e in row["EC number"].split(";") if e.strip()},
                "rhea": set(row["Rhea ID"].split()),
            }
            if model_id == "Recon3D":
                keys = [g for g in row["GeneID"].split(";") if g]
            else:
                keys = row["Gene Names (ordered locus)"].split()
            for k in keys:
                by_key[k].append(rec)
    return by_key


def load_goa(path: Path) -> dict[str, dict[str, set[str]]]:
    """accession -> {"go": terms, "go_independent": terms} for MF annotations."""
    out: dict[str, dict[str, set[str]]] = defaultdict(
        lambda: {"go": set(), "go_independent": set()}
    )
    with path.open() as fh:
        reader = csv.reader(fh, delimiter="\t")
        header = next(reader)
        i_acc = header.index("GENE PRODUCT ID")
        i_q = header.index("QUALIFIER")
        i_go = header.index("GO TERM")
        i_ref = header.index("REFERENCE")
        for row in reader:
            if row[i_q].startswith("NOT"):
                continue
            acc = row[i_acc].split(":")[-1].split("-")[0]
            out[acc]["go"].add(row[i_go])
            if row[i_ref] not in DERIVED_GO_REFS:
                out[acc]["go_independent"].add(row[i_go])
    return out


KEPT_ACTIONS = {"ACCEPT", "KEEP_AS_NON_CORE", "TOO_GENERAL"}


def review_terms(doc: dict[str, Any]) -> set[str]:
    """GO terms an AI Gene Review asserts for the gene.

    >>> sorted(review_terms({"existing_annotations": [
    ...   {"term": {"id": "GO:1"}, "review": {"action": "ACCEPT"}},
    ...   {"term": {"id": "GO:2"}, "review": {"action": "REMOVE"}},
    ...   {"term": {"id": "GO:3"}, "review": {"action": "MODIFY",
    ...        "proposed_replacement_terms": [{"id": "GO:4"}]}},
    ...   {"term": {"id": "GO:5"}, "negated": True, "review": {"action": "ACCEPT"}}],
    ...  "core_functions": [{"molecular_function": {"id": "GO:6"}},
    ...                     {"contributes_to_molecular_function": {"id": "GO:7"}}]}))
    ['GO:1', 'GO:4', 'GO:6', 'GO:7']

    A subunit that contributes to a complex's activity without enabling it on
    its own (``contributes_to_molecular_function``) is credited with the
    activity, as a model's ``and`` rule credits every subunit with the
    complex's reaction.
    """
    terms: set[str] = set()
    for row in doc.get("existing_annotations") or []:
        if row.get("negated"):
            continue
        rev = row.get("review") or {}
        action = rev.get("action")
        tid = (row.get("term") or {}).get("id")
        if action in KEPT_ACTIONS or action == "NEW":
            if tid:
                terms.add(tid)
        elif action == "MODIFY":
            for t in rev.get("proposed_replacement_terms") or []:
                if t.get("id"):
                    terms.add(t["id"])
    for cf in doc.get("core_functions") or []:
        for slot in ("molecular_function", "contributes_to_molecular_function"):
            mf = cf.get(slot) or {}
            if mf.get("id"):
                terms.add(mf["id"])
    return terms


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


def gene_annotations(
    model_id: str,
    genes: set[str],
    cache: Path,
    ref: Reference,
) -> dict[str, GeneAnnotation]:
    cfg = ORGANISMS[model_id]
    uni = load_uniprot(fetch_uniprot(cache, cfg), model_id)
    goa = load_goa(fetch_goa(cache, cfg))
    reviews = index_reviews(REPO / "genes" / cfg.genes_dir)
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    out = {}
    for gene in genes:
        recs = uni.get(model_gene_key(model_id, gene), [])
        ann = GeneAnnotation()
        ann.accessions = sorted(r["accession"] for r in recs)
        ann.symbol = ";".join(sorted({r["symbol"] for r in recs if r["symbol"]}))
        ann.uniprot_ec = ec_full(e for r in recs for e in r["ec"])
        ann.rheas["uniprot"] = {ref.norm_rhea(x) for r in recs for x in r["rhea"]}
        for src in ("go", "go_independent"):
            terms = {t for a in ann.accessions for t in goa.get(a, {}).get(src, set())}
            ann.rheas[src] = {
                ref.norm_rhea(x) for t in terms for x in ref.go2rhea.get(t, ())
            }
        review_paths = [reviews[a] for a in ann.accessions if a in reviews]
        if review_paths:
            ann.review = str(review_paths[0].relative_to(REPO))
            terms = set()
            for p in review_paths:
                with p.open() as fh:
                    terms |= review_terms(yaml.load(fh, Loader=loader) or {})
            ann.rheas["aigr"] = {
                ref.norm_rhea(x) for t in terms for x in ref.go2rhea.get(t, ())
            }
        out[gene] = ann
    return out


# ---------------------------------------------------------------------------
# Matching


def match_reaction(
    rxn: ModelReaction,
    rheas: set[str],
    ecs: set[str],
    ref: Reference,
) -> tuple[str, str | None]:
    """Best match level of a model reaction against annotated Rhea reactions."""
    if not rheas and not ecs:
        return "NONE", None
    for r in sorted(rxn.rheas):
        if r in rheas:
            return "RHEA", r
        hit = ref.rhea_related.get(r, set()) & rheas
        if hit:
            return "RHEA", sorted(hit)[0]
    if rxn.mnxr:
        for r in sorted(rheas):
            if ref.rhea_mnxr.get(r) == rxn.mnxr:
                return "MNXR", r
    best_partial: tuple[float, str | None] = (0.0, None)
    weaker: tuple[str, str] | None = None
    model_main = rxn.signature.compounds() - ref.currency
    for r in sorted(rheas):
        sig = ref.rhea_signature(r)
        if sig is None:
            continue
        level = ref.chem_match(rxn.signature, sig)
        if level == "CHEMICAL":
            return "CHEMICAL", r
        if level and (
            weaker is None or MATCH_LEVELS.index(level) < MATCH_LEVELS.index(weaker[0])
        ):
            weaker = (level, r)
        main = sig.compounds() - ref.currency
        if model_main and main:
            j = len(model_main & main) / len(model_main | main)
            if j > best_partial[0]:
                best_partial = (j, r)
    if weaker is not None:
        return weaker
    if best_partial[0] >= 0.5:
        return "CHEMICAL_PARTIAL", best_partial[1]
    if rxn.ecs & ecs:
        return "EC", sorted(rxn.ecs & ecs)[0]
    return "NONE", None


def covers_as_parts(
    rxn: ModelReaction, own: set[str], pooled: set[str], ref: Reference
) -> bool:
    """Whether a lumped complex reaction is the sum of its subunits' partial reactions.

    True when every non-currency compound of the model reaction appears in the
    annotated reactions of the gene and its complex partners, and the gene's own
    reactions share at least one non-currency compound with it. This is the
    reaction-level form of complex-subunit EC propagation: pyruvate
    dehydrogenase or 2-oxoglutarate dehydrogenase modelled as one reaction under
    an ``and`` rule, while each subunit is annotated with its own step. Partial
    reactions must be of the same kind as the lumped one (transport or not),
    apart from ATP hydrolysis.
    """
    if not rxn.signature.complete:
        return False
    model_main = rxn.signature.compounds() - ref.currency
    if not model_main:
        return False

    is_transport = bool(rxn.signature.transported)

    def compounds(rids: set[str]) -> set[str]:
        # Only partial reactions of the same kind count: a transporter is the
        # sum of transport and ATP-hydrolysis steps, never of a chemical
        # conversion (rbsD's pyranase inside the ribose ABC transporter rule).
        out: set[str] = set()
        for r in rids:
            sig = ref.rhea_signature(r)
            if sig is None:
                continue
            currency_only = not (sig.compounds() - ref.currency)
            if currency_only or bool(sig.transported) == is_transport:
                out |= sig.compounds()
        return out

    pool = compounds(pooled)
    mine = compounds(own)
    related = ("SAME", "ISOMER", "CLASS")
    if not all(any(ref.relation(c, p) in related for p in pool) for c in model_main):
        return False
    return any(
        ref.relation(c, p) in related for c in model_main for p in mine - ref.currency
    )


def best_level(levels: Iterable[str]) -> str:
    levels = list(levels)
    return min(levels, key=MATCH_LEVELS.index) if levels else "NONE"


def classify_gene(
    gene: str,
    rxns: list[ModelReaction],
    ann: dict[str, GeneAnnotation],
    source: str,
    ref: Reference,
    model_index: dict[str, list[ModelReaction]],
) -> dict[str, Any] | None:
    a = ann[gene]
    if source not in a.rheas:
        return None
    rheas = a.rheas[source]
    ecs = set().union(*(ref.rhea_ec.get(r, set()) for r in rheas)) if rheas else set()
    if source == "uniprot":
        ecs = ecs | a.uniprot_ec
    if not rheas:
        return {"category": "NO_ANNOTATED_REACTION"}

    reactions = []
    for rxn in rxns:
        level, via = match_reaction(rxn, rheas, ecs, ref)
        explained_by = None
        if level not in MATCHED:
            for partner in sorted(complex_partners(rxn.gpr, gene)):
                pa = ann.get(partner)
                if not pa or source not in pa.rheas:
                    continue
                plevel, _ = match_reaction(rxn, pa.rheas[source], set(), ref)
                if plevel in MATCHED:
                    explained_by = partner
                    break
        complex_sum = False
        if level not in MATCHED and explained_by is None:
            partners = complex_partners(rxn.gpr, gene)
            if partners:
                pooled = set(rheas)
                for partner in partners:
                    pa = ann.get(partner)
                    if pa and source in pa.rheas:
                        pooled |= pa.rheas[source]
                complex_sum = covers_as_parts(rxn, rheas, pooled, ref)
        if (
            level not in MATCHED
            and not rxn.signature.complete
            and not rxn.rheas
            and not rxn.mnxr
        ):
            level = "UNMAPPED" if level in ("NONE", "CHEMICAL_PARTIAL") else level
        reactions.append(
            {
                "id": rxn.id,
                "level": level,
                "via_rhea": via,
                "complex_partner_match": explained_by,
                "complex_partial_reactions": complex_sum,
            }
        )

    covered = {}
    for r in sorted(rheas):
        hit = None
        for rxn in rxns:
            level, _ = match_reaction(rxn, {r}, set(), ref)
            if level in MATCHED:
                hit = rxn.id
                break
        if hit:
            covered[r] = "ON_GENE"
            continue
        elsewhere = [m for m in model_index.get(r, []) if gene not in m.genes]
        covered[r] = "IN_MODEL_OTHER_GENES" if elsewhere else "NOT_IN_MODEL"

    unexplained = [
        x
        for x in reactions
        if x["level"] not in MATCHED
        and x["level"] != "UNMAPPED"
        and not x["complex_partner_match"]
        and not x["complex_partial_reactions"]
    ]
    unmapped = [x for x in reactions if x["level"] == "UNMAPPED"]
    # Annotated reactions the model gives to other genes are candidate gene-rule
    # errors; reactions absent from the model are outside its scope and are
    # counted, not used in the category.
    elsewhere = [r for r, v in covered.items() if v == "IN_MODEL_OTHER_GENES"]
    explained_any = any(
        x["level"] in MATCHED
        or x["complex_partner_match"]
        or x["complex_partial_reactions"]
        for x in reactions
    )
    # Annotated reactions with neither a MetaNetX reaction nor a parsable
    # equation (respiratory complexes, reactions on proteins) cannot be compared
    # except through a model cross-reference.
    comparable_annotation = any(ref.comparable_rhea(r) for r in rheas)
    if (unmapped and not unexplained and not explained_any) or (
        not explained_any and not comparable_annotation
    ):
        category = "UNCOMPARABLE"
    elif not explained_any:
        # no reaction in common; EC_ONLY when an EC number still agrees
        category = (
            "EC_ONLY" if any(x["level"] == "EC" for x in reactions) else "DISJOINT"
        )
    elif not unexplained and not elsewhere:
        category = "AGREE" if not unmapped else "AGREE_WHERE_COMPARABLE"
    elif unexplained and elsewhere:
        category = "PARTIAL_OVERLAP"
    elif unexplained:
        category = "MODEL_EXTRA"
    else:
        category = "ANNOTATION_ON_OTHER_GENES"
    return {"category": category, "reactions": reactions, "annotated": covered}


def index_model_by_rhea(
    rxns: list[ModelReaction], ref: Reference
) -> dict[str, list[ModelReaction]]:
    """Rhea id -> model reactions that match it (cross-reference, MNXR or chemistry)."""
    by_compound: dict[str, list[ModelReaction]] = defaultdict(list)
    by_mnxr: dict[str, list[ModelReaction]] = defaultdict(list)
    by_rhea: dict[str, list[ModelReaction]] = defaultdict(list)

    def own_keys(sig: Signature) -> set[str]:
        keys: set[str] = set()
        for c in sig.compounds() - ref.currency:
            keys.add(c)
            if c in ref.formula:
                keys.add(ref.formula[c])
            keys |= ref._equivalents(c)
        return keys

    def class_keys(sig: Signature) -> set[str]:
        keys: set[str] = set()
        for c in sig.compounds() - ref.currency:
            keys |= ref._ancestors(c)
        return keys

    by_class: dict[str, list[ModelReaction]] = defaultdict(list)
    for rxn in rxns:
        if rxn.signature.complete:
            for k in own_keys(rxn.signature):
                by_compound[k].append(rxn)
            for k in class_keys(rxn.signature):
                by_class[k].append(rxn)
        if rxn.mnxr:
            by_mnxr[rxn.mnxr].append(rxn)
        for r in rxn.rheas:
            by_rhea[r].append(rxn)
            for rel in ref.rhea_related.get(r, ()):
                by_rhea[rel].append(rxn)

    class Lazy(dict):
        def __missing__(self, r: str) -> list[ModelReaction]:
            hits = list(by_rhea.get(r, []))
            m = ref.rhea_mnxr.get(r)
            if m:
                hits += by_mnxr.get(m, [])
            sig = ref.rhea_signature(r)
            if sig is not None and sig.complete:
                # own_keys() returns a set, so the candidate order below varies
                # with PYTHONHASHSEED. That is harmless only because every
                # candidate is tested, duplicates are dropped by id() and the
                # caller tests truthiness; sort before any first-wins choice.
                seen = {id(x) for x in hits}
                own = own_keys(sig)
                candidates = [x for k in own for x in by_compound.get(k, [])]
                candidates += [x for k in own for x in by_class.get(k, [])]
                candidates += [
                    x for k in class_keys(sig) for x in by_compound.get(k, [])
                ]
                for rxn in candidates:
                    if id(rxn) not in seen and ref.chem_match(rxn.signature, sig):
                        hits.append(rxn)
                        seen.add(id(rxn))
            self[r] = hits
            return hits

        def get(self, r: str, default: Any = None) -> list[ModelReaction]:  # type: ignore[override]
            return self[r]

    return Lazy()


# ---------------------------------------------------------------------------
# Driver


def align_model(model_id: str, cache: Path, ref: Reference) -> dict[str, Any]:
    ref.start_model()
    rxns = (
        load_irp911(cache, ref)
        if model_id == "iRP911"
        else load_bigg(cache, model_id, ref)
    )
    by_gene: dict[str, list[ModelReaction]] = defaultdict(list)
    for rxn in rxns:
        for g in rxn.genes:
            by_gene[g].append(rxn)
    genes = set(by_gene)
    ann = gene_annotations(model_id, genes, cache, ref)
    model_index = index_model_by_rhea(rxns, ref)

    sig_complete = sum(r.signature.complete for r in rxns)
    summary: dict[str, Any] = {
        "model": model_id,
        "organism": ORGANISMS[model_id].organism,
        "gene_associated_reactions": len(rxns),
        "reactions_with_all_compounds_mapped": sig_complete,
        "reactions_with_rhea_xref": sum(bool(r.rheas) for r in rxns),
        "reactions_with_mnxr": sum(bool(r.mnxr) for r in rxns),
        "compound_mapping": {k: MAPPING[model_id][k] for k in RESOLUTIONS},
        "genes": len(genes),
        "genes_mapped_to_uniprot": sum(bool(a.accessions) for a in ann.values()),
        "genes_with_review": sum(bool(a.review) for a in ann.values()),
        "sources": {},
    }
    genes_out: dict[str, Any] = {}
    for g in sorted(genes):
        a = ann[g]
        model_ecs = set().union(*(r.ecs for r in by_gene[g]))
        genes_out[g] = {
            "symbol": a.symbol or None,
            "accessions": a.accessions,
            "review": a.review,
            "ec_category": ec_category(model_ecs, a.uniprot_ec)
            if a.accessions
            else None,
            "model_reactions": len(by_gene[g]),
            "sources": {},
        }

    for source in SOURCES:
        cats: Counter[str] = Counter()
        levels: Counter[str] = Counter()
        coverage: Counter[str] = Counter()
        complex_explained = 0
        complex_parts = 0
        crosstab: dict[str, Counter[str]] = defaultdict(Counter)
        for g in sorted(genes):
            if not ann[g].accessions:
                continue
            res = classify_gene(g, by_gene[g], ann, source, ref, model_index)
            if res is None:
                continue
            cats[res["category"]] += 1
            ecc = genes_out[g]["ec_category"]
            crosstab[ecc][res["category"]] += 1
            for x in res.get("reactions", []):
                levels[x["level"]] += 1
                complex_explained += bool(x["complex_partner_match"])
                complex_parts += bool(x["complex_partial_reactions"])
            for v in res.get("annotated", {}).values():
                coverage[v] += 1
            genes_out[g]["sources"][source] = compact(res, by_gene[g])
        summary["sources"][source] = {
            "genes_assessed": sum(cats.values()),
            "gene_categories": dict(sorted(cats.items())),
            "gene_reaction_pair_levels": {
                k: levels[k] for k in MATCH_LEVELS if levels[k]
            },
            "unmatched_pairs_explained_by_complex_partner": complex_explained,
            "unmatched_pairs_explained_as_complex_partial_reactions": complex_parts,
            "annotated_reaction_coverage": dict(sorted(coverage.items())),
            "ec_category_by_reaction_category": {
                k: dict(sorted(v.items()))
                for k, v in sorted(crosstab.items(), key=lambda kv: str(kv[0]))
            },
        }
    summary["reviewed_genes"] = reviewed_comparison(genes_out)
    return {"summary": summary, "genes": genes_out}


def compact(res: dict[str, Any], rxns: list[ModelReaction]) -> dict[str, Any]:
    """Per-gene output: the category, plus the reactions behind any disagreement."""
    out: dict[str, Any] = {"category": res["category"]}
    if "reactions" not in res:
        return out
    names = {r.id: r for r in rxns}
    levels = Counter(x["level"] for x in res["reactions"])
    out["model_reaction_levels"] = {k: levels[k] for k in MATCH_LEVELS if levels[k]}
    # The annotated reaction each matched model reaction paired with, so that a
    # chemical or class-level pairing can be inspected.
    matched = {
        x["id"]: f"{x['level']} RHEA:{x['via_rhea']}"
        for x in res["reactions"]
        if x["level"] in MATCHED
    }
    if matched:
        out["matched_reactions"] = matched
    partners = {
        x["id"]: x["complex_partner_match"]
        for x in res["reactions"]
        if x["complex_partner_match"]
    }
    unsupported = [
        {
            "id": x["id"],
            "name": names[x["id"]].name,
            "rule": names[x["id"]].rule,
            "level": x["level"],
            "nearest_rhea": x["via_rhea"],
        }
        for x in res["reactions"]
        if x["level"] not in MATCHED
        and x["level"] != "UNMAPPED"
        and not x["complex_partner_match"]
        and not x["complex_partial_reactions"]
    ]
    if unsupported:
        out["unsupported_model_reactions"] = unsupported
    if partners:
        out["explained_by_complex_partner"] = partners
    parts = [x["id"] for x in res["reactions"] if x["complex_partial_reactions"]]
    if parts:
        out["explained_as_complex_partial_reactions"] = parts
    annotated = Counter(res["annotated"].values())
    out["annotated_reactions"] = dict(sorted(annotated.items()))
    elsewhere = sorted(
        r for r, v in res["annotated"].items() if v == "IN_MODEL_OTHER_GENES"
    )
    if elsewhere:
        out["annotated_reactions_on_other_genes"] = [f"RHEA:{r}" for r in elsewhere]
    missing = sorted(r for r, v in res["annotated"].items() if v == "NOT_IN_MODEL")
    if missing and res["category"] in ("DISJOINT", "EC_ONLY"):
        out["annotated_reactions_not_in_model"] = [f"RHEA:{r}" for r in missing]
    return out


AGREEING = {"AGREE", "AGREE_WHERE_COMPARABLE"}


def reviewed_comparison(genes_out: dict[str, Any]) -> dict[str, Any]:
    """Compare sources on the genes that have an AI Gene Review.

    For each source, the category counts over the same gene set; and how each
    gene's category moves from GO to the review.
    """
    reviewed = {g: v for g, v in genes_out.items() if "aigr" in v["sources"]}
    counts = {
        src: dict(
            sorted(
                Counter(
                    v["sources"][src]["category"]
                    for v in reviewed.values()
                    if src in v["sources"]
                ).items()
            )
        )
        for src in SOURCES
    }
    moves: Counter[str] = Counter()
    examples: dict[str, list[str]] = defaultdict(list)
    for g, v in sorted(reviewed.items()):
        before = v["sources"].get("go", {}).get("category")
        after = v["sources"]["aigr"]["category"]
        if before is None:
            continue
        a, b = before in AGREEING, after in AGREEING
        key = {
            (True, True): "agree_both",
            (False, False): "disagree_both",
            (True, False): "go_agrees_review_disagrees",
            (False, True): "go_disagrees_review_agrees",
        }[(a, b)]
        moves[key] += 1
        if key in ("go_agrees_review_disagrees", "go_disagrees_review_agrees"):
            examples[key].append(v["symbol"] or g)
    return {
        "genes": len(reviewed),
        "categories_by_source": counts,
        "go_to_review": dict(sorted(moves.items())),
        "go_to_review_genes": {k: v for k, v in sorted(examples.items())},
    }


app = typer.Typer(add_completion=False)


@app.command()
def main(
    models: list[str] = typer.Option(
        list(ORGANISMS), "--model", help="Models to align."
    ),
    cache_dir: Path = typer.Option(
        REPO / ".cache" / "gem-reaction-alignment", help="Download cache."
    ),
    out_dir: Path = typer.Option(HERE / "out", help="Output directory."),
    refresh: bool = typer.Option(
        False, help="Re-download every source instead of reusing cached copies."
    ),
) -> None:
    """Align model reactions with UniProt, GO and AI Gene Review annotations."""
    global REFRESH
    REFRESH = refresh
    cache_dir = cache_dir.expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    ref = Reference(cache_dir)
    summaries = []
    for model_id in models:
        print(f"aligning {model_id}", file=sys.stderr)
        result = align_model(model_id, cache_dir, ref)
        summaries.append(result["summary"])
        with (out_dir / f"{model_id}_genes.yaml").open("w") as fh:
            yaml.dump(
                result["genes"], fh, Dumper=NoAliasDumper, sort_keys=False, width=100
            )
    provenance = {
        "metanetx_version": MNX_VERSION,
        "rhea_files": f"{RHEA_BASE}/(rhea-directions|rhea2go|rhea2ec|rhea-relationships).tsv",
        "uniprot": "rest.uniprot.org stream, fields accession,gene_oln,gene_primary,xref_geneid,ec,rhea",
        "goa": "QuickGO downloadSearch, molecular_function, exact taxon",
        "derived_go_refs_excluded_in_go_independent": sorted(DERIVED_GO_REFS),
        "files": [
            file_provenance(path, url)
            for path, url in sorted(FETCHED.items(), key=lambda kv: kv[0].name)
        ],
    }
    with (out_dir / "summary.yaml").open("w") as fh:
        yaml.dump(
            {"provenance": provenance, "models": summaries},
            fh,
            Dumper=NoAliasDumper,
            sort_keys=False,
            width=100,
        )


if __name__ == "__main__":
    app()
