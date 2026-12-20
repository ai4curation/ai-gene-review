#!/usr/bin/env python3
"""Reaction-level alignment of the fission yeast model pomGEM with annotations and GO-CAMs.

Extends ``../gem_reaction_alignment.py`` (whose matching code is imported, not
copied) to pomGEM (Grigaitis et al. 2022, PMID:35950759), and adds PomBase
GO-CAM models as an annotation source. Four GO-CAM comparisons are made:

``gocam_mf``
    each GO-CAM activity's molecular-function term, mapped to Rhea through
    rhea2go and matched exactly as the ``go`` source is.
``gocam`` (chemicals)
    the activity's ``has input`` and ``has output`` ChEBI chemicals against the
    model reaction's compounds, using the parent script's compound relations.
wiring
    pairs of activities that GO-CAM links by ``directly provides input for``,
    ``constitutively upstream of`` or a shared chemical instance, checked for a
    shared metabolite between the two genes' model reactions.
location
    the activity's ``occurs in`` against the compartments of the matched model
    reactions, compared at the level of organelle-sized buckets.

Usage::

    uv run python projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/pombe/pombe_gem_alignment.py \\
        --cache-dir ~/.cache/gem-reaction-alignment
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import random
import re
import sqlite3
import sys
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

import typer
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import gem_reaction_alignment as gra  # noqa: E402

MODEL_ID = "pomGEM"
CFG = gra.OrganismConfig(MODEL_ID, "Schizosaccharomyces pombe 972h-", 284812, "SCHPO")
ZENODO_RECORD = "6513463"
POMGEM_ZIP_URL = (
    f"https://zenodo.org/api/records/{ZENODO_RECORD}/files/"
    "pombeModellingSupplements.zip/content"
)
POMGEM_ZIP_MD5 = "112f78af8fd916890fbf3291255c3371"
POMGEM_MEMBER = "models/pomGEM.xml"
POMBASE_RELEASE = "pombase-2026-12-01"
POMBASE_BASE = f"https://www.pombase.org/data/releases/{POMBASE_RELEASE}"
GO_DB = Path("~/.data/oaklib/go.db").expanduser()
# The GO production list the repo's gocams/ cache is filled from
# (ai_gene_review.etl.gocam.PRODUCTION_INDEX_URL).
GO_PRODUCTION_INDEX = "https://go-public.s3.amazonaws.com/files/gocam-models.json"
HAND_CHECK_SEED = 20261219
HAND_CHECK_SIZE = 12

NS = {
    "s": "http://www.sbml.org/sbml/level3/version1/core",
    "fbc": "http://www.sbml.org/sbml/level3/version1/fbc/version2",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "bqbiol": "http://biomodels.net/biology-qualifiers/",
}
FBC = "{%s}" % NS["fbc"]

HAS_INPUT, HAS_OUTPUT = "RO:0002233", "RO:0002234"
# Causal relations that say one activity's product feeds the next.
FLOW_RELATIONS = {
    "RO:0002413": "directly provides input for",
    "RO:0012009": "constitutively upstream of",
}
TRANSPORTER_ACTIVITY = "GO:0005215"

# Compartment codes of pomGEM, with the names its species carry in brackets
# ("diglyceride (1-16:1, 2-16:1) [Golgi membrane]"), assigned to a location
# bucket. Membranes go with their organelle.
MODEL_COMPARTMENTS = {
    "c": ("cytoplasm", "cytosol"),
    "m": ("mitochondrion", "mitochondrion"),
    "mm": ("mitochondrial membrane", "mitochondrion"),
    "n": ("nucleus", "nucleus"),
    "r": ("endoplasmic reticulum", "endoplasmic_reticulum"),
    "erm": ("endoplasmic reticulum membrane", "endoplasmic_reticulum"),
    "g": ("Golgi", "golgi"),
    "gm": ("Golgi membrane", "golgi"),
    "v": ("vacuole", "vacuole"),
    "vm": ("vacuolar membrane", "vacuole"),
    "x": ("peroxisome", "peroxisome"),
    "lp": ("lipid particle", "lipid_droplet"),
    "ce": ("cell envelope", "cell_periphery"),
    "e": ("extracellular", "extracellular"),
}
# GO anchors for the buckets, most specific first; a GO-CAM ``occurs in`` term
# takes the first bucket it is is_a/part_of. GO:0005737 cytoplasm is last
# because every organelle bucket above it is part of it.
GO_BUCKETS = [
    ("GO:0005739", "mitochondrion"),
    ("GO:0005634", "nucleus"),
    ("GO:0005783", "endoplasmic_reticulum"),
    ("GO:0005794", "golgi"),
    ("GO:0005773", "vacuole"),
    ("GO:0005777", "peroxisome"),
    ("GO:0005811", "lipid_droplet"),
    ("GO:0005829", "cytosol"),
    ("GO:0071944", "cell_periphery"),
    ("GO:0005576", "extracellular"),
    ("GO:0005737", "cytoplasm"),
]

SOURCES = ["uniprot", "go", "go_independent", "aigr", "gocam_mf"]


# ---------------------------------------------------------------------------
# pomGEM


def fetch_pomgem(cache: Path) -> Path:
    """Download the Zenodo supplement once and extract pomGEM's SBML."""
    folder = cache / f"pomgem_zenodo_{ZENODO_RECORD}"
    zpath = gra.fetch(POMGEM_ZIP_URL, folder / "pombeModellingSupplements.zip")
    digest = hashlib.md5(zpath.read_bytes()).hexdigest()
    if digest != POMGEM_ZIP_MD5:
        raise ValueError(f"{zpath}: md5 {digest}, expected {POMGEM_ZIP_MD5}")
    out = folder / POMGEM_MEMBER
    if not out.exists():
        with zipfile.ZipFile(zpath) as zf:
            zf.extract(POMGEM_MEMBER, folder)
    return out


def systematic_id(label: str) -> str | None:
    """PomBase systematic id from a pomGEM gene label.

    >>> systematic_id("SPAC10F6_03c")
    'SPAC10F6.03c'
    >>> systematic_id("SPCC1281_") is None
    True
    """
    m = re.fullmatch(r"(SP[A-Z0-9]+)_(\d+c?)", label)
    return f"{m.group(1)}.{m.group(2)}" if m else None


def resources(elem: ET.Element, qualifier: str = "is") -> list[tuple[str, str]]:
    """(namespace, local id) pairs from an element's identifiers.org annotations."""
    out = []
    for li in elem.iterfind(f".//bqbiol:{qualifier}/rdf:Bag/rdf:li", NS):
        uri = li.get("{%s}resource" % NS["rdf"], "")
        m = re.match(r"https?://identifiers\.org/([^/]+)/(.+)$", uri)
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def gpr_string(node: ET.Element, labels: dict[str, str]) -> str:
    """Render an fbc gene-product association as a rule string."""
    tag = node.tag.replace(FBC, "")
    if tag == "geneProductRef":
        return labels[node.get(f"{FBC}geneProduct", "")]
    parts = [gpr_string(c, labels) for c in node]
    joiner = f" {tag} "
    return "( " + joiner.join(parts) + " )" if len(parts) > 1 else parts[0]


@dataclass
class ModelData:
    reactions: list[gra.ModelReaction]
    compartments: dict[str, set[str]]  # reaction id -> compartment codes
    located: dict[str, set[tuple[str, str]]]  # reaction id -> (compound, compartment)
    unmapped_gene_labels: list[str]
    reaction_mnxr_route: Counter[str]
    compound_route: Counter[str]


def load_pomgem(path: Path, ref: gra.Reference, cache: Path) -> ModelData:
    root = ET.parse(path).getroot()
    model = root.find("s:model", NS)
    assert model is not None
    mnx_chem_ids = set(ref.chem.values()) | set(ref.formula)
    mnxr_ids, kegg_mnxr = reaction_xrefs(cache)

    species: dict[str, tuple[str, str]] = {}
    route: Counter[str] = Counter()
    for sp in model.iterfind("s:listOfSpecies/s:species", NS):
        sid, comp = sp.get("id", ""), sp.get("compartment", "")
        base = sid[2:] if sid.startswith("M_") else sid
        base = base[: -(len(comp) + 1)] if base.endswith(f"_{comp}") else base
        res = resources(sp)
        chebis = [v.split(":")[-1] for ns, v in res if ns == "chebi"]
        xrefs = [f"chebi:{c}" for c in chebis]
        xrefs += [f"kegg.compound:{v}" for ns, v in res if ns == "kegg.compound"]
        for ns, v in res:
            # MetaNetX ids are kept only where MetaNetX 4.5 still has them.
            if ns == "metanetx.chemical" and v in mnx_chem_ids:
                ref.chem[f"metanetx.chemical:{v}"] = v
                xrefs.append(f"metanetx.chemical:{v}")
        xrefs.append(f"bigg.metabolite:{base}")
        name = re.sub(r"\s*\[[^\]]*\]\s*$", "", sp.get("name", ""))
        mnxm = ref.resolve_compound(
            xrefs,
            name=name,
            formula=gra.neutral_formula(
                sp.get(f"{FBC}chemicalFormula", ""), sp.get(f"{FBC}charge", "0")
            ),
            fallback_id=f"{MODEL_ID}:{base}",
        )
        ref.add_chebi(mnxm, [f"CHEBI:{c}" for c in chebis])
        gra.MAPPING[MODEL_ID][ref.last_resolution] += 1
        if ref.last_resolution == "xref":
            hit = next(x for x in xrefs if ref.chem.get(x) == mnxm)
            route[hit.split(":")[0]] += 1
        else:
            route[ref.last_resolution] += 1
        species[sid] = (mnxm, comp)

    labels: dict[str, str] = {}
    unmapped: list[str] = []
    for gp in model.iterfind("fbc:listOfGeneProducts/fbc:geneProduct", NS):
        label = gp.get(f"{FBC}label", "")
        sysid = systematic_id(label)
        if sysid is None:
            unmapped.append(label)
        labels[gp.get(f"{FBC}id", "")] = sysid or label

    out: list[gra.ModelReaction] = []
    compartments: dict[str, set[str]] = {}
    located: dict[str, set[tuple[str, str]]] = {}
    mnxr_route: Counter[str] = Counter()
    for r in model.iterfind("s:listOfReactions/s:reaction", NS):
        rid = r.get("id", "")
        rid = rid[2:] if rid.startswith("R_") else rid
        left = [
            species[x.get("species", "")]
            for x in r.iterfind("s:listOfReactants/s:speciesReference", NS)
        ]
        right = [
            species[x.get("species", "")]
            for x in r.iterfind("s:listOfProducts/s:speciesReference", NS)
        ]
        gpa = r.find("fbc:geneProductAssociation", NS)
        if gpa is None or len(gpa) == 0 or gra.is_boundary(rid, len(left), len(right)):
            continue
        rule = gpr_string(gpa[0], labels)
        tree = gra.parse_gpr(rule)
        res = resources(r)
        model_mnxr = [v for ns, v in res if ns == "metanetx.reaction" and v in mnxr_ids]
        kegg = [
            kegg_mnxr[v] for ns, v in res if ns == "kegg.reaction" and v in kegg_mnxr
        ]
        if model_mnxr:
            mnxr, how = model_mnxr[0], "model_metanetx"
        elif kegg:
            mnxr, how = kegg[0], "kegg_reaction"
        elif rid in ref.bigg_mnxr:
            mnxr, how = ref.bigg_mnxr[rid], "bigg_id"
        else:
            mnxr, how = None, "none"
        mnxr_route[how] += 1
        sig = gra.mark_comparable(
            gra.make_signature(left, right, ref.ignored), MODEL_ID, ref
        )
        compartments[rid] = {c for _, c in left + right}
        located[rid] = {(m, c) for m, c in left + right if m not in ref.ignored}
        out.append(
            gra.ModelReaction(
                id=rid,
                name=r.get("name", ""),
                genes=gra.gpr_genes(tree),
                gpr=tree,
                rule=rule,
                ecs=gra.ec_full(v for ns, v in res if ns in ("ec-code", "ec")),
                rheas=set(),
                mnxr=mnxr,
                signature=sig,
                equation=" + ".join(f"{m}[{c}]" for m, c in left)
                + " -> "
                + " + ".join(f"{m}[{c}]" for m, c in right),
            )
        )
    return ModelData(out, compartments, located, unmapped, mnxr_route, route)


def reaction_xrefs(cache: Path) -> tuple[set[str], dict[str, str]]:
    """MetaNetX 4.5 reaction ids, and KEGG reaction -> MetaNetX reaction."""
    ids: set[str] = set()
    kegg: dict[str, str] = {}
    with (cache / "mnx45_reac_xref.tsv").open() as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            src, mnxr = line.split("\t", 2)[:2]
            if mnxr == "EMPTY":
                continue
            ids.add(mnxr)
            if src.startswith("kegg.reaction:"):
                kegg[src.split(":", 1)[1]] = mnxr
    return ids, kegg


# ---------------------------------------------------------------------------
# UniProt, GO and reviews


def fetch_uniprot_orf(cache: Path) -> Path:
    """UniProt for S. pombe, with ORF names (PomBase systematic ids)."""
    params = urllib.parse.urlencode(
        {
            "query": f"organism_id:{CFG.taxon}",
            "fields": "accession,gene_orf,gene_primary,ec,rhea",
            "format": "tsv",
        }
    )
    return gra.fetch(
        f"https://rest.uniprot.org/uniprotkb/stream?{params}",
        cache / f"uniprot_{CFG.taxon}_orf.tsv",
    )


def gene_annotations(
    genes: set[str], cache: Path, ref: gra.Reference
) -> dict[str, gra.GeneAnnotation]:
    """As the parent's ``gene_annotations``, joining on UniProt ORF names."""
    by_orf: dict[str, list[dict[str, Any]]] = defaultdict(list)
    with fetch_uniprot_orf(cache).open() as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            rec = {
                "accession": row["Entry"],
                "symbol": row["Gene Names (primary)"],
                "ec": {e.strip() for e in row["EC number"].split(";") if e.strip()},
                "rhea": set(row["Rhea ID"].split()),
            }
            for k in row["Gene Names (ORF)"].replace(";", " ").split():
                by_orf[k].append(rec)
    goa = gra.load_goa(gra.fetch_goa(cache, CFG))
    reviews = gra.index_reviews(gra.REPO / "genes" / CFG.genes_dir)
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    out = {}
    for gene in genes:
        recs = by_orf.get(gene, [])
        ann = gra.GeneAnnotation()
        ann.accessions = sorted(r["accession"] for r in recs)
        ann.symbol = ";".join(sorted({r["symbol"] for r in recs if r["symbol"]}))
        ann.uniprot_ec = gra.ec_full(e for r in recs for e in r["ec"])
        ann.rheas["uniprot"] = {ref.norm_rhea(x) for r in recs for x in r["rhea"]}
        for src in ("go", "go_independent"):
            terms = {t for a in ann.accessions for t in goa.get(a, {}).get(src, set())}
            ann.rheas[src] = {
                ref.norm_rhea(x) for t in terms for x in ref.go2rhea.get(t, ())
            }
        paths = [reviews[a] for a in ann.accessions if a in reviews]
        if paths:
            ann.review = str(paths[0].relative_to(gra.REPO))
            terms = set()
            for p in paths:
                with p.open() as fh:
                    terms |= gra.review_terms(yaml.load(fh, Loader=loader) or {})
            ann.rheas["aigr"] = {
                ref.norm_rhea(x) for t in terms for x in ref.go2rhea.get(t, ())
            }
        out[gene] = ann
    return out


# ---------------------------------------------------------------------------
# GO ontology (location buckets, transporter check)


class GoClosure:
    """is_a/part_of ancestors from the oaklib GO sqlite file."""

    def __init__(self, path: Path) -> None:
        self.db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        self._anc: dict[str, set[str]] = {}

    def ancestors(self, term: str) -> set[str]:
        if term not in self._anc:
            rows = self.db.execute(
                "SELECT object FROM entailed_edge WHERE subject = ? "
                "AND predicate IN ('rdfs:subClassOf', 'BFO:0000050')",
                (term,),
            )
            self._anc[term] = {r[0] for r in rows} | {term}
        return self._anc[term]

    def is_a(self, term: str, ancestor: str) -> bool:
        row = self.db.execute(
            "SELECT 1 FROM entailed_edge WHERE subject = ? AND object = ? "
            "AND predicate = 'rdfs:subClassOf' LIMIT 1",
            (term, ancestor),
        ).fetchone()
        return term == ancestor or row is not None

    def bucket(self, term: str) -> str | None:
        anc = self.ancestors(term)
        return next((b for t, b in GO_BUCKETS if t in anc), None)


# ---------------------------------------------------------------------------
# GO-CAM


@dataclass
class Activity:
    id: str
    model: str
    genes: list[str]
    complex: bool
    mf: str
    occurs_in: str | None
    inputs: list[tuple[str, str]] = field(default_factory=list)  # (instance, ChEBI)
    outputs: list[tuple[str, str]] = field(default_factory=list)
    downstream: list[tuple[str, str]] = field(
        default_factory=list
    )  # (predicate, activity)


def gocam_ids(listing: str) -> list[str]:
    """Model ids linked from a PomBase ``web-json/go-cam/`` directory listing.

    >>> gocam_ids('<a href="66187e4700001573.yaml">x</a> <a href="index.html">')
    ['66187e4700001573']
    """
    return sorted(set(re.findall(r'href="([0-9a-f]{16})\.yaml"', listing)))


def fetch_gocams(cache: Path) -> Path:
    """Every GO-CAM model of the PomBase release, as gocam-py YAML."""
    folder = cache / f"pombase_gocam_{POMBASE_RELEASE.split('-', 1)[1]}"
    listing = gra.fetch(f"{POMBASE_BASE}/web-json/go-cam/", folder / "index.html")
    ids = gocam_ids(listing.read_text())
    if not ids:
        raise ValueError(
            f"no GO-CAM model ids in {listing}; delete it and its .source.yaml "
            "sidecar so that the listing is fetched again"
        )
    for mid in ids:
        gra.fetch(f"{POMBASE_BASE}/web-json/go-cam/{mid}.yaml", folder / f"{mid}.yaml")
    return folder


def date_modified(path: Path) -> str:
    """The ``date_modified`` of a gocam-py YAML file, read from its header."""
    with path.open() as fh:
        for line in fh:
            if line.startswith("date_modified:"):
                return line.split(":", 1)[1].strip().strip("'\"")
            if line.startswith("activities:"):
                break
    return ""


def gocam_cache_comparison(cache: Path, release: Path) -> dict[str, Any]:
    """How the repo's ``gocams/`` cache compares with the PomBase release.

    Counts the PomBase models in the GO production list (the repo cache's
    source) and, for each model in the release, whether the repo cache has it
    and whether the release copy has a later ``date_modified``.
    """
    index = gra.download(GO_PRODUCTION_INDEX, cache / "go-production-gocam-models.json")
    go_ids = {
        e["gocam"].rsplit("/", 1)[-1]
        for e in json.loads(index.read_text())
        if "PomBase" in (e.get("groupnames") or [])
    }
    rel_ids = {p.stem for p in release.glob("*.yaml")}
    status: Counter[str] = Counter()
    for mid in sorted(rel_ids):
        src = gra.REPO / "gocams" / mid / f"{mid}-src.yaml"
        if not src.exists():
            status["missing_from_repo_cache"] += 1
            continue
        a, b = date_modified(release / f"{mid}.yaml"), date_modified(src)
        key = (
            "newer_in_release"
            if a > b
            else "same_date"
            if a == b
            else "older_in_release"
        )
        status[key] += 1
    return {
        "go_production_list": GO_PRODUCTION_INDEX,
        "pombase_models_in_go_production_list": len(go_ids),
        "pombase_release": POMBASE_RELEASE,
        "models_in_pombase_release": len(rel_ids),
        "in_go_list_not_in_release": sorted(go_ids - rel_ids),
        "release_models_against_repo_gocams": dict(sorted(status.items())),
    }


def ortholog_tally(genes_out: dict[str, Any]) -> dict[str, int]:
    """How the iMM904 orthologs of UniProt-DISJOINT pombe genes fare in iMM904.

    >>> ortholog_tally({"A": {"sources": {"uniprot": {"category": "DISJOINT"}},
    ...   "imm904_orthologs": [{"imm904_uniprot": "EC_ONLY"}]}})
    {'ortholog_disjoint_or_ec_only_in_imm904': 1}
    """
    out: Counter[str] = Counter()
    for v in genes_out.values():
        if v["sources"].get("uniprot", {}).get("category") != "DISJOINT":
            continue
        cats = {o["imm904_uniprot"] for o in v.get("imm904_orthologs", [])}
        if not cats:
            out["no_ortholog"] += 1
        elif cats == {"NOT_IN_IMM904"}:
            out["orthologs_not_in_imm904"] += 1
        elif cats & {"DISJOINT", "EC_ONLY"}:
            out["ortholog_disjoint_or_ec_only_in_imm904"] += 1
        else:
            out["ortholog_otherwise_in_imm904"] += 1
    return dict(sorted(out.items()))


def hand_check_sample(
    genes_out: dict[str, Any],
    seed: int = HAND_CHECK_SEED,
    size: int = HAND_CHECK_SIZE,
) -> dict[str, Any]:
    """A seeded random sample of UniProt-DISJOINT genes for the hand check.

    >>> g = {f"G{i}": {"symbol": None, "sources": {"uniprot": {"category": "DISJOINT"}}}
    ...      for i in range(5)}
    >>> len(hand_check_sample(g, seed=1, size=2)["genes"])
    2
    """
    population = sorted(
        g
        for g, v in genes_out.items()
        if v["sources"].get("uniprot", {}).get("category") == "DISJOINT"
    )
    genes = random.Random(seed).sample(population, min(size, len(population)))
    return {
        "source": "uniprot",
        "category": "DISJOINT",
        "seed": seed,
        "population": len(population),
        "genes": genes,
        "symbols": [genes_out[g]["symbol"] for g in genes],
    }


def load_gocams(folder: Path) -> tuple[dict[str, Activity], dict[str, Any]]:
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    acts: dict[str, Activity] = {}
    meta = {"models": 0, "activities": 0, "complex_activities": 0}
    for path in sorted(folder.glob("*.yaml")):
        doc = yaml.load(path.read_text(), Loader=loader)
        meta["models"] += 1
        mols = {m["id"]: m["term"] for m in doc.get("molecules") or []}
        for a in doc.get("activities") or []:
            eb = a.get("enabled_by") or {}
            if eb.get("type") == "EnabledByProteinComplexAssociation":
                members = [p["term"] for p in eb.get("has_part") or []]
            else:
                members = [eb.get("term", "")]
            genes = [m.split(":", 1)[1] for m in members if m.startswith("PomBase:")]
            act = Activity(
                id=a["id"],
                model=doc["id"],
                genes=genes,
                complex=eb.get("type") == "EnabledByProteinComplexAssociation",
                mf=(a.get("molecular_function") or {}).get("term", ""),
                occurs_in=(a.get("occurs_in") or {}).get("term"),
            )
            for ma in a.get("molecular_associations") or []:
                term = mols.get(ma["molecule"], "")
                if not term.startswith("CHEBI:"):
                    continue
                if ma["predicate"] == HAS_INPUT:
                    act.inputs.append((ma["molecule"], term))
                elif ma["predicate"] == HAS_OUTPUT:
                    act.outputs.append((ma["molecule"], term))
            for ca in a.get("causal_associations") or []:
                act.downstream.append((ca["predicate"], ca["downstream_activity"]))
            acts[act.id] = act
            meta["activities"] += 1
            meta["complex_activities"] += act.complex
    return acts, meta


def chebi_compound(ref: gra.Reference, chebi: str) -> str:
    """MetaNetX compound for a ChEBI id; a ChEBI-only compound if MetaNetX lacks it."""
    mnxm = ref.chem.get(f"chebi:{chebi.split(':')[1]}")
    if mnxm is None:
        mnxm = chebi
        ref.add_chebi(mnxm, [chebi])
    return mnxm


RELATED = ("SAME", "ISOMER", "CLASS")


def chemical_level(
    act: Activity,
    rxn: gra.ModelReaction,
    ref: gra.Reference,
    transporter: bool,
) -> str:
    """How the activity's stated chemicals sit in a model reaction.

    CHEMICAL_FULL: inputs and outputs are given and the pseudo-reaction they
    form matches the model reaction by the parent's ``chem_match``.
    CHEMICAL_CONTAINED: every stated non-currency chemical pairs (SAME, ISOMER
    or CLASS) with a compound of the model reaction, inputs and outputs on
    opposite sides; for a transporter, the input must be a transported compound.
    CHEMICAL_SOME: some do. CURRENCY_ONLY: only currency chemicals are stated.
    NONE otherwise.
    """
    ins = {chebi_compound(ref, c) for _, c in act.inputs} - ref.ignored
    outs = {chebi_compound(ref, c) for _, c in act.outputs} - ref.ignored
    if not (ins - ref.currency) and not (outs - ref.currency):
        return "CURRENCY_ONLY"
    sig = rxn.signature

    def found(x: str, pool: Iterable[str]) -> bool:
        return any(ref.relation(x, y) in RELATED for y in pool)

    if transporter:
        hits = [found(x, sig.transported) for x in (ins | outs) - ref.currency]
        return (
            "CHEMICAL_CONTAINED"
            if all(hits)
            else ("CHEMICAL_SOME" if any(hits) else "NONE")
        )
    if ins and outs and sig.complete:
        level = ref.chem_match(
            sig,
            gra.make_signature(
                [(c, "x") for c in ins], [(c, "x") for c in outs], set()
            ),
        )
        if level in gra.MATCHED:
            return "CHEMICAL_FULL"
    best = "NONE"
    for left, right in ((sig.left, sig.right), (sig.right, sig.left)):
        hits = [found(x, left) for x in ins - ref.currency] + [
            found(x, right) for x in outs - ref.currency
        ]
        if hits and all(hits):
            return "CHEMICAL_CONTAINED"
        if any(hits):
            best = "CHEMICAL_SOME"
    return best


CHEM_MATCHED = {"CHEMICAL_FULL", "CHEMICAL_CONTAINED"}


# ---------------------------------------------------------------------------
# GO-CAM comparison


def reaction_buckets(rid: str, data: ModelData) -> set[str]:
    """Location buckets of a model reaction; an e<->c transport is at the cell periphery.

    >>> d = ModelData([], {"T": {"e", "c"}, "M": {"m"}}, {}, [], Counter(), Counter())
    >>> sorted(reaction_buckets("T", d)), sorted(reaction_buckets("M", d))
    (['cell_periphery', 'cytosol', 'extracellular'], ['mitochondrion'])
    """
    comps = data.compartments[rid]
    out = {MODEL_COMPARTMENTS[c][1] for c in comps}
    if "e" in comps and ("c" in comps or "ce" in comps):
        out.add("cell_periphery")
    return out


def location_agreement(gocam_bucket: str | None, model_buckets: set[str]) -> str:
    """Compare a GO-CAM location bucket with a model reaction's buckets.

    >>> location_agreement("mitochondrion", {"mitochondrion", "cytosol"})
    'SAME'
    >>> location_agreement("cytoplasm", {"mitochondrion"})
    'COMPATIBLE'
    >>> location_agreement("cytosol", {"mitochondrion"})
    'DIFFERENT'
    >>> location_agreement(None, {"cytosol"})
    'NO_GOCAM_LOCATION'
    """
    if gocam_bucket is None:
        return "NO_GOCAM_LOCATION"
    if gocam_bucket in model_buckets:
        return "SAME"
    # GO cytoplasm contains the cytosol and every organelle bucket except nucleus.
    if gocam_bucket == "cytoplasm" and model_buckets - {"nucleus", "extracellular"}:
        return "COMPATIBLE"
    return "DIFFERENT"


def compare_gocam(
    data: ModelData,
    ann: dict[str, gra.GeneAnnotation],
    acts: dict[str, Activity],
    ref: gra.Reference,
    go: GoClosure,
    model_index: dict[str, list[gra.ModelReaction]],
) -> dict[str, Any]:
    by_gene: dict[str, list[gra.ModelReaction]] = defaultdict(list)
    for rxn in data.reactions:
        for g in rxn.genes:
            by_gene[g].append(rxn)
    gene_acts: dict[str, list[Activity]] = defaultdict(list)
    for a in acts.values():
        for g in a.genes:
            gene_acts[g].append(a)
    transporter = {a.mf: go.is_a(a.mf, TRANSPORTER_ACTIVITY) for a in acts.values()}

    # Model reactions indexed by compound key, to find chemical matches on other genes.
    # Keyed by each compound's own ids and by its ChEBI ancestors, so that a
    # generic GO-CAM chemical finds its specific model compounds and vice versa.
    keyed: dict[str, list[gra.ModelReaction]] = defaultdict(list)
    keyed_class: dict[str, list[gra.ModelReaction]] = defaultdict(list)
    for rxn in data.reactions:
        for c in rxn.signature.compounds() - ref.currency:
            for k in ref._equivalents(c) | {c}:
                keyed[k].append(rxn)
            for k in ref._ancestors(c):
                keyed_class[k].append(rxn)

    def candidates(a: Activity) -> list[gra.ModelReaction]:
        seen: dict[int, gra.ModelReaction] = {}
        for _, c in a.inputs + a.outputs:
            m = chebi_compound(ref, c)
            if m in ref.currency:
                continue
            own = ref._equivalents(m) | {m}
            hits = [x for k in own for x in keyed.get(k, []) + keyed_class.get(k, [])]
            hits += [x for k in ref._ancestors(m) for x in keyed.get(k, [])]
            for rxn in hits:
                seen[id(rxn)] = rxn
        return list(seen.values())

    # (a)+(b): per activity on a model gene, the model reactions it supports.
    act_rows: dict[str, dict[str, Any]] = {}
    genes_out: dict[str, Any] = {}
    act_level_counts: Counter[str] = Counter()
    for g in sorted(by_gene):
        if g not in gene_acts:
            continue
        rows = []
        for a in gene_acts[g]:
            rheas = {ref.norm_rhea(x) for x in ref.go2rhea.get(a.mf, ())}
            supported: dict[str, str] = {}
            chem_any = "NO_CHEMICALS" if not (a.inputs or a.outputs) else "NONE"
            for rxn in by_gene[g]:
                lvl, _ = (
                    gra.match_reaction(rxn, rheas, set(), ref)
                    if rheas
                    else ("NONE", None)
                )
                if lvl in gra.MATCHED:
                    supported[rxn.id] = f"MF_{lvl}"
                    continue
                if a.inputs or a.outputs:
                    cl = chemical_level(a, rxn, ref, transporter[a.mf])
                    if cl in CHEM_MATCHED:
                        supported[rxn.id] = cl
                    chem_any = best_chem(chem_any, cl)
            comparable = bool(rheas) or chem_any not in (
                "NO_CHEMICALS",
                "CURRENCY_ONLY",
            )
            elsewhere: list[str] = []
            if comparable and not supported:
                others: set[str] = set()
                for r in rheas:
                    others |= {m.id for m in model_index.get(r, []) if g not in m.genes}
                if a.inputs or a.outputs:
                    for rxn in candidates(a):
                        if (
                            g not in rxn.genes
                            and chemical_level(a, rxn, ref, transporter[a.mf])
                            in CHEM_MATCHED
                        ):
                            others.add(rxn.id)
                elsewhere = sorted(others)
            if supported:
                status = "ON_GENE"
            elif not comparable:
                status = "NOT_COMPARABLE"
            elif elsewhere:
                status = "IN_MODEL_OTHER_GENES"
            else:
                status = "NOT_IN_MODEL"
            act_level_counts[status] += 1
            row = {
                "activity": a.id,
                "mf": a.mf,
                "status": status,
                "mf_rhea": bool(rheas),
                "chemicals": chem_any,
                "supports": supported,
                "on_other_genes": elsewhere[:5],
                "occurs_in": a.occurs_in,
                "complex": a.complex,
            }
            rows.append(row)
            act_rows[f"{g}|{a.id}"] = row
        genes_out[g] = rows

    # Gene categories for the combined GO-CAM source.
    cats: Counter[str] = Counter()
    gene_cat: dict[str, dict[str, Any]] = {}
    for g, rows in genes_out.items():
        comparable = [r for r in rows if r["status"] != "NOT_COMPARABLE"]
        if not comparable:
            gene_cat[g] = {"category": "NO_COMPARABLE_ACTIVITY"}
            cats["NO_COMPARABLE_ACTIVITY"] += 1
            continue
        supported = {rid for r in rows for rid in r["supports"]}
        unexplained = []
        for rxn in by_gene[g]:
            if rxn.id in supported:
                continue
            partners = gra.complex_partners(rxn.gpr, g)
            if any(
                rxn.id in r["supports"] for p in partners for r in genes_out.get(p, [])
            ):
                continue
            unexplained.append(rxn.id)
        elsewhere = [r for r in comparable if r["status"] == "IN_MODEL_OTHER_GENES"]
        if not supported:
            cat = "DISJOINT"
        elif not unexplained and not elsewhere:
            cat = "AGREE"
        elif unexplained and elsewhere:
            cat = "PARTIAL_OVERLAP"
        elif unexplained:
            cat = "MODEL_EXTRA"
        else:
            cat = "ANNOTATION_ON_OTHER_GENES"
        cats[cat] += 1
        gene_cat[g] = {
            "category": cat,
            "model_reactions": len(by_gene[g]),
            "supported_model_reactions": len(supported & {r.id for r in by_gene[g]}),
            "unsupported_model_reactions": unexplained[:8],
        }

    # (d) location, per activity that supports at least one model reaction.
    loc_counts: Counter[str] = Counter()
    loc_examples: list[dict[str, Any]] = []
    for key, row in act_rows.items():
        if not row["supports"]:
            continue
        g = key.split("|")[0]
        gb = go.bucket(row["occurs_in"]) if row["occurs_in"] else None
        mb: set[str] = set()
        for rid in row["supports"]:
            mb |= reaction_buckets(rid, data)
        verdict = location_agreement(gb, mb)
        row["location"] = verdict
        loc_counts[verdict] += 1
        if verdict == "DIFFERENT":
            loc_examples.append(
                {
                    "gene": g,
                    "symbol": ann[g].symbol or None,
                    "activity": row["activity"],
                    "mf": row["mf"],
                    "gocam_occurs_in": row["occurs_in"],
                    "gocam_bucket": gb,
                    "model_reactions": sorted(row["supports"]),
                    "model_buckets": sorted(mb),
                }
            )

    loc_genes: dict[str, set[str]] = defaultdict(set)
    for key, row in act_rows.items():
        if "location" in row:
            loc_genes[row["location"]].add(key.split("|")[0])
    wiring = compare_wiring(acts, data, by_gene, act_rows, ref)
    genes_with_any = sorted(g for g in by_gene if g in gene_acts)
    return {
        "genes_with_gocam_activity": len(genes_with_any),
        "activities_on_model_genes": sum(len(v) for v in genes_out.values()),
        "activity_status": dict(sorted(act_level_counts.items())),
        "gene_categories": dict(sorted(cats.items())),
        "gene_detail": gene_cat,
        "activities": genes_out,
        "location": dict(sorted(loc_counts.items())),
        "location_genes": {k: len(v) for k, v in sorted(loc_genes.items())},
        "location_disagreements": loc_examples,
        "wiring": wiring,
    }


CHEM_ORDER = [
    "CHEMICAL_FULL",
    "CHEMICAL_CONTAINED",
    "CHEMICAL_SOME",
    "NONE",
    "CURRENCY_ONLY",
    "NO_CHEMICALS",
]


def best_chem(a: str, b: str) -> str:
    """The stronger of two chemical levels.

    >>> best_chem("NONE", "CHEMICAL_SOME")
    'CHEMICAL_SOME'
    """
    return min(a, b, key=CHEM_ORDER.index)


def compare_wiring(
    acts: dict[str, Activity],
    data: ModelData,
    by_gene: dict[str, list[gra.ModelReaction]],
    act_rows: dict[str, dict[str, Any]],
    ref: gra.Reference,
) -> dict[str, Any]:
    """(c) For GO-CAM edges between activities, is there a shared model metabolite?"""
    edges: dict[tuple[str, str], dict[str, Any]] = {}
    produced: dict[str, list[str]] = defaultdict(
        list
    )  # molecule instance -> activities
    for a in acts.values():
        for inst, _ in a.outputs:
            produced[inst].append(a.id)
    for b in acts.values():
        for inst, chebi in b.inputs:
            for aid in produced.get(inst, []):
                if aid != b.id:
                    e = edges.setdefault(
                        (aid, b.id), {"relations": set(), "chemicals": set()}
                    )
                    e["relations"].add("shared chemical")
                    e["chemicals"].add(chebi)
    for a in acts.values():
        for pred, bid in a.downstream:
            if pred in FLOW_RELATIONS and bid in acts:
                e = edges.setdefault(
                    (a.id, bid), {"relations": set(), "chemicals": set()}
                )
                e["relations"].add(FLOW_RELATIONS[pred])
                b = acts[bid]
                out_terms = {c for _, c in a.outputs}
                e["chemicals"] |= {c for _, c in b.inputs if c in out_terms}

    rxn_by_id = {r.id: r for r in data.reactions}
    counts: Counter[str] = Counter()
    disagreements = []
    for (aid, bid), e in sorted(edges.items()):
        a, b = acts[aid], acts[bid]
        ga = [g for g in a.genes if g in by_gene]
        gb = [g for g in b.genes if g in by_gene]
        if not ga or not gb:
            counts["GENE_NOT_IN_MODEL"] += 1
            continue

        def reactions(act: Activity, genes: list[str]) -> list[gra.ModelReaction]:
            sup = {
                rid
                for g in genes
                for rid in act_rows.get(f"{g}|{act.id}", {}).get("supports", {})
            }
            if sup:
                return [rxn_by_id[r] for r in sorted(sup)]
            return [r for g in genes for r in by_gene[g]]

        ra, rb = reactions(a, ga), reactions(b, gb)
        if {r.id for r in ra} & {r.id for r in rb}:
            verdict, same_comp = "SAME_REACTION", True
        else:
            # A stated chemical connects the two activities when each side has
            # a model compound related to it (SAME, ISOMER or CLASS); this
            # includes currency compounds GO-CAM names as the link (NH4+ from
            # a transporter to glutamine synthetase). Otherwise any shared
            # non-currency compound counts.
            stated = {chebi_compound(ref, c) for c in e["chemicals"]}

            def hits(s: str, rxns: list[gra.ModelReaction]) -> set[tuple[str, str]]:
                return {
                    (m, c)
                    for r in rxns
                    for m, c in data.located[r.id]
                    if ref.relation(s, m) in RELATED
                }

            via = [(hits(s, ra), hits(s, rb)) for s in stated]
            via = [(x, y) for x, y in via if x and y]
            if via:
                verdict = "CONNECTED_VIA_STATED_CHEMICAL"
                same_comp = any({c for _, c in x} & {c for _, c in y} for x, y in via)
            else:
                la = {lc for r in ra for lc in data.located[r.id]}
                lb = {lc for r in rb for lc in data.located[r.id]}
                common = ({m for m, _ in la} & {m for m, _ in lb}) - ref.currency
                same_comp = bool({lc for lc in la if lc[0] in common} & lb)
                verdict = "CONNECTED_OTHER_METABOLITE" if common else "NOT_CONNECTED"
        counts[verdict] += 1
        if verdict.startswith("CONNECTED"):
            counts[
                f"{verdict}__{'same_compartment' if same_comp else 'different_compartments'}"
            ] += 1
        if verdict == "NOT_CONNECTED" or (verdict != "SAME_REACTION" and not same_comp):
            disagreements.append(
                {
                    "upstream": {"genes": ga, "activity": aid, "mf": a.mf},
                    "downstream": {"genes": gb, "activity": bid, "mf": b.mf},
                    "relations": sorted(e["relations"]),
                    "stated_chemicals": sorted(e["chemicals"]),
                    "verdict": verdict,
                    "shared_in_same_compartment": same_comp,
                    "upstream_reactions": [r.id for r in ra][:6],
                    "downstream_reactions": [r.id for r in rb][:6],
                }
            )
    return {
        "edges": len(edges),
        "verdicts": dict(sorted(counts.items())),
        "disagreements": disagreements,
    }


# ---------------------------------------------------------------------------
# iMM904 orthologs


def imm904_context(
    cache: Path, genes: Iterable[str]
) -> dict[str, list[dict[str, Any]]]:
    """For each pombe gene, its budding-yeast orthologs' iMM904 categories (UniProt)."""
    path = gra.fetch(
        f"{POMBASE_BASE}/exports/pombe-cerevisiae-orthologs-with-systematic-ids.txt.gz",
        cache / f"{POMBASE_RELEASE}-pombe-cerevisiae-orthologs.txt.gz",
    )
    orth: dict[str, list[str]] = defaultdict(list)
    with gzip.open(path, "rt") as fh:
        for line in fh:
            sp, sc = line.rstrip("\n").split("\t")[:2]
            orth[sp].append(sc)
    imm = yaml.load(
        (HERE.parent / "out" / "iMM904_genes.yaml").read_text(),
        Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader),
    )
    out = {}
    for g in genes:
        rows = []
        for sc in orth.get(g, []):
            rec = imm.get(sc)
            rows.append(
                {
                    "gene": sc,
                    "symbol": rec["symbol"] if rec else None,
                    "imm904_uniprot": rec["sources"].get("uniprot", {}).get("category")
                    if rec
                    else "NOT_IN_IMM904",
                }
            )
        out[g] = rows
    return out


# ---------------------------------------------------------------------------
# Driver


def align(cache: Path, ref: gra.Reference) -> dict[str, Any]:
    ref.start_model()
    data = load_pomgem(fetch_pomgem(cache), ref, cache)
    rxns = data.reactions
    by_gene: dict[str, list[gra.ModelReaction]] = defaultdict(list)
    for rxn in rxns:
        for g in rxn.genes:
            by_gene[g].append(rxn)
    genes = set(by_gene)
    ann = gene_annotations(genes, cache, ref)
    release = fetch_gocams(cache)
    acts, gocam_meta = load_gocams(release)
    for g in genes:
        mfs = {a.mf for a in acts.values() if g in a.genes}
        if mfs:
            ann[g].rheas["gocam_mf"] = {
                ref.norm_rhea(x) for t in mfs for x in ref.go2rhea.get(t, ())
            }
    model_index = gra.index_model_by_rhea(rxns, ref)

    summary: dict[str, Any] = {
        "model": MODEL_ID,
        "organism": CFG.organism,
        "gene_associated_reactions": len(rxns),
        "reactions_with_all_compounds_mapped": sum(r.signature.complete for r in rxns),
        "reactions_with_mnxr": sum(bool(r.mnxr) for r in rxns),
        "reaction_mnxr_route": dict(sorted(data.reaction_mnxr_route.items())),
        "compound_mapping": dict(sorted(gra.MAPPING[MODEL_ID].items())),
        "compound_mapping_by_xref": dict(sorted(data.compound_route.items())),
        "genes": len(genes),
        "gene_labels_not_systematic_ids": data.unmapped_gene_labels,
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
            "ec_category": gra.ec_category(model_ecs, a.uniprot_ec)
            if a.accessions
            else None,
            "model_reactions": len(by_gene[g]),
            "sources": {},
        }
    for source in SOURCES:
        cats: Counter[str] = Counter()
        levels: Counter[str] = Counter()
        coverage: Counter[str] = Counter()
        for g in sorted(genes):
            if not ann[g].accessions:
                continue
            res = gra.classify_gene(g, by_gene[g], ann, source, ref, model_index)
            if res is None:
                continue
            cats[res["category"]] += 1
            for x in res.get("reactions", []):
                levels[x["level"]] += 1
            for v in res.get("annotated", {}).values():
                coverage[v] += 1
            genes_out[g]["sources"][source] = gra.compact(res, by_gene[g])
        summary["sources"][source] = {
            "genes_assessed": sum(cats.values()),
            "gene_categories": dict(sorted(cats.items())),
            "gene_reaction_pair_levels": {
                k: levels[k] for k in gra.MATCH_LEVELS if levels[k]
            },
            "annotated_reaction_coverage": dict(sorted(coverage.items())),
        }

    go = GoClosure(GO_DB)
    gocam = compare_gocam(data, ann, acts, ref, go, model_index)
    for g, v in gocam["gene_detail"].items():
        genes_out[g]["sources"]["gocam"] = v
        genes_out[g]["gocam_activities"] = [
            {k: r[k] for k in ("activity", "mf", "status", "chemicals", "occurs_in")}
            | ({"location": r["location"]} if "location" in r else {})
            | ({"supports": r["supports"]} if r["supports"] else {})
            | ({"on_other_genes": r["on_other_genes"]} if r["on_other_genes"] else {})
            for r in gocam["activities"][g]
        ]
    summary["sources"]["gocam"] = {
        "genes_assessed": sum(gocam["gene_categories"].values()),
        "gene_categories": gocam["gene_categories"],
    }
    summary["gocam"] = {
        "release": POMBASE_RELEASE,
        **gocam_meta,
        "model_genes_with_gocam_activity": gocam["genes_with_gocam_activity"],
        "activities_on_model_genes": gocam["activities_on_model_genes"],
        "activity_status": gocam["activity_status"],
        "location_activities": gocam["location"],
        "location_genes": gocam["location_genes"],
        "wiring_edges": gocam["wiring"]["edges"],
        "wiring": gocam["wiring"]["verdicts"],
    }
    disjoint = [
        g
        for g, v in genes_out.items()
        if v["sources"].get("uniprot", {}).get("category") == "DISJOINT"
        or v["sources"].get("gocam", {}).get("category") == "DISJOINT"
    ]
    ctx = imm904_context(cache, disjoint)
    for g in disjoint:
        genes_out[g]["imm904_orthologs"] = ctx[g]
    summary["reviewed_genes"] = reviewed_comparison(genes_out)
    summary["gocam_cache_comparison"] = gocam_cache_comparison(cache, release)
    summary["hand_check_sample"] = hand_check_sample(genes_out)
    summary["imm904_orthologs_of_uniprot_disjoint"] = ortholog_tally(genes_out)
    return {
        "summary": summary,
        "genes": genes_out,
        "gocam_disagreements": {
            "location": gocam["location_disagreements"],
            "wiring": gocam["wiring"]["disagreements"],
        },
    }


def reviewed_comparison(genes_out: dict[str, Any]) -> dict[str, Any]:
    """The parent's comparison, with GO-CAM added to the per-source counts."""
    out = gra.reviewed_comparison(genes_out)
    reviewed = [v for v in genes_out.values() if "aigr" in v["sources"]]
    out["categories_by_source"]["gocam"] = dict(
        sorted(
            Counter(
                v["sources"]["gocam"]["category"]
                for v in reviewed
                if "gocam" in v["sources"]
            ).items()
        )
    )
    return out


app = typer.Typer(add_completion=False)


@app.command()
def main(
    cache_dir: Path = typer.Option(
        Path("~/.cache/gem-reaction-alignment"), help="Download cache."
    ),
    out_dir: Path = typer.Option(HERE / "out", help="Output directory."),
) -> None:
    """Align pomGEM with UniProt, GO, AI Gene Review and PomBase GO-CAM annotations."""
    cache = cache_dir.expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    ref = gra.Reference(cache)
    result = align(cache, ref)
    dump = {"Dumper": gra.NoAliasDumper, "sort_keys": False, "width": 100}
    with (out_dir / f"{MODEL_ID}_genes.yaml").open("w") as fh:
        yaml.dump(result["genes"], fh, **dump)
    with (out_dir / "gocam_disagreements.yaml").open("w") as fh:
        yaml.dump(result["gocam_disagreements"], fh, **dump)
    provenance = {
        "model": f"pomGEM, {POMGEM_MEMBER} in Zenodo record {ZENODO_RECORD} (md5 of zip {POMGEM_ZIP_MD5})",
        "model_url": POMGEM_ZIP_URL,
        "gocam": f"{POMBASE_BASE}/web-json/go-cam/",
        "orthologs": f"{POMBASE_BASE}/exports/pombe-cerevisiae-orthologs-with-systematic-ids.txt.gz",
        "go_closure": "oaklib sqlite GO (entailed_edge, is_a and part_of)",
        "metanetx_version": gra.MNX_VERSION,
        "uniprot": f"rest.uniprot.org stream organism_id:{CFG.taxon}, fields accession,gene_orf,gene_primary,ec,rhea",
        "goa": f"QuickGO downloadSearch, molecular_function, taxon {CFG.taxon} exact",
        "files": [
            gra.file_provenance(path, url)
            for path, url in sorted(gra.FETCHED.items(), key=lambda kv: kv[0].name)
            if not re.fullmatch(r"[0-9a-f]{16}\.yaml", path.name)
        ],
    }
    with (out_dir / "summary.yaml").open("w") as fh:
        yaml.dump({"provenance": provenance, "model": result["summary"]}, fh, **dump)


if __name__ == "__main__":
    app()
