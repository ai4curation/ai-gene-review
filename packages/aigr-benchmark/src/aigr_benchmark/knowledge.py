"""Prior-knowledge measures: what was knowable about each target before the cutoff.

CAFA labels a protein NO_KNOWLEDGE, LIMITED_KNOWLEDGE or PARTIAL_KNOWLEDGE
from its own experimental annotations at t0, one label per protein and
aspect. That label ignores every other route to the answer: predictions on
the protein, experimental annotations of homologs, the papers behind the
target, UniProt text, and whether a model can name the protein from its
sequence (projects/CAFA3_LEAKAGE). So each target carries one measurement per
route instead (``TargetPriorKnowledge`` in schema/benchmark.yaml):

* ``experimental``: the protein's own baseline experimental terms, in the
  target's aspect and others, and the closest one to the target;
* ``predicted``: the best match to the target among baseline IBA/PAN-GO, IEA
  and ISS/ISO rows on the protein (exact, descendant, ancestor, similar);
* ``homolog``: baseline experimental knowledge of the target on other members
  of the protein's PANTHER subfamily or family, in every species read;
* ``literature``: the target's reference against the baseline and each
  predictor's training cutoff (and, per item, how many papers about the
  protein predate each);
* ``text``: whether UniProt's GO lines or comments state the target, now and
  (through UniSave) at baseline;
* ``exposure`` (per item, optional): whether a model names the protein from
  its sequence alone, imported from identity probes.

``difficulty`` and the legacy ``cafa_knowledge_category`` are derived from
these, by the rules in :func:`grade_difficulty` and
:func:`cafa_knowledge_category`. Specs filter and stratify on any measure with
:class:`StratumCondition` paths (:func:`holds`, :func:`stratum_values`).
"""

from __future__ import annotations

import copy
import functools
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import TYPE_CHECKING, Any, Iterable

from aigr_benchmark.sources import (
    ASPECT_ROOTS,
    PHYLOGENETIC_EVIDENCE,
    Annotation,
    Member,
    gene2pubmed,
    gene_ids,
    pubmed_dates,
    uniprot_entry,
    unisave_release_date,
    unisave_text,
    unisave_versions,
)

if TYPE_CHECKING:
    from aigr_benchmark.checks import Context

#: Relations from most to least informative about the target.
RELATION_RANK = {"EXACT": 4, "DESCENDANT": 3, "ANCESTOR": 2, "SIMILAR": 1, "NONE": 0}
#: Relations under which a baseline term entails the target.
ENTAILS = frozenset({"EXACT", "DESCENDANT"})
DIFFICULTY_ORDER = {"EASY": 0, "MEDIUM": 1, "HARD": 2}

#: Measures every check and score report breaks down by, unless a spec sets stratify_by.
DEFAULT_STRATIFY_BY = (
    "target.difficulty",
    "target.cafa_knowledge_category",
    "target.prior_knowledge.predicted.best.relation",
    "target.prior_knowledge.predicted.iba.relation",
    "target.prior_knowledge.homolog.level",
    "target.prior_knowledge.literature.before_baseline",
    "target.prior_knowledge.literature.cutoffs.before_cutoff",
    "target.prior_knowledge.text.in_current_go_lines",
    "target.prior_knowledge.text.label_in_current_text",
    "item.prior_knowledge.exposure.identity_recall",
)


def evidence_group(code: str) -> str:
    """Which PredictedKnowledge block a non-experimental evidence code falls in.

    >>> evidence_group("IBA"), evidence_group("IEA"), evidence_group("ISO"), evidence_group("RCA")
    ('iba', 'iea', 'iss', 'iss')
    """
    if code in PHYLOGENETIC_EVIDENCE:
        return "iba"
    return "iea" if code == "IEA" else "iss"


def term_dict(ctx: Context, term: str) -> dict[str, str]:
    """Term record with its label."""
    out = {"id": term}
    label = ctx.ontology.label(term)
    if label:
        out["label"] = label
    return out


def relation(ctx: Context, annotated: str, target: str) -> str:
    """How a (resolved) annotated term relates to the target term, before similarity."""
    if annotated == target:
        return "EXACT"
    if target in ctx.ontology.ancestors(annotated):
        return "DESCENDANT"
    trivial = ctx.excluded_terms | set(ASPECT_ROOTS.values())
    if annotated in ctx.ontology.ancestors(target) and annotated not in trivial:
        return "ANCESTOR"
    return "NONE"


def best_match(
    ctx: Context, rows: Iterable[Annotation], target: str, by: str = "relation"
) -> dict[str, Any] | None:
    """The row closest to the target among same-aspect rows, as a TermMatch dict (bare NONE when unrelated).

    ``by="relation"`` ranks EXACT, DESCENDANT, ANCESTOR, SIMILAR, NONE, then Lin
    similarity; ``by="similarity"`` ranks by Lin similarity alone (the
    near-duplicate reading). SIMILAR means Lin similarity at or above the
    context's near-duplicate threshold. None when no row is in the target's
    aspect.
    """
    aspect = ctx.ontology.aspect(target)
    best: tuple | None = None
    for a in rows:
        term = ctx.ontology.resolve(a.term)
        if ctx.ontology.aspect(term) != aspect or term in ctx.excluded_terms:
            continue
        rel = relation(ctx, term, target)
        similarity = ctx.ic.lin(term, target)
        if rel == "NONE" and similarity >= ctx.near_duplicate_threshold:
            rel = "SIMILAR"
        primary = RELATION_RANK[rel] if by == "relation" else similarity
        key = (-primary, -similarity, term, a.evidence)
        if best is None or key < best[0]:
            best = (key, rel, term, a.evidence, similarity)
    if best is None:
        return None
    _, rel, term, evidence, similarity = best
    if rel == "NONE" and by == "relation":
        return {"relation": "NONE"}
    return {
        "relation": rel,
        "term": term_dict(ctx, term),
        "evidence_code": evidence,
        "similarity": round(similarity, 3),
    }


def experimental_terms(ctx: Context, protein: str) -> dict[str, set[str]]:
    """Distinct baseline experimental terms of a protein by aspect (excluded terms left out)."""
    out: dict[str, set[str]] = defaultdict(set)
    for a in ctx.baseline_rows(protein, experimental=True):
        term = ctx.ontology.resolve(a.term)
        if a.term in ctx.excluded_terms or term in ctx.excluded_terms:
            continue
        out[ctx.ontology.aspect(term) or a.aspect].add(term)
    return out


def experimental(ctx: Context, protein: str, target: str, aspect: str) -> dict[str, Any]:
    """ExperimentalKnowledge of a target."""
    terms = experimental_terms(ctx, protein)
    out: dict[str, Any] = {
        "n_terms_same_aspect": len(terms.get(aspect, ())),
        "n_terms_other_aspects": sum(len(v) for k, v in terms.items() if k != aspect),
    }
    closest = best_match(ctx, ctx.baseline_rows(protein, experimental=True), target, by="similarity")
    if closest:
        out["closest_term"] = closest["term"]
        out["closest_similarity"] = closest["similarity"]
        out["closest_relation"] = closest["relation"]
    return out


def predicted(ctx: Context, protein: str, target: str) -> dict[str, Any]:
    """PredictedKnowledge: the best match per evidence group, and overall."""
    groups: dict[str, list[Annotation]] = defaultdict(list)
    for a in ctx.baseline_rows(protein, experimental=False):
        groups[evidence_group(a.evidence)].append(a)
    out: dict[str, Any] = {}
    for group in ("iba", "iea", "iss"):
        out[group] = best_match(ctx, groups[group], target) or {"relation": "NONE"}
    matches: list[dict[str, Any]] = [out[g] for g in ("iba", "iea", "iss")]
    ranked = sorted(
        matches, key=lambda m: (-RELATION_RANK[m["relation"]], -m.get("similarity", 0.0))
    )
    out["best"] = copy.deepcopy(ranked[0])  # no shared nodes, so no YAML aliases
    return out


def homolog(ctx: Context, protein: str, target: str) -> dict[str, Any]:
    """HomologKnowledge: experimental knowledge of the target on PANTHER family members at baseline."""
    panther = ctx.panther_of(protein)
    if not panther:
        return {"level": "NOT_CHECKED"}
    family = panther.split(":")[0]
    out: dict[str, Any] = {"family": family}
    if ":SF" in panther:
        out["subfamily"] = panther
    members = [m for m in ctx.family_members(protein) if m.protein != protein]
    same_sf = [m for m in members if ":SF" in panther and m.panther == panther]
    out["n_subfamily_members"] = len(same_sf)
    out["n_family_members"] = len(members)
    if ctx.homolog_taxa is not None:
        out["n_species_checked"] = len(ctx.homolog_taxa)
    if not members:
        out["level"] = "NOT_CHECKED"
        return out
    own_taxon = ctx.taxon_of(protein)
    hits: list[tuple[tuple, Member, str]] = []
    for m in members:
        for a in ctx.member_rows(m):
            term = ctx.ontology.resolve(a.term)
            if target in ctx.ontology.ancestors(term):
                closeness = (
                    m not in same_sf,
                    term != target,
                    m.taxon != own_taxon,
                    m.protein,
                    term,
                )
                hits.append((closeness, m, term))
    with_term = {m.protein for _, m, _ in hits}
    out["n_subfamily_homologs_with_term"] = len(with_term & {m.protein for m in same_sf})
    out["n_family_homologs_with_term"] = len(with_term)
    if not hits:
        out["level"] = "NONE"
        return out
    _, closest, term = min(hits, key=lambda h: h[0])
    out["level"] = "SUBFAMILY" if closest in same_sf else "FAMILY"
    out["closest_homolog"] = closest.protein
    if closest.taxon:
        out["closest_homolog_taxon"] = closest.taxon
    out["closest_homolog_term"] = term_dict(ctx, term)
    return out


def predictor_cutoffs(spec: dict) -> list[tuple[str, str]]:
    """(predictor, training cutoff) for every declared predictor with a cutoff."""
    return [
        (p["name"], str(p["model_training_cutoff"]))
        for p in spec.get("predictors") or []
        if p.get("model_training_cutoff")
    ]


def target_literature(target: dict, spec: dict) -> dict[str, Any]:
    """TargetLiterature: the target's reference date against baseline and cutoffs.

    >>> spec = {"baseline_release": "2025-06-01", "predictors": [{"name": "m", "model_training_cutoff": "2026-06-01"}]}
    >>> target_literature({"reference_date": "2025-09-01"}, spec)
    {'reference_date': '2025-09-01', 'before_baseline': False, 'cutoffs': [{'predictor': 'm', 'cutoff': '2026-06-01', 'before_cutoff': True}]}
    >>> target_literature({}, spec)
    {'cutoffs': [{'predictor': 'm', 'cutoff': '2026-06-01'}]}
    """
    published = target.get("reference_date")
    out: dict[str, Any] = {}
    if published:
        out["reference_date"] = published
        out["before_baseline"] = published <= str(spec["baseline_release"])
    cutoffs = []
    for name, cutoff in predictor_cutoffs(spec):
        row: dict[str, Any] = {"predictor": name, "cutoff": cutoff}
        if published:
            row["before_cutoff"] = published <= cutoff
        cutoffs.append(row)
    if cutoffs:
        out["cutoffs"] = cutoffs
    return out


CC_LINE = re.compile(r"^CC   (.*)$", re.MULTILINE)


def comment_text(entry: str) -> str:
    """Lower-cased, whitespace-normalised comment (CC) text of a UniProt flat file.

    >>> comment_text("CC   -!- FUNCTION: Has Protein\\nCC       kinase activity.\\nDR   GO; x")
    '-!- function: has protein kinase activity.'
    """
    return re.sub(r"\s+", " ", " ".join(CC_LINE.findall(entry))).lower()


def first_text_appearance(accession: str, needle: str, cache: Path) -> str | None:
    """Release date of the first UniSave version whose comments contain ``needle``.

    Binary search over entry versions, so it assumes the text, once added,
    stays. None when the latest version lacks it.
    """
    versions = unisave_versions(accession, cache)
    if not versions:
        return None
    lo, hi = 0, len(versions) - 1
    if needle not in comment_text(unisave_text(accession, versions[hi]["entryVersion"], cache)):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if needle in comment_text(unisave_text(accession, versions[mid]["entryVersion"], cache)):
            hi = mid
        else:
            lo = mid + 1
    return unisave_release_date(versions[lo]["firstReleaseDate"])


def text(
    entry: str, target: dict, baseline: str, accession: str, cache: Path | None
) -> dict[str, Any]:
    """TextKnowledge of a target from the current entry (and UniSave, given a cache).

    >>> entry = "CC   -!- FUNCTION: Has protein kinase activity.\\nDR   GO; GO:0004672; F:x; IDA:UniProtKB.\\n"
    >>> text(entry, {"term": {"id": "GO:0004672", "label": "protein kinase activity"}}, "2025-06-01", "P1", None)
    {'entry_available': True, 'in_current_go_lines': True, 'label_in_current_text': True}
    >>> text("", {"term": {"id": "GO:1"}}, "2025-06-01", "P1", None)
    {'entry_available': False}
    """
    if not entry.strip():
        return {"entry_available": False}
    term = target["term"]["id"]
    label = (target["term"].get("label") or "").lower()
    out: dict[str, Any] = {
        "entry_available": True,
        "in_current_go_lines": f"DR   GO; {term};" in entry,
        "label_in_current_text": bool(label) and label in comment_text(entry),
    }
    if out["label_in_current_text"] and cache is not None:
        first = first_text_appearance(accession, label, cache)
        if first:
            out["first_text_appearance"] = first
            out["label_in_baseline_text"] = first <= baseline
    return out


def cafa_knowledge_category(experimental_measure: dict) -> str:
    """Legacy CAFA label from the experimental measure alone.

    >>> cafa_knowledge_category({"n_terms_same_aspect": 0, "n_terms_other_aspects": 0})
    'NO_KNOWLEDGE'
    >>> cafa_knowledge_category({"n_terms_same_aspect": 0, "n_terms_other_aspects": 3})
    'LIMITED_KNOWLEDGE'
    >>> cafa_knowledge_category({"n_terms_same_aspect": 1, "n_terms_other_aspects": 0})
    'PARTIAL_KNOWLEDGE'
    """
    if experimental_measure["n_terms_same_aspect"]:
        return "PARTIAL_KNOWLEDGE"
    if experimental_measure["n_terms_other_aspects"]:
        return "LIMITED_KNOWLEDGE"
    return "NO_KNOWLEDGE"


def grade_difficulty(pk: dict, threshold: float) -> tuple[str, list[str]]:
    """Difficulty of a positive target from its prior-knowledge measures, with the rules that fired.

    EASY, when the answer was on record at baseline:
      E1 the term or a descendant was predicted on the protein (IBA, IEA, ISS, ...);
      E2 a same-subfamily homolog had the term or a descendant experimentally.
    MEDIUM, when a close relative was on record:
      M1 the protein's closest experimental term has Lin similarity >= threshold;
      M2 a predicted ancestor or similar term has Lin similarity >= threshold;
      M3 a homolog in another subfamily of the family had the term experimentally.
    HARD otherwise. Literature, text and exposure do not grade difficulty:
    they depend on the predictor (its training cutoff, its tools), so they are
    strata, not properties of the target.

    >>> grade_difficulty({"predicted": {"best": {"relation": "DESCENDANT", "evidence_code": "IEA", "term": {"id": "GO:2"}}}, "homolog": {"level": "NONE"}, "experimental": {}}, 0.8)
    ('EASY', ['E1 predicted on the protein: IEA GO:2 (DESCENDANT)'])
    >>> grade_difficulty({"predicted": {"best": {"relation": "NONE"}}, "homolog": {"level": "FAMILY", "closest_homolog": "UniProtKB:P9"}, "experimental": {}}, 0.8)
    ('MEDIUM', ['M3 family homolog UniProtKB:P9'])
    >>> grade_difficulty({"predicted": {"best": {"relation": "NONE"}}, "homolog": {"level": "NOT_CHECKED"}, "experimental": {}}, 0.8)
    ('HARD', [])
    """
    easy, medium = [], []
    best = pk["predicted"]["best"]
    if best["relation"] in ENTAILS:
        easy.append(
            f"E1 predicted on the protein: {best['evidence_code']} {best['term']['id']} ({best['relation']})"
        )
    hom = pk["homolog"]
    if hom["level"] == "SUBFAMILY":
        easy.append(f"E2 subfamily homolog {hom['closest_homolog']}")
    exp = pk["experimental"]
    if exp.get("closest_similarity", 0.0) >= threshold:
        medium.append(
            f"M1 experimental near-duplicate {exp['closest_term']['id']} (Lin {exp['closest_similarity']:.2f})"
        )
    if best["relation"] in ("ANCESTOR", "SIMILAR") and best.get("similarity", 0.0) >= threshold:
        medium.append(
            f"M2 predicted {best['relation'].lower()} {best['evidence_code']} {best['term']['id']} "
            f"(Lin {best['similarity']:.2f})"
        )
    if hom["level"] == "FAMILY":
        medium.append(f"M3 family homolog {hom['closest_homolog']}")
    if easy:
        return "EASY", easy + medium
    if medium:
        return "MEDIUM", medium
    return "HARD", []


def measure_target(
    ctx: Context, protein: str, target: dict, spec: dict, entry: str | None = None
) -> None:
    """Set prior_knowledge, cafa_knowledge_category, difficulty and difficulty_basis on a target."""
    term = target["term"]["id"]
    pk: dict[str, Any] = {
        "experimental": experimental(ctx, protein, term, target["aspect"]),
        "predicted": predicted(ctx, protein, term),
        "homolog": homolog(ctx, protein, term),
    }
    literature = target_literature(target, spec)
    if literature:
        pk["literature"] = literature
    if entry is not None:
        pk["text"] = text(
            entry, target, str(spec["baseline_release"]), protein.split(":", 1)[1], ctx.cache
        )
    target.pop("knowledge_category", None)
    target["prior_knowledge"] = pk
    target["cafa_knowledge_category"] = cafa_knowledge_category(pk["experimental"])
    target.pop("difficulty", None)
    target.pop("difficulty_basis", None)
    if not target.get("negated"):
        grade, basis = grade_difficulty(pk, ctx.near_duplicate_threshold)
        target["difficulty"] = grade
        if basis:
            target["difficulty_basis"] = basis


def item_literature(
    pmids: list[str], dates: dict[str, str], genes: list[str], spec: dict
) -> dict[str, Any]:
    """ItemLiterature from the protein's PMIDs and their dates.

    >>> spec = {"baseline_release": "2025-06-01", "predictors": [{"name": "m", "model_training_cutoff": "2026-06-01"}]}
    >>> item_literature(["1", "2", "3"], {"1": "2020-01-01", "2": "2026-01-01"}, ["7"], spec)["cutoffs"]
    [{'predictor': 'm', 'cutoff': '2026-06-01', 'n_papers_before_cutoff': 2}]
    """
    dated = [dates[p] for p in pmids if p in dates]
    baseline = str(spec["baseline_release"])
    out: dict[str, Any] = {
        "source": "NCBI gene2pubmed (E-utilities elink gene_pubmed), PubMed earlier of sortpubdate and epubdate",
        "gene_ids": genes,
        "n_papers": len(pmids),
        "n_papers_before_baseline": sum(d <= baseline for d in dated),
        "n_papers_undated": len(pmids) - len(dated),
    }
    cutoffs = [
        {"predictor": name, "cutoff": cutoff, "n_papers_before_cutoff": sum(d <= cutoff for d in dated)}
        for name, cutoff in predictor_cutoffs(spec)
    ]
    if cutoffs:
        out["cutoffs"] = cutoffs
    return out


def papers(items: list[dict], cache: Path) -> tuple[dict[str, list[str]], dict[str, list[str]], dict[str, str]]:
    """Gene ids and PMIDs per accession, and PubMed dates, for the items' proteins."""
    accessions = [i["protein"].split(":", 1)[1] for i in items]
    genes = gene_ids(accessions, cache)
    links = gene2pubmed([g for ids in genes.values() for g in ids], cache)
    pmids = {acc: sorted({p for g in genes.get(acc, []) for p in links.get(g, [])}) for acc in accessions}
    dates = pubmed_dates(sorted({p for ps in pmids.values() for p in ps}), cache)
    return genes, pmids, dates


def exposure_records(probes: Iterable[dict]) -> dict[str, list[dict]]:
    """ModelExposure records per item id, one per (predictor, condition), from ExposureProbe records."""
    grouped: dict[tuple[str, str, str], dict[str, dict]] = defaultdict(dict)
    for probe in probes:
        key = (probe["item_id"], probe["predictor"], probe["condition"])
        control = probe.get("sequence_control", "NATIVE")
        if control in grouped[key]:
            raise ValueError(f"duplicate {control} probe for {key}")
        grouped[key][control] = probe
    out: dict[str, list[dict]] = defaultdict(list)
    for (item_id, predictor, condition), by_control in sorted(grouped.items()):
        native = by_control.get("NATIVE")
        if native is None:
            continue
        record: dict[str, Any] = {
            "predictor": predictor,
            "model": native.get("model"),
            "condition": condition,
            "identity_recall": native["identity_recall"],
            "recognised": native.get("recognised"),
            "answered_name": native.get("answered_name"),
        }
        shuffled = by_control.get("SHUFFLED")
        if shuffled:
            record["shuffled_identity_recall"] = shuffled["identity_recall"]
        record["source"] = native.get("provenance")
        out[item_id].append({k: v for k, v in record.items() if v not in (None, "")})
    return dict(out)


#: Path markers of measures that need network sources: the item literature
#: block (gene2pubmed, PubMed), and the target text block (UniProt, UniSave)
#: with the item count summarise_item derives from it. Target literature is
#: computed offline from the target's reference date, so it needs no fetch.
NETWORK_BLOCKS = {
    "literature": ("item.prior_knowledge.literature.",),
    "text": (".text.", "n_targets_in_current_go_lines"),
}


def needs_block(paths: Iterable[str], block: str) -> bool:
    """Does any measure path read a network-sourced block, directly or through a derived count?

    >>> needs_block(["item.prior_knowledge.n_targets_in_current_go_lines"], "text")
    True
    >>> needs_block(["target.prior_knowledge.literature.before_baseline"], "literature")
    False
    >>> needs_block(["item.prior_knowledge.literature.cutoffs.n_papers_before_cutoff"], "literature")
    True
    """
    return any(marker in path for path in paths for marker in NETWORK_BLOCKS[block])


def summarise_item(item: dict) -> None:
    """Counts of the item's targets by route, into item.prior_knowledge."""
    pk = item.setdefault("prior_knowledge", {})
    targets = [t for t in item["target_annotations"] if "prior_knowledge" in t]
    pk["n_targets"] = len(targets)
    pk["n_targets_predicted"] = sum(
        t["prior_knowledge"]["predicted"]["best"]["relation"] in ENTAILS for t in targets
    )
    pk["n_targets_homolog_known"] = sum(
        t["prior_knowledge"]["homolog"]["level"] in ("SUBFAMILY", "FAMILY") for t in targets
    )
    pk["n_targets_reference_before_baseline"] = sum(
        bool(t["prior_knowledge"].get("literature", {}).get("before_baseline")) for t in targets
    )
    pk["n_targets_in_current_go_lines"] = sum(
        bool(t["prior_knowledge"].get("text", {}).get("in_current_go_lines")) for t in targets
    )
    graded = [t["difficulty"] for t in item["target_annotations"] if "difficulty" in t]
    item.pop("difficulty", None)
    if graded:
        item["difficulty"] = max(graded, key=DIFFICULTY_ORDER.__getitem__)


def measure_items(
    ctx: Context,
    spec: dict,
    items: list[dict],
    literature: bool = True,
    uniprot: bool = True,
    probes: Iterable[dict] | None = None,
) -> None:
    """Measure prior knowledge on every target and item, in place.

    ``literature`` fetches gene2pubmed links and PubMed dates; ``uniprot``
    reads the current UniProt entry (and UniSave, for labels found in its
    comments). Both use the context's cache. Turning either off skips the
    fetch and keeps the recorded item literature or target text measures, so a
    partial remeasure never deletes them. ``probes`` replaces each item's
    exposure records; when it is None, recorded exposure is kept.
    """
    ctx.prepare_homologs([i["protein"] for i in items])
    exposure = None if probes is None else exposure_records(probes)
    if literature:
        genes, pmids, dates = papers(items, ctx.cache)
    for item in items:
        protein = item["protein"]
        accession = protein.split(":", 1)[1]
        entry = uniprot_entry(accession, ctx.cache) if uniprot else None
        recorded = item.get("prior_knowledge") or {}
        for target in item["target_annotations"]:
            old_text = (target.get("prior_knowledge") or {}).get("text")
            measure_target(ctx, protein, target, spec, entry)
            if not uniprot and old_text:
                target["prior_knowledge"]["text"] = old_text
        terms = experimental_terms(ctx, protein)
        pk: dict[str, Any] = {
            f"n_experimental_terms_{aspect}": len(terms.get(aspect, ())) for aspect in "FPC"
        }
        pk["n_experimental_terms"] = sum(len(v) for v in terms.values())
        if literature:
            pk["literature"] = item_literature(
                pmids.get(accession, []), dates, genes.get(accession, []), spec
            )
        elif recorded.get("literature"):
            pk["literature"] = recorded["literature"]
        kept = (
            recorded.get("exposure")
            if exposure is None
            else exposure.get(item["id"])
        )
        if kept:
            pk["exposure"] = kept
        item["prior_knowledge"] = pk
        summarise_item(item)


# --- strata -----------------------------------------------------------------


def resolve(path: str, target: dict, item: dict, predictor: str | None = None) -> Any:
    """Value of a measure path (``target.…`` or ``item.…``) for one target.

    A list of records keyed by ``predictor`` (literature cutoffs, exposure) is
    entered at the record of ``predictor``; any other list is an error.

    >>> t = {"difficulty": "EASY", "prior_knowledge": {"literature": {"cutoffs": [{"predictor": "m", "before_cutoff": True}]}}}
    >>> resolve("target.difficulty", t, {}), resolve("target.prior_knowledge.literature.cutoffs.before_cutoff", t, {}, "m")
    ('EASY', True)
    >>> resolve("target.prior_knowledge.homolog.level", t, {}) is None
    True
    """
    root, *parts = path.split(".")
    if root not in ("target", "item"):
        raise ValueError(f"measure path {path!r} must start with target. or item.")
    value: Any = target if root == "target" else item
    for part in parts:
        if isinstance(value, list):
            if not all(isinstance(v, dict) and "predictor" in v for v in value):
                raise ValueError(f"{path}: cannot enter a list that is not keyed by predictor")
            if predictor is None:
                raise ValueError(f"{path} reads a per-predictor list; name a predictor")
            value = next((v for v in value if v["predictor"] == predictor), None)
        if value is None:
            return None
        if not isinstance(value, dict):
            raise ValueError(f"{path}: {part!r} is below a scalar")
        value = value.get(part)
    if isinstance(value, list) and value and isinstance(value[0], dict) and "predictor" in value[0]:
        raise ValueError(f"{path} ends at a per-predictor list; add a field")
    return value


JSON_SCHEMA = Path(__file__).resolve().parent / "schema" / "benchmark.schema.json"
ROOT_CLASSES = {"target": "TargetAnnotation", "item": "BenchmarkItem"}


@functools.cache
def schema_defs() -> dict[str, Any]:
    """Class definitions of the bundled JSON Schema."""
    return json.loads(JSON_SCHEMA.read_text())["$defs"]


def _ref(prop: dict) -> tuple[str | None, bool]:
    """(class referenced by a property, whether it is a list), from its JSON Schema."""
    options = prop.get("anyOf", [prop])
    for option in options:
        if isinstance(option.get("additionalProperties"), dict):
            raise ValueError("measure paths cannot enter an inlined dictionary")
        target = option.get("items", option)
        if "$ref" in target:
            return target["$ref"].rsplit("/", 1)[1], option.get("type") == "array" or "items" in option
    return None, False


@functools.cache
def path_shape(path: str) -> bool:
    """Check a measure path against the schema; True when it passes a per-predictor list.

    Raises ValueError for a path that names no slot, so a typo in a spec's
    filters or strata fails instead of matching nothing.

    >>> path_shape("target.prior_knowledge.literature.cutoffs.before_cutoff")
    True
    >>> path_shape("target.difficulty")
    False
    >>> path_shape("target.prior_knowledge.homolog.levle")
    Traceback (most recent call last):
    ...
    ValueError: measure path 'target.prior_knowledge.homolog.levle': HomologKnowledge has no slot 'levle'
    """
    root, *parts = path.split(".")
    if root not in ROOT_CLASSES or not parts:
        raise ValueError(f"measure path {path!r} must start with target. or item. and name a slot")
    defs = schema_defs()
    cls: str | None = ROOT_CLASSES[root]
    keyed = False
    for part in parts:
        if cls is None:
            raise ValueError(f"measure path {path!r}: {part!r} is below a scalar")
        props = defs[cls].get("properties", {})
        if part not in props:
            raise ValueError(f"measure path {path!r}: {cls} has no slot {part!r}")
        cls, is_list = _ref(props[part])
        if cls and "properties" not in defs[cls]:
            cls = None  # an enum: a scalar value
        if cls and is_list:
            if "predictor" not in defs[cls].get("properties", {}):
                raise ValueError(f"measure path {path!r}: {part!r} is a list not keyed by predictor")
            keyed = True
    if cls is not None:
        raise ValueError(f"measure path {path!r} ends at a {cls}; name one of its slots")
    return keyed


def per_predictor(path: str) -> bool:
    """Does a measure path pass through a per-predictor list?

    >>> per_predictor("target.prior_knowledge.literature.cutoffs.before_cutoff"), per_predictor("target.difficulty")
    (True, False)
    """
    return path_shape(path)


def check_spec_paths(spec: dict) -> None:
    """Raise ValueError if any stratify_by, strata or target_filters path names no slot."""
    paths = list(stratify_by(spec))
    paths += [c["measure"] for s in spec.get("strata") or [] for c in s["conditions"]]
    paths += [c["measure"] for c in spec.get("target_filters") or []]
    for path in paths:
        path_shape(path)


def as_text(value: Any) -> str:
    """A measure value as a stratum label.

    >>> as_text(True), as_text(None), as_text(3), as_text("EASY")
    ('true', 'unknown', '3', 'EASY')
    """
    if value is None:
        return "unknown"
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _compare(actual: Any, written: str) -> int:
    """Compare a measure value with a written value: -1, 0 or 1."""
    if isinstance(actual, bool):
        expected: Any = written.lower() == "true"
    elif isinstance(actual, (int, float)):
        expected = float(written)
    else:
        expected = written
    return (actual > expected) - (actual < expected)


def holds(condition: dict, target: dict, item: dict, predictor: str | None = None) -> bool:
    """Does a StratumCondition hold for a target? A condition's own predictor overrides ``predictor``.

    >>> t = {"prior_knowledge": {"experimental": {"n_terms_same_aspect": 0}, "homolog": {"level": "NONE"}}}
    >>> holds({"measure": "target.prior_knowledge.experimental.n_terms_same_aspect", "operator": "AT_MOST", "value": "0"}, t, {})
    True
    >>> holds({"measure": "target.prior_knowledge.homolog.level", "operator": "IN", "values": ["SUBFAMILY", "FAMILY"]}, t, {})
    False
    >>> holds({"measure": "target.prior_knowledge.text.in_current_go_lines", "operator": "ABSENT"}, t, {})
    True
    """
    actual = resolve(condition["measure"], target, item, condition.get("predictor") or predictor)
    op = condition["operator"]
    if op == "PRESENT":
        return actual is not None
    if op == "ABSENT":
        return actual is None
    if actual is None:
        return False
    if op in ("IN", "NOT_IN"):
        found = any(_compare(actual, str(v)) == 0 for v in condition.get("values") or [])
        return found if op == "IN" else not found
    if "value" not in condition:
        raise ValueError(f"{op} on {condition['measure']} needs a value")
    order = _compare(actual, str(condition["value"]))
    return {
        "EQUALS": order == 0,
        "NOT_EQUALS": order != 0,
        "LESS_THAN": order < 0,
        "AT_MOST": order <= 0,
        "AT_LEAST": order >= 0,
        "GREATER_THAN": order > 0,
    }[op]


def in_stratum(stratum: dict, target: dict, item: dict, predictor: str | None = None) -> bool:
    """Do all of a Stratum's conditions hold?"""
    return all(holds(c, target, item, predictor) for c in stratum["conditions"])


def stratify_by(spec: dict) -> list[str]:
    """The spec's stratify_by paths, or the defaults."""
    return list(spec.get("stratify_by") or DEFAULT_STRATIFY_BY)


def exposure_predictors(items: list[dict]) -> list[str]:
    """Predictors with exposure records on any item."""
    return sorted(
        {e["predictor"] for i in items for e in (i.get("prior_knowledge") or {}).get("exposure") or []}
    )


def stratum_counts(benchmark: dict) -> list[dict]:
    """CountTable rows of the benchmark's targets per stratum value and named stratum.

    A per-predictor path is counted once per predictor that has records for it,
    as ``path[predictor]``.
    """
    spec = benchmark["spec"]
    check_spec_paths(spec)
    pairs = [(item, t) for item in benchmark["items"] for t in item["target_annotations"]]
    rows = []
    for path in stratify_by(spec):
        if per_predictor(path):
            names = (
                exposure_predictors(benchmark["items"])
                if ".exposure." in path
                else [name for name, _ in predictor_cutoffs(spec)]
            )
            keyed: list[tuple[str, str | None]] = [(f"{path}[{name}]", name) for name in names]
        else:
            keyed = [(path, None)]
        for dimension, predictor in keyed:
            counts = Counter(as_text(resolve(path, t, item, predictor)) for item, t in pairs)
            rows += [
                {"dimension": dimension, "value": value, "count": n}
                for value, n in sorted(counts.items())
            ]
    for stratum in spec.get("strata") or []:
        needs = [c for c in stratum["conditions"] if per_predictor(c["measure"]) and not c.get("predictor")]
        if needs:
            continue  # depends on the scored predictor; counted in score reports only
        n = sum(in_stratum(stratum, t, item) for item, t in pairs)
        rows += [
            {"dimension": f"stratum:{stratum['name']}", "value": "in", "count": n},
            {"dimension": f"stratum:{stratum['name']}", "value": "out", "count": len(pairs) - n},
        ]
    return rows
