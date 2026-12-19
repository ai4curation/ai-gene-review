#!/usr/bin/env python3
"""Reaction-level alignment of Drosophila metabolic models with annotations and GO-CAMs.

Extends ``../gem_reaction_alignment.py`` (imported, not modified) to
*Drosophila melanogaster*:

* ``align`` aligns iDrosophila1 (main model) and Fruitfly3 (the Fruitfly1
  derivative from which the 2025 tissue models were cut) with UniProt, GO
  (split by evidence group) and the repository's reviews under
  ``genes/DROME``.
* ``gocam`` compares each model gene's reactions with its activities in the
  cached FlyBase GO-CAM models: the molecular function through rhea2go, the
  has_input/has_output chemicals, the causal wiring and the location.
* ``tissue`` tests the 32 tissue models against GO biological-process
  annotations and against GO-CAM activities placed in a cell type.
* ``sample`` prints genes for the hand check.

Usage::

    uv run python projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/fly/fly_gem_alignment.py \\
        align --cache-dir ~/.cache/gem-reaction-alignment

Downloads go under ``--cache-dir`` (``fly/`` for the fly-specific files).
"""

from __future__ import annotations

import csv
import gzip
import json
import random
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

import typer
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import gem_reaction_alignment as gra  # noqa: E402

REPO = gra.REPO
TAXON = 7227
OUT = HERE / "out"

IDROSO_SHA = "72bcc4599b94d430e5940ce50ddb09f6379d5ea0"
IDROSO_BASE = f"https://raw.githubusercontent.com/SysBioGTU/iDrosophila/{IDROSO_SHA}"
FRUITFLY_GEM_TAG = "v1.7.0"
FRUITFLY_GEM_BASE = (
    f"https://raw.githubusercontent.com/SysBioChalmers/Fruitfly-GEM/{FRUITFLY_GEM_TAG}"
)
TISSUE_SHA = "dfcd280f16284bc5964ff878e58920c573b9a9a2"
TISSUE_BASE = f"https://raw.githubusercontent.com/sunjjmoon/FlyTissueGEMs/{TISSUE_SHA}"
TISSUE_DIR = "2_making_tissue_specific_GEMs/2_tissue_specific_gems_models"
FLYBASE_RELEASE = "fb_2026_04"
FLYBASE_BASE = "https://s3ftp.flybase.org/releases/current/precomputed_files"

TISSUES = [
    "CNSSurfaceAssociatedGlialCell",
    "adultFatBody",
    "adultGlialCell",
    "adultHindgut",
    "adultOenocyte",
    "adultPeripheralNervousSystem",
    "adultReticularNeuropilAssociatedGlialCell",
    "adultTrachealCell",
    "adultVentralNervousSystem",
    "cellBodyGlialCell",
    "enteroendocrineCell",
    "eoSupportCell",
    "epithelialCell",
    "escortCell",
    "femaleReproductiveSystem",
    "follicleCell",
    "follicleCellSt_9_",
    "germlineCell",
    "gustatoryReceptorNeuron",
    "hemocyte",
    "indirectFlightMuscle",
    "legMuscleMotorNeuron",
    "legTasteBristleChemosensoryNeuron",
    "maleAccessoryGland",
    "multidendriticNeuron",
    "muscleCell",
    "perineurialGlialSheath",
    "polarFollicleCell",
    "prefollicleCell_stalkFollicleCell",
    "scolopidialNeuron",
    "spermatocyte",
    "subperineurialGlialCell",
]
NEURONAL = {
    "adultPeripheralNervousSystem",
    "adultVentralNervousSystem",
    "gustatoryReceptorNeuron",
    "legMuscleMotorNeuron",
    "legTasteBristleChemosensoryNeuron",
    "multidendriticNeuron",
    "scolopidialNeuron",
}
GLIAL = {
    "CNSSurfaceAssociatedGlialCell",
    "adultGlialCell",
    "adultReticularNeuropilAssociatedGlialCell",
    "cellBodyGlialCell",
    "perineurialGlialSheath",
    "subperineurialGlialCell",
}

# GO evidence groups. The experimental group is the one named in the task:
# EXP, IDA, IMP, IGI, IPI, IEP and the high-throughput codes.
EVIDENCE_GROUPS = {
    "go_experimental": {
        "EXP",
        "IDA",
        "IMP",
        "IGI",
        "IPI",
        "IEP",
        "HTP",
        "HDA",
        "HMP",
        "HGI",
        "HEP",
    },
    "go_phylogenetic": {"IBA", "IBD", "IKR", "IRD"},
    "go_sequence": {"ISS", "ISO", "ISA", "ISM", "IGC", "RCA"},
    "go_electronic": {"IEA"},
    "go_curator": {"TAS", "NAS", "IC"},
}
FLY_SOURCES = [
    "uniprot",
    "go",
    "go_independent",
    *EVIDENCE_GROUPS,
    "aigr",
]
AGREEING = {"AGREE", "AGREE_WHERE_COMPARABLE"}
DETAILED_SOURCES = {"uniprot", "go_experimental", "aigr"}

# Model compartments as GO cellular components.
COMPARTMENT_GO = {
    "iDrosophila1": {
        "c": "GO:0005829",
        "g": "GO:0005794",
        "i": "GO:0005758",
        "l": "GO:0005764",
        "m": "GO:0005739",
        "n": "GO:0005634",
        "p": "GO:0005777",
        "r": "GO:0005783",
        "s": "GO:0005576",
    },
    "Fruitfly3": {
        "c": "GO:0005829",
        "e": "GO:0005576",
        "g": "GO:0005794",
        "i": "GO:0005739",  # Human1 "inner mitochondria"; treated as mitochondrion
        "l": "GO:0005764",
        "m": "GO:0005739",
        "n": "GO:0005634",
        "r": "GO:0005783",
        "x": "GO:0005777",
    },
}
PLASMA_MEMBRANE = "GO:0005886"
EXTRACELLULAR = {"GO:0005576"}
CYTOSOL = "GO:0005829"

HAS_INPUT = "RO:0002233"
HAS_OUTPUT = "RO:0002234"
PROVIDES_INPUT_FOR = "RO:0002413"
CAUSAL_LABELS = {
    "RO:0002413": "provides input for",
    "RO:0012009": "constitutively upstream of",
    "RO:0002629": "directly positively regulates",
    "RO:0002630": "directly negatively regulates",
    "RO:0002304": "causally upstream of, positive effect",
    "RO:0002305": "causally upstream of, negative effect",
}


class Dumper(gra.NoAliasDumper):
    pass


def dump(data: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as fh:
        yaml.dump(data, fh, Dumper=Dumper, sort_keys=False, width=100)


def fly_cache(cache: Path) -> Path:
    return cache / "fly"


# ---------------------------------------------------------------------------
# FlyBase identifiers


class FlyIds:
    """FlyBase gene ids, symbols and synonyms from one FlyBase release."""

    def __init__(self, cache: Path) -> None:
        base = fly_cache(cache) / f"flybase_{FLYBASE_RELEASE.removeprefix('fb_')}"
        ann = gra.fetch(
            f"{FLYBASE_BASE}/genes/fbgn_annotation_ID_{FLYBASE_RELEASE}.tsv.gz",
            base / f"fbgn_annotation_ID_{FLYBASE_RELEASE}.tsv.gz",
        )
        syn = gra.fetch(
            f"{FLYBASE_BASE}/synonyms/fb_synonym_{FLYBASE_RELEASE}.tsv.gz",
            base / f"fb_synonym_{FLYBASE_RELEASE}.tsv.gz",
        )
        self.current: set[str] = set()
        self.secondary: dict[str, set[str]] = defaultdict(set)
        self.symbol: dict[str, str] = {}
        with gzip.open(ann, "rt") as fh:
            for line in fh:
                if line.startswith("#") or not line.strip():
                    continue
                cols = line.rstrip("\n").split("\t")
                if cols[1] != "Dmel":
                    continue
                self.current.add(cols[2])
                self.symbol[cols[2]] = cols[0]
                for s in filter(None, cols[3].split(",")):
                    self.secondary[s].add(cols[2])
        self.by_symbol: dict[str, set[str]] = defaultdict(set)
        self.by_synonym: dict[str, set[str]] = defaultdict(set)
        with gzip.open(syn, "rt") as fh:
            for line in fh:
                if line.startswith("#") or not line.startswith("FBgn"):
                    continue
                cols = line.rstrip("\n").split("\t") + [""] * 6
                if cols[1] != "Dmel":
                    continue
                self.by_symbol[cols[2]].add(cols[0])
                for s in filter(None, cols[5].split("|")):
                    self.by_synonym[s].add(cols[0])

    def resolve(self, fbgn: str) -> tuple[str | None, str]:
        """A model's FBgn as the current primary FBgn, with how it was resolved."""
        if fbgn in self.current:
            return fbgn, "current"
        hits = self.secondary.get(fbgn, set())
        if len(hits) == 1:
            return next(iter(hits)), "secondary"
        return None, "ambiguous_secondary" if hits else "unknown"

    def resolve_symbol(self, symbol: str, hint: str | None) -> tuple[str | None, str]:
        """A model's gene symbol as a current FBgn.

        ``hint`` is the FBgn the model's own orthology table gives for the
        symbol; it is used first. Then the current symbol, then a unique
        synonym (both case-sensitive).
        """
        if hint:
            fb, how = self.resolve(hint)
            if fb:
                return fb, f"model_table_{how}"
        hits = self.by_symbol.get(symbol, set()) & self.current
        if len(hits) == 1:
            return next(iter(hits)), "current_symbol"
        hits = self.by_synonym.get(symbol, set()) & self.current
        if len(hits) == 1:
            return next(iter(hits)), "unique_synonym"
        return None, "ambiguous_synonym" if hits else "unknown"


# ---------------------------------------------------------------------------
# Models


def read_xlsx(path: Path, sheet: str) -> list[dict[str, Any]]:
    """Rows of an iDrosophila1 annotation sheet (header on row 2, column B on)."""
    import openpyxl

    ws = openpyxl.load_workbook(path, read_only=True)[sheet]
    rows = list(ws.iter_rows(values_only=True))
    header = [h for h in rows[1][1:]]
    out = []
    for row in rows[2:]:
        vals = row[1 : 1 + len(header)]
        if vals[0] is None:
            continue
        out.append({h: v for h, v in zip(header, vals) if h})
    return out


def split_ids(value: Any) -> list[str]:
    """Split a cell holding one or several identifiers.

    >>> split_ids("CHEBI:1;CHEBI:2")
    ['CHEBI:1', 'CHEBI:2']
    >>> split_ids(25291)
    ['25291']
    >>> split_ids(None)
    []
    """
    if value is None:
        return []
    return [v.strip() for v in re.split(r"[;,|]", str(value)) if v.strip()]


def resolve_met(
    ref: gra.Reference,
    model_id: str,
    base: str,
    name: str,
    chebis: list[str],
    keggs: list[str],
    biggs: list[str],
    mnx: list[str],
    formula: str | None,
) -> str:
    """Map a model metabolite to MetaNetX: the model's own MetaNetX id when it
    is a current, structured MetaNetX compound, otherwise the shared resolver
    (ChEBI, KEGG, BiGG, exact ChEBI name, model formula)."""
    chebis = ["CHEBI:" + c.split(":")[-1] for c in chebis if c.split(":")[-1].isdigit()]
    own = next((m for m in mnx if ref.informative(m)), None)
    if own:
        ref.last_resolution = "model_mnx"
        mnxm = own
        if formula and mnxm not in ref.formula:
            ref.formula[mnxm] = formula
    else:
        mnxm = ref.resolve_compound(
            [f"chebi:{c.split(':')[1]}" for c in chebis]
            + [f"kegg.compound:{k}" for k in keggs]
            + [f"bigg.metabolite:{b}" for b in biggs],
            name=name,
            formula=formula,
            fallback_id=f"{model_id}:{base}",
        )
    ref.add_chebi(mnxm, chebis)
    gra.MAPPING[model_id][ref.last_resolution] += 1
    return mnxm


def known_mnxr(ref: gra.Reference) -> set[str]:
    return set(ref.bigg_mnxr.values()) | set(ref.rhea_mnxr.values())


def build_reaction(
    ref: gra.Reference,
    model_id: str,
    rid: str,
    name: str,
    rule: str,
    stoich: dict[str, float],
    mets: dict[str, tuple[str, str]],
    ecs: Iterable[str],
    rheas: Iterable[str],
    mnxrs: Iterable[str],
    biggs: Iterable[str],
    mnxr_set: set[str],
) -> gra.ModelReaction | None:
    left = [mets[m] for m, c in stoich.items() if c < 0]
    right = [mets[m] for m, c in stoich.items() if c > 0]
    if gra.is_boundary(rid, len(left), len(right)) or not rule.strip():
        return None
    tree = gra.parse_gpr(rule)
    mnxr = next((m for m in mnxrs if m in mnxr_set), None)
    if mnxr is None:
        mnxr = next((ref.bigg_mnxr[b] for b in biggs if b in ref.bigg_mnxr), None)
    eq = " + ".join(m for m, c in stoich.items() if c < 0)
    eq += " -> " + " + ".join(m for m, c in stoich.items() if c > 0)
    return gra.ModelReaction(
        id=rid,
        name=name,
        genes=gra.gpr_genes(tree),
        gpr=tree,
        rule=rule,
        ecs=gra.ec_full(ecs),
        rheas={ref.norm_rhea(x) for x in rheas},
        mnxr=mnxr,
        signature=gra.mark_comparable(
            gra.make_signature(left, right, ref.ignored), model_id, ref
        ),
        equation=eq,
    )


def load_idrosophila1(
    cache: Path, ref: gra.Reference
) -> tuple[list[gra.ModelReaction], dict[str, tuple[str, str]]]:
    """iDrosophila1 1.1.0 (JSON) with its annotation workbook.

    Returns the reactions and the metabolite map (model id -> (MetaNetX id,
    compartment)).
    """
    d = fly_cache(cache) / "idrosophila1_72bcc45"
    model = json.loads(
        gra.fetch(
            f"{IDROSO_BASE}/Model/iDrosophila1.json", d / "iDrosophila1.json"
        ).read_text()
    )
    xlsx = gra.fetch(
        f"{IDROSO_BASE}/Annotation/iDrosophila1_annotation.xlsx",
        d / "iDrosophila1_annotation.xlsx",
    )
    met_ann = {r["Metabolite ID"]: r for r in read_xlsx(xlsx, "Metabolites")}
    rxn_ann = {r["Reaction ID"]: r for r in read_xlsx(xlsx, "Reactions")}
    mets: dict[str, tuple[str, str]] = {}
    for m in model["metabolites"]:
        a = met_ann.get(m["id"], {})
        base = m["id"].split("[")[0]
        mnxm = resolve_met(
            ref,
            "iDrosophila1",
            base,
            m.get("name", ""),
            split_ids(a.get("ChEBI ID")),
            split_ids(a.get("KEGG ID")),
            split_ids(a.get("BiGG ID")),
            split_ids(a.get("MetaNetX ID")),
            gra.neutral_formula(m.get("formula") or "", "0"),
        )
        mets[m["id"]] = (mnxm, m["compartment"])
    mnxr_set = known_mnxr(ref)
    out = []
    for r in model["reactions"]:
        a = rxn_ann.get(r["id"], {})
        rxn = build_reaction(
            ref,
            "iDrosophila1",
            r["id"],
            str(a.get("Equation Description") or r.get("name", "")).strip(),
            r.get("gene_reaction_rule", ""),
            r["metabolites"],
            mets,
            split_ids(a.get("EC Number")),
            split_ids(a.get("Rhea ID")),
            split_ids(a.get("MetaNetX ID")),
            split_ids(a.get("BiGG ID")),
            mnxr_set,
        )
        if rxn:
            out.append(rxn)
    return out, mets


def fruitfly_tables(cache: Path) -> tuple[dict[str, dict], dict[str, dict]]:
    """Fruitfly-GEM v1.7.0 metabolite and reaction annotation tables."""
    d = fly_cache(cache) / "fruitfly_gem_v1.7.0"
    tables = []
    for name in ("metabolites.tsv", "reactions.tsv"):
        path = gra.fetch(f"{FRUITFLY_GEM_BASE}/model/{name}", d / name)
        with path.open() as fh:
            tables.append(
                {r[next(iter(r))]: r for r in csv.DictReader(fh, delimiter="\t")}
            )
    return tables[0], tables[1]


def fruitfly_symbol_hints(cache: Path) -> dict[str, str]:
    """Fly symbol -> FBgn as used in Fruitfly-GEM's human-to-fly ortholog table."""
    path = gra.fetch(
        f"{FRUITFLY_GEM_BASE}/data/human2FruitflyOrthologs.tsv",
        fly_cache(cache) / "fruitfly_gem_v1.7.0" / "human2FruitflyOrthologs.tsv",
    )
    hints: dict[str, set[str]] = defaultdict(set)
    with path.open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            hints[r["toSymbol"]].add(r["toGeneId"].removeprefix("FB:"))
    return {k: next(iter(v)) for k, v in hints.items() if len(v) == 1}


def load_mat_model(path: Path, key: str | None = None) -> dict[str, Any]:
    import scipy.io as sio

    data = sio.loadmat(path, simplify_cells=True)
    key = key or next(k for k in data if not k.startswith("__"))
    return data[key]


def as_str(v: Any) -> str:
    return v if isinstance(v, str) else ""


def load_fruitfly3(
    cache: Path, ref: gra.Reference
) -> tuple[list[gra.ModelReaction], dict[str, tuple[str, str]]]:
    """Fruitfly3 (Fruitfly1 with the 2025 study's gene and EC additions)."""
    d = fly_cache(cache) / "flytissuegems_dfcd280"
    m = load_mat_model(
        gra.fetch(
            f"{TISSUE_BASE}/1_Gene_EC_annotataion_update/models/fruitfly3.mat",
            d / "fruitfly3.mat",
        )
    )
    met_ann, rxn_ann = fruitfly_tables(cache)
    comps = list(m["comps"])
    mets: dict[str, tuple[str, str]] = {}
    for i, mid in enumerate(m["mets"]):
        a = met_ann.get(f'"{mid}"', met_ann.get(mid, {}))
        a = {k.strip('"'): str(v).strip('"') for k, v in a.items()}
        comp = comps[int(m["metComps"][i]) - 1]
        mnxm = resolve_met(
            ref,
            "Fruitfly3",
            a.get("metsNoComp") or mid[:-1],
            as_str(m["metNames"][i]),
            split_ids(a.get("metChEBIID")),
            split_ids(a.get("metKEGGID")),
            split_ids(a.get("metBiGGID")),
            split_ids(a.get("metMetaNetXID")),
            gra.neutral_formula(
                as_str(m["metFormulas"][i]), str(int(m["metCharges"][i]))
            ),
        )
        mets[mid] = (mnxm, comp)
    S = m["S"].tocsc()
    mnxr_set = known_mnxr(ref)
    out = []
    for j, rid in enumerate(m["rxns"]):
        col = S[:, [j]].tocoo()
        stoich = {m["mets"][i]: float(v) for i, v in zip(col.row, col.data)}
        a = rxn_ann.get(f'"{rid}"', rxn_ann.get(rid, {}))
        a = {k.strip('"'): str(v).strip('"') for k, v in a.items()}
        rxn = build_reaction(
            ref,
            "Fruitfly3",
            rid,
            as_str(m["rxnNames"][j]),
            as_str(m["grRules"][j]),
            stoich,
            mets,
            split_ids(as_str(m["eccodes"][j]).replace("EC:", "")),
            [x.replace("RHEA:", "") for x in split_ids(a.get("rxnRheaID"))],
            split_ids(a.get("rxnMetaNetXID")),
            split_ids(a.get("rxnBiGGID")),
            mnxr_set,
        )
        if rxn:
            out.append(rxn)
    return out, mets


# ---------------------------------------------------------------------------
# Annotations


def fetch_uniprot_fly(cache: Path) -> Path:
    params = urllib.parse.urlencode(
        {
            "query": f"organism_id:{TAXON}",
            "fields": "accession,reviewed,gene_primary,xref_flybase,ec,rhea",
            "format": "tsv",
        }
    )
    return gra.fetch(
        f"https://rest.uniprot.org/uniprotkb/stream?{params}",
        cache / f"uniprot_{TAXON}_flybase.tsv",
    )


def fetch_goa_fly(cache: Path, aspect: str) -> Path:
    """QuickGO annotations for the fly with the GO evidence code column."""
    dest = cache / f"goa_{TAXON}_{aspect}_evidence.tsv"
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    params = urllib.parse.urlencode(
        {
            "taxonId": TAXON,
            "taxonUsage": "exact",
            "aspect": aspect,
            "geneProductType": "protein",
            "selectedFields": "geneProductId,symbol,qualifier,goId,goEvidence,reference,assignedBy",
            "downloadLimit": 2000000,
        }
    )
    print(
        f"downloading QuickGO {aspect} annotations for taxon {TAXON}", file=sys.stderr
    )
    req = urllib.request.Request(
        f"https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?{params}",
        headers={"Accept": "text/tsv"},
    )
    with urllib.request.urlopen(req) as resp, dest.open("wb") as out:
        while chunk := resp.read(1 << 20):
            out.write(chunk)
    return dest


def evidence_group(code: str) -> str | None:
    """
    >>> evidence_group("IMP"), evidence_group("IBA"), evidence_group("IEA"), evidence_group("ND")
    ('go_experimental', 'go_phylogenetic', 'go_electronic', None)
    """
    for group, codes in EVIDENCE_GROUPS.items():
        if code in codes:
            return group
    return None


def load_goa_fly(path: Path) -> dict[str, dict[str, set[str]]]:
    """accession -> source -> GO terms (positive annotations only)."""
    out: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    with path.open() as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            if row["QUALIFIER"].startswith("NOT"):
                continue
            acc = row["GENE PRODUCT ID"].split(":")[-1].split("-")[0]
            term = row["GO TERM"]
            out[acc]["go"].add(term)
            if row["REFERENCE"] not in gra.DERIVED_GO_REFS:
                out[acc]["go_independent"].add(term)
            group = evidence_group(row["GO EVIDENCE CODE"])
            if group:
                out[acc][group].add(term)
    return out


def flybase_uniprot(cache: Path) -> dict[str, set[str]]:
    """FBgn -> UniProt accessions from FlyBase's own accession table."""
    path = gra.fetch(
        f"{FLYBASE_BASE}/genes/fbgn_NAseq_Uniprot_{FLYBASE_RELEASE}.tsv.gz",
        fly_cache(cache)
        / f"flybase_{FLYBASE_RELEASE.removeprefix('fb_')}"
        / f"fbgn_NAseq_Uniprot_{FLYBASE_RELEASE}.tsv.gz",
    )
    out: dict[str, set[str]] = defaultdict(set)
    with gzip.open(path, "rt") as fh:
        for line in fh:
            cols = line.rstrip("\n").split("\t")
            if line.startswith("#") or len(cols) < 6 or cols[1] != "Dmel":
                continue
            if cols[5]:
                out[cols[2]].add(cols[5])
    return out


def load_uniprot_fly(
    path: Path, fb_table: dict[str, set[str]]
) -> dict[str, list[dict[str, Any]]]:
    """FBgn -> UniProt records, joined through UniProt's FlyBase cross-reference
    and FlyBase's UniProt accession table (union)."""
    by_acc: dict[str, dict[str, Any]] = {}
    by_fbgn: dict[str, list[dict[str, Any]]] = defaultdict(list)
    with path.open() as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            rec = {
                "accession": row["Entry"],
                "reviewed": row["Reviewed"] == "reviewed",
                "symbol": row["Gene Names (primary)"],
                "ec": {e.strip() for e in row["EC number"].split(";") if e.strip()},
                "rhea": set(row["Rhea ID"].split()),
            }
            by_acc[rec["accession"]] = rec
            for fb in filter(None, row["FlyBase"].split(";")):
                by_fbgn[fb.strip()].append(rec)
    for fb, accs in fb_table.items():
        have = {r["accession"] for r in by_fbgn.get(fb, [])}
        for acc in sorted(accs - have):
            if acc in by_acc:
                by_fbgn[fb].append(by_acc[acc])
    return by_fbgn


@dataclass
class FlyGene:
    model_id: str
    fbgn: str | None
    resolution: str
    ann: gra.GeneAnnotation = field(default_factory=gra.GeneAnnotation)


def fly_annotations(
    gene_fbgn: dict[str, tuple[str | None, str]],
    cache: Path,
    ref: gra.Reference,
) -> dict[str, FlyGene]:
    uni = load_uniprot_fly(fetch_uniprot_fly(cache), flybase_uniprot(cache))
    goa = load_goa_fly(fetch_goa_fly(cache, "molecular_function"))
    reviews = gra.index_reviews(REPO / "genes" / "DROME")
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    out = {}
    for gene, (fbgn, how) in gene_fbgn.items():
        fg = FlyGene(gene, fbgn, how)
        recs = uni.get(fbgn, []) if fbgn else []
        a = fg.ann
        a.accessions = sorted(r["accession"] for r in recs)
        a.symbol = ";".join(
            sorted({r["symbol"] for r in recs if r["symbol"] and r["reviewed"]})
            or sorted({r["symbol"] for r in recs if r["symbol"]})[:1]
        )
        a.uniprot_ec = gra.ec_full(e for r in recs for e in r["ec"])
        a.rheas["uniprot"] = {ref.norm_rhea(x) for r in recs for x in r["rhea"]}
        for src in ["go", "go_independent", *EVIDENCE_GROUPS]:
            terms = {t for acc in a.accessions for t in goa.get(acc, {}).get(src, ())}
            a.rheas[src] = {
                ref.norm_rhea(x) for t in terms for x in ref.go2rhea.get(t, ())
            }
        paths = [reviews[acc] for acc in a.accessions if acc in reviews]
        if paths:
            a.review = str(paths[0].relative_to(REPO))
            terms = set()
            for p in paths:
                with p.open() as fh:
                    terms |= gra.review_terms(yaml.load(fh, Loader=loader) or {})
            a.rheas["aigr"] = {
                ref.norm_rhea(x) for t in terms for x in ref.go2rhea.get(t, ())
            }
        out[gene] = fg
    return out


def model_gene_fbgn(
    model_id: str, genes: Iterable[str], ids: FlyIds, cache: Path
) -> dict[str, tuple[str | None, str]]:
    if model_id == "iDrosophila1":
        return {g: ids.resolve(g) for g in genes}
    hints = fruitfly_symbol_hints(cache)
    return {g: ids.resolve_symbol(g, hints.get(g)) for g in genes}


# ---------------------------------------------------------------------------
# Baseline alignment


def load_model(
    model_id: str, cache: Path, ref: gra.Reference
) -> tuple[list[gra.ModelReaction], dict[str, tuple[str, str]]]:
    if model_id == "iDrosophila1":
        return load_idrosophila1(cache, ref)
    return load_fruitfly3(cache, ref)


@dataclass
class Aligned:
    model_id: str
    rxns: list[gra.ModelReaction]
    mets: dict[str, tuple[str, str]]
    by_gene: dict[str, list[gra.ModelReaction]]
    genes: dict[str, FlyGene]
    index: Any


def prepare(model_id: str, cache: Path, ref: gra.Reference, ids: FlyIds) -> Aligned:
    rxns, mets = load_model(model_id, cache, ref)
    by_gene: dict[str, list[gra.ModelReaction]] = defaultdict(list)
    for rxn in rxns:
        for g in rxn.genes:
            by_gene[g].append(rxn)
    fb = model_gene_fbgn(model_id, by_gene, ids, cache)
    genes = fly_annotations(fb, cache, ref)
    return Aligned(
        model_id, rxns, mets, by_gene, genes, gra.index_model_by_rhea(rxns, ref)
    )


def classify_all(al: Aligned, ref: gra.Reference) -> dict[str, dict[str, Any]]:
    ann = {g: fg.ann for g, fg in al.genes.items()}
    results: dict[str, dict[str, Any]] = defaultdict(dict)
    for g in sorted(al.by_gene):
        if not ann[g].accessions:
            continue
        for src in FLY_SOURCES:
            res = gra.classify_gene(g, al.by_gene[g], ann, src, ref, al.index)
            if res is not None:
                results[g][src] = res
    return results


def agreement(cats: Counter[str]) -> dict[str, Any]:
    named = sum(v for k, v in cats.items() if k != "NO_ANNOTATED_REACTION")
    agree = sum(cats[k] for k in AGREEING)
    return {
        "genes_with_annotated_reaction": named,
        "agree": agree,
        "agree_fraction": round(agree / named, 3) if named else None,
    }


def summarise(
    al: Aligned, results: dict[str, dict[str, Any]], ref: gra.Reference
) -> tuple[dict[str, Any], dict[str, Any]]:
    fb_res = Counter(fg.resolution for fg in al.genes.values())
    summary: dict[str, Any] = {
        "model": al.model_id,
        "gene_associated_reactions": len(al.rxns),
        "reactions_with_all_compounds_mapped": sum(
            r.signature.complete for r in al.rxns
        ),
        "reactions_with_rhea_xref": sum(bool(r.rheas) for r in al.rxns),
        "reactions_with_mnxr": sum(bool(r.mnxr) for r in al.rxns),
        "metabolites": len(al.mets),
        "compound_mapping": dict(sorted(gra.MAPPING[al.model_id].items())),
        "genes": len(al.by_gene),
        "gene_id_resolution": dict(sorted(fb_res.items())),
        "genes_mapped_to_uniprot": sum(
            bool(fg.ann.accessions) for fg in al.genes.values()
        ),
        "genes_with_review": sum(bool(fg.ann.review) for fg in al.genes.values()),
        "sources": {},
    }
    genes_out: dict[str, Any] = {}
    for g in sorted(al.by_gene):
        fg = al.genes[g]
        model_ecs = set().union(*(r.ecs for r in al.by_gene[g]))
        genes_out[g] = {
            "fbgn": fg.fbgn,
            "symbol": fg.ann.symbol or None,
            "accessions": fg.ann.accessions,
            "review": fg.ann.review,
            "ec_category": gra.ec_category(model_ecs, fg.ann.uniprot_ec)
            if fg.ann.accessions
            else None,
            "model_reactions": len(al.by_gene[g]),
            "sources": {},
        }
    for src in FLY_SOURCES:
        cats: Counter[str] = Counter()
        levels: Counter[str] = Counter()
        coverage: Counter[str] = Counter()
        for g, by_src in results.items():
            res = by_src.get(src)
            if res is None:
                continue
            cats[res["category"]] += 1
            for x in res.get("reactions", []):
                levels[x["level"]] += 1
            for v in res.get("annotated", {}).values():
                coverage[v] += 1
            # Full detail for the sources the write-up reads; category only
            # for the other evidence groups, to keep the output small.
            genes_out[g]["sources"][src] = (
                gra.compact(res, al.by_gene[g])
                if src in DETAILED_SOURCES
                else {"category": res["category"]}
            )
        summary["sources"][src] = {
            "genes_assessed": sum(cats.values()),
            **agreement(cats),
            "gene_categories": dict(sorted(cats.items())),
            "gene_reaction_pair_levels": {
                k: levels[k] for k in gra.MATCH_LEVELS if levels[k]
            },
            "annotated_reaction_coverage": dict(sorted(coverage.items())),
        }
    # Annotated Rhea reactions MetaNetX 4.5 has no equation for can only match
    # through a model Rhea cross-reference.
    named = {r for fg in al.genes.values() for r in fg.ann.rheas.get("uniprot", ())}
    summary["uniprot_rhea_without_metanetx_equation"] = {
        "annotated_rhea": len(named),
        "without_equation": sum(ref.rhea_signature(r) is None for r in named),
    }
    summary["evidence_split"] = evidence_split(results)
    summary["reviewed_genes"] = gra.reviewed_comparison(genes_out)
    summary["fly_evidence_conflicts"] = fly_conflicts(results, genes_out)
    return summary, genes_out


def evidence_split(results: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Agreement per evidence group on the genes each pair of groups shares.

    Comparing raw rates across groups mixes gene sets (experimental rows name
    reactions for fewer, better-studied genes), so each homology-based group is
    also compared with the experimental group on the genes both name a
    reaction for.
    """
    out: dict[str, Any] = {}
    exp = "go_experimental"
    for grp in ["go_phylogenetic", "go_sequence", "go_electronic", "go_curator"]:
        both = [
            g
            for g, r in results.items()
            if r.get(exp, {}).get("category", "NO_ANNOTATED_REACTION")
            != "NO_ANNOTATED_REACTION"
            and r.get(grp, {}).get("category", "NO_ANNOTATED_REACTION")
            != "NO_ANNOTATED_REACTION"
        ]
        a_exp = sum(results[g][exp]["category"] in AGREEING for g in both)
        a_grp = sum(results[g][grp]["category"] in AGREEING for g in both)
        moves: Counter[str] = Counter()
        for g in both:
            moves[
                f"{'agree' if results[g][exp]['category'] in AGREEING else 'disagree'}"
                f"_exp__{'agree' if results[g][grp]['category'] in AGREEING else 'disagree'}"
                f"_{grp.removeprefix('go_')}"
            ] += 1
        out[f"experimental_vs_{grp.removeprefix('go_')}"] = {
            "shared_genes": len(both),
            "agree_experimental": a_exp,
            "agree_other": a_grp,
            "joint": dict(sorted(moves.items())),
        }
    # genes whose only reaction-naming GO evidence is non-experimental
    only = Counter()
    for g, r in results.items():
        has_exp = r.get(exp, {}).get("category", "NO_ANNOTATED_REACTION") != (
            "NO_ANNOTATED_REACTION"
        )
        has_go = r.get("go", {}).get("category", "NO_ANNOTATED_REACTION") != (
            "NO_ANNOTATED_REACTION"
        )
        if has_go:
            only["go_names_reaction"] += 1
            only[
                "experimental_names_reaction" if has_exp else "no_experimental_reaction"
            ] += 1
    out["go_reaction_evidence_basis"] = dict(sorted(only.items()))
    return out


DISAGREE = {"DISJOINT", "EC_ONLY"}


def fly_conflicts(
    results: dict[str, dict[str, Any]], genes_out: dict[str, Any]
) -> dict[str, Any]:
    """Where the model's gene assignment disagrees with fly-specific evidence.

    Fly-specific evidence is experimental GO or a repository review. Two kinds:
    the gene's model reactions share nothing with that evidence (DISJOINT or
    EC_ONLY), or the reaction the evidence names is in the model under other
    genes only.
    """
    out: dict[str, Any] = {}
    for src in ("go_experimental", "aigr"):
        disjoint, elsewhere = [], []
        for g, r in sorted(results.items()):
            res = r.get(src)
            if not res:
                continue
            sym = genes_out[g]["symbol"] or g
            if res["category"] in DISAGREE:
                disjoint.append(f"{g} {sym}")
            if any(
                v == "IN_MODEL_OTHER_GENES" for v in res.get("annotated", {}).values()
            ):
                elsewhere.append(f"{g} {sym}")
        out[src] = {
            "model_reactions_disjoint_from_evidence": disjoint,
            "evidence_reaction_on_other_genes_only": elsewhere,
        }
    return out


# ---------------------------------------------------------------------------
# GO-CAM


@dataclass
class Activity:
    id: str
    model: str
    title: str
    gene: str | None
    complex_: bool
    mf: str | None
    occurs_in: str | None
    occurs_in_context: str | None
    part_of: str | None
    part_of_context: str | None
    inputs: list[str]
    outputs: list[str]
    input_nodes: list[str]
    output_nodes: list[str]
    downstream: list[tuple[str, str]]


def load_gocams(ids: FlyIds) -> tuple[list[Activity], dict[str, Any]]:
    """Activities of every cached fly GO-CAM (taxon 7227 in gocams/index.tsv)."""
    with (REPO / "gocams" / "index.tsv").open() as fh:
        fly = sorted(
            {
                r["model_id"]
                for r in csv.DictReader(fh, delimiter="\t")
                if r["taxon"] == f"NCBITaxon:{TAXON}"
            }
        )
    acts: list[Activity] = []
    dates = Counter()
    resolution = Counter()
    for mid in fly:
        d = yaml.safe_load((REPO / "gocams" / mid / f"{mid}-src.yaml").read_text())
        dates[str(d.get("date_modified", ""))[:7]] += 1
        mol = {m["id"]: m["term"] for m in d.get("molecules") or []}
        for a in d.get("activities") or []:
            eb = a.get("enabled_by") or {}
            gene = None
            if eb.get("term", "").startswith("FB:"):
                gene, how = ids.resolve(eb["term"].removeprefix("FB:"))
                resolution[how] += 1
            ins, outs, in_nodes, out_nodes = [], [], [], []
            for ma in a.get("molecular_associations") or []:
                term = mol.get(ma["molecule"])
                if ma.get("predicate") == HAS_INPUT:
                    in_nodes.append(ma["molecule"])
                    if term:
                        ins.append(term)
                elif ma.get("predicate") == HAS_OUTPUT:
                    out_nodes.append(ma["molecule"])
                    if term:
                        outs.append(term)
            oi = a.get("occurs_in") or {}
            po = a.get("part_of") or {}
            acts.append(
                Activity(
                    id=a["id"],
                    model=mid,
                    title=d.get("title", ""),
                    gene=gene,
                    complex_=eb.get("type") == "EnabledByProteinComplexAssociation",
                    mf=(a.get("molecular_function") or {}).get("term"),
                    occurs_in=oi.get("term"),
                    occurs_in_context=(oi.get("part_of") or {}).get("term"),
                    part_of=po.get("term"),
                    part_of_context=(po.get("part_of") or {}).get("term"),
                    inputs=ins,
                    outputs=outs,
                    input_nodes=in_nodes,
                    output_nodes=out_nodes,
                    downstream=[
                        (c["downstream_activity"], c.get("predicate", ""))
                        for c in a.get("causal_associations") or []
                    ],
                )
            )
    meta = {
        "models": len(fly),
        "activities": len(acts),
        "date_modified_by_month": dict(sorted(dates.items())),
        "enabled_by_fbgn_resolution": dict(sorted(resolution.items())),
    }
    return acts, meta


def chem_to_mnx(ref: gra.Reference, chebi: str) -> str | None:
    return ref.chem.get(f"chebi:{chebi.split(':')[-1]}")


RELATED = ("SAME", "ISOMER", "CLASS")


def present(ref: gra.Reference, c: str, pool: Iterable[str]) -> bool:
    return any(
        ref.relation(c, x) in RELATED or ref.relation(x, c) in RELATED for x in pool
    )


def chem_level(
    ref: gra.Reference, rxn: gra.ModelReaction, ins: list[str], outs: list[str]
) -> str:
    """How a GO-CAM activity's chemicals sit in one model reaction.

    SIDES: every input on one side and every output on the other (transported
    compounds count on both sides); ALL_PRESENT: every chemical present, sides
    inconsistent; PARTIAL: some present; NONE.
    """
    sig = rxn.signature
    left = sig.left | sig.transported
    right = sig.right | sig.transported
    allc = ins + outs
    found = [present(ref, c, sig.compounds()) for c in allc]
    if not any(found):
        return "NONE"
    if not all(found):
        return "PARTIAL"
    for a, b in ((left, right), (right, left)):
        if all(present(ref, c, a) for c in ins) and all(
            present(ref, c, b) for c in outs
        ):
            return "SIDES"
    return "ALL_PRESENT"


CHEM_ORDER = ["SIDES", "ALL_PRESENT", "PARTIAL", "NONE"]


class GoGraph:
    """Ancestors over is_a and part_of in GO (oaklib sqlite:obo:go)."""

    def __init__(self) -> None:
        from oaklib import get_adapter

        self.adapter = get_adapter("sqlite:obo:go")
        self._anc: dict[str, set[str]] = {}

    def ancestors(self, term: str) -> set[str]:
        if term not in self._anc:
            self._anc[term] = set(
                self.adapter.ancestors(
                    term, predicates=["rdfs:subClassOf", "BFO:0000050"]
                )
            )
        return self._anc[term]

    def label(self, term: str) -> str:
        return self.adapter.label(term) or ""


def location_level(go: GoGraph, term: str, comp_terms: set[str], spans: bool) -> str:
    """Compare a GO-CAM occurs_in term with the compartments of a reaction.

    WITHIN: the term is the compartment or part of it (matrix in mitochondrion);
    BROADER: the compartment is part of the term (cytosol in cytoplasm);
    BOUNDARY: plasma membrane, for a reaction spanning cytosol and outside;
    DIFFERENT otherwise.
    """
    anc = go.ancestors(term) | {term}
    if comp_terms & anc:
        return "WITHIN"
    if any(term in go.ancestors(c) for c in comp_terms):
        return "BROADER"
    if spans and term in go.ancestors(PLASMA_MEMBRANE) | {PLASMA_MEMBRANE}:
        return "BOUNDARY"
    if spans and PLASMA_MEMBRANE in anc:
        return "BOUNDARY"
    return "DIFFERENT"


LOC_ORDER = ["WITHIN", "BOUNDARY", "BROADER", "DIFFERENT"]


def reaction_compartments(
    rxn: gra.ModelReaction, mets: dict[str, tuple[str, str]]
) -> set[str]:
    return {
        mets[m][1]
        for side in rxn.equation.split(" -> ")
        for m in side.split(" + ")
        if m in mets
    }


def compare_gocam(
    al: Aligned, acts: list[Activity], ref: gra.Reference, go: GoGraph
) -> dict[str, Any]:
    fb2gene = {fg.fbgn: g for g, fg in al.genes.items() if fg.fbgn}
    comp_go = COMPARTMENT_GO[al.model_id]
    by_id = {a.id: a for a in acts}
    per_act: dict[str, dict[str, Any]] = {}
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for a in acts:
        rec: dict[str, Any] = {
            "model": a.model,
            "gene": a.gene,
            "mf": a.mf,
            "mf_label": go.label(a.mf) if a.mf else None,
        }
        mf_rheas = {ref.norm_rhea(x) for x in ref.go2rhea.get(a.mf or "", ())}
        rec["mf_rhea"] = len(mf_rheas)
        rec["inputs"] = a.inputs
        rec["outputs"] = a.outputs
        if a.occurs_in:
            rec["occurs_in"] = a.occurs_in
        ins = [c for c in (chem_to_mnx(ref, x) for x in a.inputs) if c]
        outs = [c for c in (chem_to_mnx(ref, x) for x in a.outputs) if c]
        ins = [c for c in ins if c not in ref.ignored]
        outs = [c for c in outs if c not in ref.ignored]
        rec["chebi_unmapped"] = (
            len(a.inputs)
            + len(a.outputs)
            - len([x for x in a.inputs + a.outputs if chem_to_mnx(ref, x)])
        )
        gene = fb2gene.get(a.gene) if a.gene else None
        rec["model_gene"] = gene
        if a.complex_:
            rec["status"] = "COMPLEX"
        elif not a.gene:
            rec["status"] = "NOT_FLY_GENE"
        elif gene is None:
            on = sorted({(x.id, x.rule) for r in mf_rheas for x in al.index.get(r)})
            in_model = bool(on)
            if on:
                rec["mf_reaction_in_model"] = [f"{i} [{rule}]" for i, rule in on[:5]]
            rec["status"] = (
                "GENE_NOT_IN_MODEL_REACTION_ON_OTHER_GENES"
                if in_model
                else "GENE_NOT_IN_MODEL"
            )
        else:
            rec["status"] = "GENE_IN_MODEL"
        counts["status"][rec["status"]] += 1
        counts["status_with_rhea_mf"][
            rec["status"] + ("" if mf_rheas else "__mf_without_rhea")
        ] += 1
        matched: list[gra.ModelReaction] = []
        if gene:
            rxns = al.by_gene[gene]
            # (a) molecular function through rhea2go
            if not mf_rheas:
                rec["mf_match"] = "MF_WITHOUT_RHEA"
            else:
                hits = [
                    r
                    for r in rxns
                    if gra.match_reaction(r, mf_rheas, set(), ref)[0] in gra.MATCHED
                ]
                matched += hits
                rec["mf_match"] = "MATCH" if hits else "NO_MATCH"
                if not hits:
                    rec["mf_rheas_elsewhere_in_model"] = sorted(
                        {
                            x.id
                            for r in mf_rheas
                            for x in al.index.get(r)
                            if gene not in x.genes
                        }
                    )[:5]
            counts["a_mf"][rec["mf_match"]] += 1
            # (b) chemicals
            if not (ins or outs):
                rec["chem_match"] = "NO_CHEMICALS"
            else:
                levels = {r.id: chem_level(ref, r, ins, outs) for r in rxns}
                best = min(levels.values(), key=CHEM_ORDER.index)
                rec["chem_match"] = best
                matched += [r for r in rxns if levels[r.id] in ("SIDES", "ALL_PRESENT")]
            counts["b_chem"][rec["chem_match"]] += 1
            if rec.get("mf_match") in ("MATCH", "NO_MATCH") and rec["chem_match"] != (
                "NO_CHEMICALS"
            ):
                counts["a_vs_b"][f"mf_{rec['mf_match']}__chem_{rec['chem_match']}"] += 1
            # (d) location
            if a.occurs_in:
                basis = matched or rxns
                lv = []
                for r in basis:
                    comps = reaction_compartments(r, al.mets)
                    terms = {comp_go[c] for c in comps if c in comp_go}
                    spans = bool(terms & EXTRACELLULAR) and CYTOSOL in terms
                    lv.append(location_level(go, a.occurs_in, terms, spans))
                rec["location"] = min(lv, key=LOC_ORDER.index)
                rec["location_basis"] = (
                    "matched_reactions" if matched else "all_gene_reactions"
                )
                rec["occurs_in"] = a.occurs_in
                rec["model_compartments"] = sorted(
                    {c for r in basis for c in reaction_compartments(r, al.mets)}
                )
                counts["d_location"][rec["location"]] += 1
                counts[f"d_location_{rec['location_basis']}"][rec["location"]] += 1
                if rec["location"] == "DIFFERENT" and matched:
                    counts["d_location_different_matched_genes"][
                        f"{a.gene} {al.genes[gene].ann.symbol} {a.occurs_in} vs {','.join(rec['model_compartments'])}"
                    ] += 1
        rec["matched_reactions"] = sorted({r.id for r in matched})
        per_act[a.id] = rec

    # (c) wiring
    edges = []
    node_out: dict[str, list[str]] = defaultdict(list)
    for a in acts:
        for n in a.output_nodes:
            node_out[n].append(a.id)
    for a in acts:
        for down, pred in a.downstream:
            if down in by_id:
                edges.append((a.id, down, CAUSAL_LABELS.get(pred, pred)))
        for n in a.input_nodes:
            for up in node_out.get(n, []):
                if up != a.id:
                    edges.append((up, a.id, "shared molecule node"))
    wiring = []
    seen = set()
    for up, down, kind in edges:
        if (up, down, kind) in seen:
            continue
        seen.add((up, down, kind))
        ru, rd = per_act[up], per_act[down]
        gu, gd = ru.get("model_gene"), rd.get("model_gene")
        if not gu or not gd:
            status = "NOT_BOTH_IN_MODEL"
        elif gu == gd:
            status = "SAME_GENE"
        else:
            status = wired(al, ref, gu, gd, ru, rd)
        counts[f"c_wiring::{kind}"][status] += 1
        wiring.append(
            {
                "up": up,
                "down": down,
                "kind": kind,
                "up_gene": gu,
                "down_gene": gd,
                "status": status,
            }
        )
    return {
        "counts": {k: dict(sorted(v.items())) for k, v in sorted(counts.items())},
        "activities": per_act,
        "wiring": wiring,
    }


def wired(
    al: Aligned,
    ref: gra.Reference,
    gu: str,
    gd: str,
    ru: dict[str, Any],
    rd: dict[str, Any],
) -> str:
    """Whether two genes' model reactions share a non-currency metabolite.

    CONNECTED_MATCHED uses the reactions matched to each activity; CONNECTED_ANY
    falls back to any reactions of the two genes.
    """

    def main(rx: Iterable[gra.ModelReaction]) -> set[str]:
        return {c for r in rx for c in r.signature.compounds()} - ref.currency

    mu = [r for r in al.by_gene[gu] if r.id in set(ru["matched_reactions"])]
    md = [r for r in al.by_gene[gd] if r.id in set(rd["matched_reactions"])]
    if mu and md:
        if any(
            ref.relation(x, y) in ("SAME", "ISOMER") for x in main(mu) for y in main(md)
        ):
            return "CONNECTED_MATCHED"
    if any(
        ref.relation(x, y) in ("SAME", "ISOMER")
        for x in main(al.by_gene[gu])
        for y in main(al.by_gene[gd])
    ):
        return "CONNECTED_ANY_REACTIONS" if (mu and md) else "CONNECTED_UNMATCHED"
    return "NOT_CONNECTED"


# ---------------------------------------------------------------------------
# Tissue models


def load_tissues(cache: Path) -> dict[str, dict[str, Any]]:
    d = fly_cache(cache) / "flytissuegems_dfcd280" / "tissue"
    out = {}
    for t in TISSUES:
        m = load_mat_model(
            gra.fetch(f"{TISSUE_BASE}/{TISSUE_DIR}/{t}.mat", d / f"{t}.mat")
        )
        out[t] = {"rxns": set(m["rxns"]), "genes": set(m["genes"])}
    return out


def go_descendant_genes(
    go: GoGraph, goa_bp: Path, roots: dict[str, list[str]]
) -> dict[str, set[str]]:
    """Accessions with experimental BP annotations to each root or a descendant."""
    out: dict[str, set[str]] = defaultdict(set)
    with goa_bp.open() as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["QUALIFIER"].startswith("NOT"):
                continue
            if evidence_group(row["GO EVIDENCE CODE"]) != "go_experimental":
                continue
            anc = go.ancestors(row["GO TERM"]) | {row["GO TERM"]}
            for name, rs in roots.items():
                if anc & set(rs):
                    out[name].add(row["GENE PRODUCT ID"].split(":")[-1])
    return out


# GO BP classes with a clear expected tissue. Each is tested on the genes that
# carry an experimental annotation to the class and are in Fruitfly3.
TISSUE_CLASSES = {
    "neurotransmitter_biosynthesis": {
        # GO:0042136 neurotransmitter biosynthetic process is obsolete, so
        # its former children are listed.
        "go": [
            "GO:0042416",  # dopamine biosynthetic process
            "GO:0042427",  # serotonin biosynthetic process
            "GO:0001694",  # histamine biosynthetic process
            "GO:0006589",  # octopamine biosynthetic process
            "GO:0008292",  # acetylcholine biosynthetic process
            "GO:0009449",  # GABA biosynthetic process
        ],
        "expected": NEURONAL,
        "contrast": GLIAL
        | {"adultFatBody", "indirectFlightMuscle", "muscleCell", "spermatocyte"},
    },
    "trehalose_biosynthesis": {
        "go": ["GO:0005992"],  # trehalose biosynthetic process
        "expected": {"adultFatBody"},
        "contrast": NEURONAL,
    },
    "cuticle_hydrocarbon_biosynthesis": {
        "go": ["GO:0006723"],  # cuticle hydrocarbon biosynthetic process
        "expected": {"adultOenocyte"},
        "contrast": {
            "adultFatBody",
            "indirectFlightMuscle",
            "muscleCell",
            "adultVentralNervousSystem",
            "adultGlialCell",
            "hemocyte",
            "spermatocyte",
            "germlineCell",
        },
    },
}

# FBbt cell types used as GO-CAM context, and the tissue models that contain
# them (labels from OLS). The eye photoreceptor has no tissue model.
FBBT_TISSUES = {
    "FBbt:00005066": ("fat body", {"adultFatBody"}),
    "FBbt:00100513": ("adult lamina epithelial glial cell", GLIAL),
    "FBbt:00006009": ("eye photoreceptor cell", set()),
    "FBbt:00005133": ("serotonergic neuron", NEURONAL),
}


app = typer.Typer(add_completion=False)
CACHE = typer.Option(Path("~/.cache/gem-reaction-alignment"), help="Download cache.")


def setup(cache_dir: Path) -> tuple[Path, gra.Reference, FlyIds]:
    cache = cache_dir.expanduser()
    return cache, gra.Reference(cache), FlyIds(cache)


@app.command()
def align(
    cache_dir: Path = CACHE,
    models: list[str] = typer.Option(["iDrosophila1", "Fruitfly3"], "--model"),
) -> None:
    """Baseline alignment against UniProt, GO (by evidence group) and reviews."""
    cache, ref, ids = setup(cache_dir)
    summaries = []
    for model_id in models:
        print(f"aligning {model_id}", file=sys.stderr)
        al = prepare(model_id, cache, ref, ids)
        results = classify_all(al, ref)
        summary, genes_out = summarise(al, results, ref)
        summaries.append(summary)
        dump(genes_out, OUT / f"{model_id}_genes.yaml")
    dump({"provenance": provenance(), "models": summaries}, OUT / "summary.yaml")


@app.command()
def gocam(cache_dir: Path = CACHE, model_id: str = "iDrosophila1") -> None:
    """Compare model reactions with FlyBase GO-CAM activities."""
    cache, ref, ids = setup(cache_dir)
    al = prepare(model_id, cache, ref, ids)
    acts, meta = load_gocams(ids)
    res = compare_gocam(al, acts, ref, GoGraph())
    dump(
        {"provenance": provenance(), "gocam_cache": meta, "counts": res["counts"]},
        OUT / f"{model_id}_gocam_summary.yaml",
    )
    dump(
        {"activities": res["activities"], "wiring": res["wiring"]},
        OUT / f"{model_id}_gocam_activities.yaml",
    )


@app.command()
def tissue(cache_dir: Path = CACHE) -> None:
    """Test the 32 tissue models against GO BP and GO-CAM cell-type context."""
    cache, ref, ids = setup(cache_dir)
    al = prepare("Fruitfly3", cache, ref, ids)
    tissues = load_tissues(cache)
    go = GoGraph()
    sym_of = {fg.fbgn: g for g, fg in al.genes.items() if fg.fbgn}
    acc_of = {acc: g for g, fg in al.genes.items() for acc in fg.ann.accessions}
    out: dict[str, Any] = {"provenance": provenance(), "tissues": {}}
    for t, m in tissues.items():
        out["tissues"][t] = {"reactions": len(m["rxns"]), "genes": len(m["genes"])}

    # Test 1: GO BP classes with an expected tissue.
    bp = fetch_goa_fly(cache, "biological_process")
    roots = {k: v["go"] for k, v in TISSUE_CLASSES.items()}
    genes_by_class = go_descendant_genes(go, bp, roots)
    test1 = {}
    for name, spec in TISSUE_CLASSES.items():
        genes = sorted({acc_of[a] for a in genes_by_class[name] if a in acc_of})
        rows = {}
        for g in genes:
            exp = [t for t in sorted(spec["expected"]) if g in tissues[t]["genes"]]
            con = [t for t in sorted(spec["contrast"]) if g in tissues[t]["genes"]]
            rows[g] = {
                "fbgn": al.genes[g].fbgn,
                "in_expected": f"{len(exp)}/{len(spec['expected'])}",
                "in_contrast": f"{len(con)}/{len(spec['contrast'])}",
                "contrast_tissues_including": con,
            }
        background = sorted(g for g in al.by_gene if al.genes[g].fbgn)
        rate = {
            grp: round(
                sum(g in tissues[t]["genes"] for g in background for t in tset)
                / (len(background) * len(tset)),
                3,
            )
            for grp, tset in (
                ("expected", spec["expected"]),
                ("contrast", spec["contrast"]),
            )
        }
        pairs = {
            grp: round(
                sum(g in tissues[t]["genes"] for g in genes for t in tset)
                / (len(genes) * len(tset)),
                3,
            )
            if genes
            else None
            for grp, tset in (
                ("expected", spec["expected"]),
                ("contrast", spec["contrast"]),
            )
        }
        test1[name] = {
            "go_roots": spec["go"],
            "class_genes_in_fruitfly3": len(genes),
            "class_genes_inclusion_rate": pairs,
            "expected_tissues": sorted(spec["expected"]),
            "contrast_tissues": sorted(spec["contrast"]),
            "all_fruitfly3_genes_inclusion_rate": rate,
            "genes": rows,
        }
    out["test1_go_bp_classes"] = test1

    # Test 2: GO-CAM activities placed in a cell type.
    acts, _ = load_gocams(ids)
    placed = [
        a
        for a in acts
        if a.occurs_in_context
        or (a.part_of_context or "").startswith(("FBbt", "UBERON", "CL"))
    ]
    res = compare_gocam(al, placed, ref, go)
    test2 = []
    for a in placed:
        r = res["activities"][a.id]
        g = sym_of.get(a.gene) if a.gene else None
        ctx = a.occurs_in_context or a.part_of_context or ""
        label, expected = FBBT_TISSUES.get(ctx, ("", set()))
        with_gene = {t for t in TISSUES if g and g in tissues[t]["genes"]}
        with_rxn = {
            t for t in TISSUES if set(r["matched_reactions"]) & tissues[t]["rxns"]
        }
        test2.append(
            {
                "activity": a.id,
                "model_title": a.title,
                "gene": g,
                "fbgn": a.gene,
                "context": ctx,
                "context_label": label,
                "mf": a.mf,
                "mf_label": r["mf_label"],
                "matched_reactions": r["matched_reactions"],
                "expected_tissues": sorted(expected),
                "expected_tissues_with_gene": sorted(with_gene & expected),
                "expected_tissues_with_matched_reaction": sorted(with_rxn & expected),
                "tissues_with_gene": len(with_gene),
                "tissues_with_matched_reaction": len(with_rxn),
            }
        )
    out["test2_gocam_cell_type_context"] = test2
    dump(out, OUT / "tissue_test.yaml")


@app.command()
def sample(
    cache_dir: Path = CACHE,
    source: str = "uniprot",
    category: str = "DISJOINT",
    n: int = 15,
    seed: int = 7227,
    model_id: str = "iDrosophila1",
) -> None:
    """Print a random sample of genes in a category for the hand check."""
    data = yaml.safe_load((OUT / f"{model_id}_genes.yaml").read_text())
    pool = sorted(
        g
        for g, v in data.items()
        if v["sources"].get(source, {}).get("category") == category
    )
    rng = random.Random(seed)
    picked = rng.sample(pool, min(n, len(pool)))
    print(f"# {len(pool)} {category} genes for {source}; seed {seed}")
    for g in picked:
        v = data[g]
        print(g, v["symbol"], v["accessions"][:3])
        print("  ", json.dumps(v["sources"][source], default=str)[:1500])


def provenance() -> dict[str, Any]:
    return {
        "iDrosophila1": f"SysBioGTU/iDrosophila commit {IDROSO_SHA} (model version 1.1.0): Model/iDrosophila1.json, Annotation/iDrosophila1_annotation.xlsx",
        "Fruitfly3": f"sunjjmoon/FlyTissueGEMs commit {TISSUE_SHA}: 1_Gene_EC_annotataion_update/models/fruitfly3.mat, annotated with SysBioChalmers/Fruitfly-GEM {FRUITFLY_GEM_TAG} model/metabolites.tsv and model/reactions.tsv",
        "tissue_models": f"sunjjmoon/FlyTissueGEMs commit {TISSUE_SHA}: {TISSUE_DIR}/*.mat (32 tINIT models)",
        "flybase": f"FlyBase {FLYBASE_RELEASE}: fbgn_annotation_ID, fb_synonym",
        "uniprot": f"rest.uniprot.org stream, organism_id:{TAXON}, fields accession,reviewed,gene_primary,xref_flybase,ec,rhea",
        "goa": "QuickGO downloadSearch, exact taxon 7227, with GO evidence code",
        "gocam": "gocams/ cache in this repository (taxon NCBITaxon:7227 in gocams/index.tsv)",
        "metanetx_version": gra.MNX_VERSION,
        "evidence_groups": {k: sorted(v) for k, v in EVIDENCE_GROUPS.items()},
    }


if __name__ == "__main__":
    app()
