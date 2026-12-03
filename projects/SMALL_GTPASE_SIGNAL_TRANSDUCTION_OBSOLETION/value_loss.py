#!/usr/bin/env python3
"""Triage same-gene value loss for small-GTPase BP annotations.

``inventory.py`` writes the target terms and local review-action inventory, and
``review_existing_annotations.py`` records the reviewed ``GO:0007264``-branch
annotations in this checkout. This script asks a narrower question for each row:
if the target-branch BP row vanished, is there a reviewed non-target BP term, a
proposed outside-branch replacement, or a core-function process on the same gene
that already captures the likely downstream biology?

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/value_loss.py
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import yaml
from review_existing_annotations import (
    FAMILY_ORDER,
    ROLE_ORDER,
    assert_family_map_matches_target_terms,
    evidence_bucket,
    term_sign,
)


REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent

YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

BP_QUALIFIER_PREFIXES = ("involved_in", "acts_upstream")
KEPT_ACTIONS = {"ACCEPT", "KEEP_AS_NON_CORE", "MODIFY", "NEW"}
NON_RETAINED_ACTIONS = {"MARK_AS_OVER_ANNOTATED", "REMOVE"}

PROCESS_CATEGORY_LABELS = {
    "actin_cytoskeleton": "actin/cytoskeleton/polarity/migration",
    "autophagy": "autophagy",
    "camp_pka": "cAMP/PKA signaling",
    "cell_junction": "cell-cell junction/adhesion",
    "hematopoietic_activation": "hematopoietic immune/platelet activation",
    "integrin_adhesion": "integrin/adhesion",
    "mapk": "MAPK/ERK/JNK signaling",
    "nucleocytoplasmic_transport": "nucleocytoplasmic transport",
    "septation_cytokinesis": "septation/cytokinesis",
    "tor": "TOR/nutrient signaling",
    "vesicle_traffic": "vesicle/organelle traffic",
}

COARSE_CONTEXT_CATEGORY_LABELS = {
    "migration_axon_guidance": "migration/motility/axon-guidance outcome",
    "proliferation_cell_fate": "cell proliferation/differentiation/fate outcome",
    "receptor_pathway": "receptor pathway containing Ras",
}

CATEGORY_PATTERNS = {
    "actin_cytoskeleton": (
        r"\bactin\b",
        r"\bcytoskeleton\b",
        r"\bcell migration\b",
        r"\bcell motility\b",
        r"\bcell morphogenesis\b",
        r"\bcell polarity\b",
        r"\bcell projection\b",
        r"\bchemotaxis\b",
        r"\baxon extension\b",
        r"\baxon guidance\b",
        r"\baxonogenesis\b",
        r"\bdendrite (?:development|extension|morphogenesis)\b",
        r"\bfilopod",
        r"\bgrowth cone\b",
        r"\blamellipod",
        r"\bneuron migration\b",
        r"\bneuron projection\b",
        r"\bneurite\b",
        r"\bpostsynaptic specialization assembly\b",
        r"\bpseudopod",
        r"\bruffle\b",
        r"\bbleb assembly\b",
    ),
    "autophagy": (
        r"\baggrephagy\b",
        r"\bautophag",
        r"\bmacroautophagy\b",
        r"\bmitophagy\b",
        r"\bpexophagy\b",
    ),
    "camp_pka": (
        r"\badenylate cyclase\b",
        r"\bcamp signaling\b",
        r"\bcamp/?pka\b",
        r"\bcamp-mediated signaling\b",
        r"\bchemotaxis to camp\b",
        r"\bcyclic amp\b",
        r"\bpka signal",
    ),
    "cell_junction": (
        r"\badherens junction\b",
        r"\bcell junction\b",
        r"\bcell-cell adhesion\b",
        r"\bcell-cell junction\b",
    ),
    "hematopoietic_activation": (
        r"\bactivated t cell proliferation\b",
        r"\bnatural killer cell activation\b",
        r"\bnatural killer cell mediated cytotoxicity\b",
        r"\bplatelet activation\b",
    ),
    "integrin_adhesion": (
        r"\bintegrin\b",
        r"\bcell-matrix adhesion\b",
        r"\bcell-substrate adhesion\b",
        r"\bfocal adhesion\b",
    ),
    "mapk": (
        r"\bmapk\b",
        r"\bmap kinase\b",
        r"\berk1 and erk2\b",
        r"\bjnk cascade\b",
        r"\bp38mapk\b",
    ),
    "nucleocytoplasmic_transport": (
        r"\bnuclear export\b",
        r"\bnuclear import\b",
        r"\bnucleocytoplasmic transport\b",
        r"\bprotein import into nucleus\b",
        r"\brna export from nucleus\b",
    ),
    "septation_cytokinesis": (
        r"\bcell septum\b",
        r"\bmitotic cell division\b",
        r"\bcontractile ring\b",
        r"\bcytokinesis\b",
        r"\bmitotic exit\b",
        r"\bseptation\b",
        r"\bdivision septum\b",
    ),
    "tor": (
        r"\bamino acid starvation\b",
        r"\bmtor\b",
        r"\btor signaling\b",
        r"\btorc[12]\b",
    ),
    "vesicle_traffic": (
        r"\bendocyt",
        r"\bendosom",
        r"\bexocyt",
        r"\bgolgi\b",
        r"\blysosom(?:e|al) (?:localization|organization|transport)\b",
        r"\bphagocyt",
        r"\bsecretory granule\b",
        r"\bvesicle",
    ),
}

COARSE_CONTEXT_PATTERNS = {
    "proliferation_cell_fate": (
        r"\bcell fate\b",
        r"\bcell population proliferation\b",
        r"\bdifferentiation\b",
        r"\bproliferation\b",
        r"\bvulval development\b",
    ),
    "receptor_pathway": (
        r"\bb cell receptor signaling pathway\b",
        r"\bepidermal growth factor receptor signaling pathway\b",
        r"\bfc-epsilon receptor signaling pathway\b",
        r"\bfibroblast growth factor receptor signaling pathway\b",
        r"\binsulin receptor signaling pathway\b",
        r"\binsulin-like growth factor receptor signaling pathway\b",
        r"\bneurotrophin trk receptor signaling pathway\b",
        r"\bsevenless signaling pathway\b",
        r"\bt cell receptor signaling pathway\b",
        r"\btorso signaling pathway\b",
    ),
}

RAS_COARSE_CONTEXT_PATTERNS = {
    "migration_axon_guidance": (
        r"\baxon extension\b",
        r"\baxon guidance\b",
        r"\baxonogenesis\b",
        r"\bcell migration\b",
        r"\bcell morphogenesis\b",
        r"\bcell motility\b",
        r"\bneuron migration\b",
        r"\bneuron projection\b",
    ),
}

EXPECTED_CATEGORIES_BY_FAMILY = {
    "ARF": {"vesicle_traffic"},
    "Cdc42": {
        "actin_cytoskeleton",
        "cell_junction",
        "integrin_adhesion",
        "mapk",
        "septation_cytokinesis",
        "tor",
        "vesicle_traffic",
    },
    "Rab": {"autophagy", "vesicle_traffic"},
    "Rac": {
        "actin_cytoskeleton",
        "cell_junction",
        "hematopoietic_activation",
        "integrin_adhesion",
        "mapk",
        "septation_cytokinesis",
        "tor",
        "vesicle_traffic",
    },
    "Ral": {"actin_cytoskeleton", "vesicle_traffic"},
    "Ran": {"nucleocytoplasmic_transport"},
    "Rap": {
        "actin_cytoskeleton",
        "cell_junction",
        "hematopoietic_activation",
        "integrin_adhesion",
        "mapk",
        "vesicle_traffic",
    },
    "Ras": {
        "actin_cytoskeleton",
        "camp_pka",
        "cell_junction",
        "hematopoietic_activation",
        "integrin_adhesion",
        "mapk",
        "tor",
        "vesicle_traffic",
    },
    "Rho": {
        "actin_cytoskeleton",
        "cell_junction",
        "integrin_adhesion",
        "mapk",
        "septation_cytokinesis",
        "tor",
        "vesicle_traffic",
    },
    "septation": {"septation_cytokinesis"},
}
EXPECTED_CATEGORIES_BY_FAMILY["small_GTPase"] = set().union(
    *EXPECTED_CATEGORIES_BY_FAMILY.values()
)

STATIC_MAPPING_BY_FAMILY = {
    "ARF": "vesicle-mediated transport, Golgi traffic, secretion, or endocytosis",
    "Cdc42": (
        "actin cytoskeleton organization, polarity, adhesion/junction "
        "remodeling, MAPK/TOR output, cytokinesis, "
        "or vesicle traffic"
    ),
    "Rab": "vesicle-mediated transport, organelle localization, or autophagy",
    "Rac": (
        "actin cytoskeleton organization, migration, adhesion/junction "
        "remodeling, immune-effector activation, MAPK/TOR output, "
        "or phagocytosis"
    ),
    "Ral": "vesicle trafficking, exocytosis, or cytoskeleton organization",
    "Ran": "nucleocytoplasmic transport",
    "Rap": (
        "integrin or cell-cell adhesion signaling, immune/platelet activation, "
        "MAPK-linked output, or vesicle traffic"
    ),
    "Ras": (
        "MAPK/ERK, TOR/nutrient, cAMP/PKA, polarity/adhesion, junction "
        "remodeling, immune/platelet activation, or vesicle-traffic output"
    ),
    "Rho": (
        "actin cytoskeleton organization, polarity, adhesion/junction remodeling, "
        "MAPK/TOR output, cytokinesis, or vesicle traffic"
    ),
    "septation": "septation-initiation-network control of cytokinesis",
    "small_GTPase": "the specific Ras/Rab/Rho/Rac/Ran/Rap/Ral/ARF downstream process",
}

VALUE_LOSS_ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "role",
    "role_source",
    "has_role_mf",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "evidence_type",
    "evidence_bucket",
    "original_reference_id",
    "action",
    "value_loss_bucket",
    "outside_replacement_count",
    "outside_replacement_ids",
    "outside_replacement_labels",
    "kept_non_target_bp_source_count",
    "kept_non_target_bp_count",
    "likely_downstream_bp_source_count",
    "likely_downstream_bp_count",
    "core_downstream_bp_source_count",
    "core_downstream_bp_count",
    "strongest_likely_downstream_evidence_bucket",
    "likely_downstream_evidence_buckets",
    "likely_downstream_categories",
    "likely_downstream_term_ids",
    "likely_downstream_labels",
    "likely_downstream_sources",
    "coarse_context_bp_source_count",
    "coarse_context_bp_count",
    "coarse_context_categories",
    "coarse_context_term_ids",
    "coarse_context_labels",
    "opposite_sign_downstream_bp_source_count",
    "opposite_sign_downstream_bp_count",
    "opposite_sign_downstream_categories",
    "opposite_sign_downstream_term_ids",
    "opposite_sign_downstream_labels",
    "path",
]

PROCESS_TERM_FIELDS = [
    "organism",
    "gene",
    "term_id",
    "term_label",
    "source",
    "review_action",
    "evidence_type",
    "evidence_bucket",
    "qualifier",
    "categories",
    "coarse_context_categories",
    "path",
]

BUCKET_COUNT_FIELDS = ["value_loss_bucket", "count", "share"]
FAMILY_ROLE_BUCKET_FIELDS = [
    "term_family",
    "role",
    "value_loss_bucket",
    "count",
    "share",
]
EXAMPLE_FIELDS = [
    "value_loss_bucket",
    "organism",
    "gene",
    "role",
    "term_family",
    "term_label",
    "action",
    "outside_replacement_labels",
    "likely_downstream_labels",
    "coarse_context_labels",
    "opposite_sign_downstream_labels",
    "path",
]

SINGLE_TERM_LIKELY_FIELDS = [
    "organism",
    "gene",
    "term_family",
    "role",
    "has_role_mf",
    "term_label",
    "evidence_bucket",
    "evidence_type",
    "original_reference_id",
    "action",
    "likely_downstream_labels",
    "likely_downstream_evidence_buckets",
    "likely_downstream_sources",
    "coarse_context_labels",
    "path",
]

EXAMPLES_PER_BUCKET = 8
HIGH_VALUE_TABLE_ROWS = 12
CATEGORY_EXCLUSION_PATTERNS = {
    "camp_pka": (r"\breceptor signaling pathway\b",),
}

BUCKET_ORDER = [
    "explicit_downstream_replacement",
    "likely_downstream_present",
    "opposite_sign_downstream_present",
    "target_branch_refinement",
    "role_mf_but_no_likely_downstream_bp",
    "only_other_bp",
    "no_other_bp",
    "superseded_too_general",
    "not_retained",
    "undecided",
    "new_target_proposal",
]
COVERING_EVIDENCE_ORDER = [
    "experimental",
    "IBA",
    "other",
    "IEA",
    "core_function",
]
LIKELY_UNIQUE_BUCKETS = {
    "opposite_sign_downstream_present",
    "target_branch_refinement",
    "role_mf_but_no_likely_downstream_bp",
    "only_other_bp",
    "no_other_bp",
}


@dataclass(frozen=True)
class ProcessTerm:
    term_id: str
    term_label: str
    source: str
    review_action: str
    qualifier: str
    evidence_type: str

    @property
    def categories(self) -> tuple[str, ...]:
        return categorize_process(self.term_label)

    @property
    def coarse_context_categories(self) -> tuple[str, ...]:
        return categorize_coarse_context(self.term_label)

    @property
    def ras_coarse_context_categories(self) -> tuple[str, ...]:
        return categorize_ras_coarse_context(self.term_label)

    @property
    def evidence_bucket(self) -> str:
        if self.evidence_type:
            return evidence_bucket(self.evidence_type)
        if self.source == "core_function":
            return "core_function"
        raise ValueError(
            f"{self.source} term {self.term_id} {self.term_label!r} "
            "has no evidence_type"
        )


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_ids(path: Path) -> set[str]:
    with path.open(newline="") as handle:
        reader = csv.reader(handle)
        next(reader, None)
        return {row[0] for row in reader if row}


def write_tsv(
    path: Path, rows: Iterable[dict[str, object]], fieldnames: list[str]
) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def unique_join(values: Iterable[str]) -> str:
    seen: set[str] = set()
    out: list[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            out.append(value)
    return "|".join(out)


def review_action(ann: dict[str, object]) -> str:
    review = ann.get("review") or {}
    return str(review.get("action") or "PENDING")


def categories_for_text(text: str) -> tuple[str, ...]:
    text = text.lower()
    if coarse_context_categories_for_text(text):
        return ()
    return tuple(
        category
        for category, patterns in CATEGORY_PATTERNS.items()
        if any(re.search(pattern, text) for pattern in patterns)
        and not any(
            re.search(exclusion, text)
            for exclusion in CATEGORY_EXCLUSION_PATTERNS.get(category, ())
        )
    )


def coarse_context_categories_for_text(text: str) -> tuple[str, ...]:
    text = text.lower()
    return tuple(
        category
        for category, patterns in COARSE_CONTEXT_PATTERNS.items()
        if any(re.search(pattern, text) for pattern in patterns)
    )


def ras_coarse_context_categories_for_text(text: str) -> tuple[str, ...]:
    text = text.lower()
    return tuple(
        category
        for category, patterns in RAS_COARSE_CONTEXT_PATTERNS.items()
        if any(re.search(pattern, text) for pattern in patterns)
    )


def categorize_process(label: str) -> tuple[str, ...]:
    return categories_for_text(label)


def categorize_coarse_context(label: str) -> tuple[str, ...]:
    return coarse_context_categories_for_text(label)


def categorize_ras_coarse_context(label: str) -> tuple[str, ...]:
    return ras_coarse_context_categories_for_text(label)


def is_bp_annotation(ann: dict[str, object]) -> bool:
    qualifier = str(ann.get("qualifier") or "")
    return qualifier.startswith(BP_QUALIFIER_PREFIXES)


def load_bp_term_ids() -> set[str]:
    paths = sorted((REPO / "cache/enums").glob("gobiologicalprocessenum_*.csv"))
    if len(paths) != 1:
        raise ValueError(
            f"Expected one cached gobiologicalprocessenum_*.csv, found {len(paths)}"
        )
    return read_ids(paths[0])


def assert_value_loss_family_maps_complete() -> None:
    families = set(FAMILY_ORDER) - {"outside_target"}
    for name, mapping in (
        ("EXPECTED_CATEGORIES_BY_FAMILY", EXPECTED_CATEGORIES_BY_FAMILY),
        ("STATIC_MAPPING_BY_FAMILY", STATIC_MAPPING_BY_FAMILY),
    ):
        missing = sorted(families - set(mapping))
        stale = sorted(set(mapping) - families)
        if missing or stale:
            raise ValueError(
                f"{name} and FAMILY_ORDER disagree: missing={missing}; stale={stale}"
            )


def sign_compatible(target_sign: str, process: ProcessTerm) -> bool:
    process_label = process.term_label
    process_sign = term_sign(process_label)
    if target_sign == "positive" and process_sign == "negative":
        return False
    if target_sign == "negative" and process_sign == "positive":
        return False
    return True


def load_review(path: Path) -> dict[str, object]:
    return yaml.load(path.read_text(), Loader=YAML_LOADER) or {}


def target_annotations(
    review: dict[str, object], target_terms: set[str]
) -> list[dict[str, object]]:
    return [
        ann
        for ann in review.get("existing_annotations") or []
        if (ann.get("term") or {}).get("id") in target_terms
    ]


def assert_same_annotation(
    tsv_row: dict[str, str],
    ann: dict[str, object],
    path: str,
    index: int,
) -> None:
    term = ann.get("term") or {}
    expected = {
        "term_id": term.get("id") or "",
        "evidence_type": ann.get("evidence_type") or "",
        "original_reference_id": ann.get("original_reference_id") or "",
        "action": review_action(ann),
    }
    actual = {key: tsv_row[key] for key in expected}
    if actual != expected:
        raise ValueError(
            f"{path} target annotation {index} does not match "
            f"local_reviewed_target_rows.tsv: {actual} != {expected}"
        )


def merge_role_mf_flags(
    reviewed_rows: list[dict[str, str]], inventory_rows: list[dict[str, str]]
) -> list[dict[str, str]]:
    reviewed_by_path: dict[str, list[dict[str, str]]] = defaultdict(list)
    inventory_by_path: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in reviewed_rows:
        reviewed_by_path[row["path"]].append(row)
    for row in inventory_rows:
        inventory_by_path[row["path"]].append(row)

    merged: list[dict[str, str]] = []
    for path, path_rows in reviewed_by_path.items():
        flag_rows = inventory_by_path[path]
        if len(path_rows) != len(flag_rows):
            raise ValueError(
                f"{path} has {len(path_rows)} reviewed rows but "
                f"{len(flag_rows)} inventory rows"
            )
        for index, (reviewed, inventory) in enumerate(
            zip(path_rows, flag_rows, strict=True), start=1
        ):
            for key in (
                "term_id",
                "evidence_type",
                "original_reference_id",
                "action",
            ):
                if reviewed[key] != inventory[key]:
                    raise ValueError(
                        f"{path} row {index} differs in {key}: "
                        f"{reviewed[key]} != {inventory[key]}"
                    )
            merged_row = dict(reviewed)
            merged_row["has_role_mf"] = inventory["has_role_mf"]
            merged.append(merged_row)
    return merged


def add_process_term(
    process_terms: dict[str, ProcessTerm],
    term_id: str,
    term_label: str,
    source: str,
    action: str,
    qualifier: str = "",
    evidence_type: str = "",
) -> None:
    key = "\t".join((term_id, source, action, qualifier, evidence_type))
    process_terms.setdefault(
        key,
        ProcessTerm(
            term_id=term_id,
            term_label=term_label,
            source=source,
            review_action=action,
            qualifier=qualifier,
            evidence_type=evidence_type,
        ),
    )


def collect_process_terms(
    review: dict[str, object], target_terms: set[str], bp_terms: set[str]
) -> list[ProcessTerm]:
    process_terms: dict[str, ProcessTerm] = {}
    for ann in review.get("existing_annotations") or []:
        if ann.get("negated"):
            continue
        action = review_action(ann)
        if action not in KEPT_ACTIONS:
            continue
        term = ann.get("term") or {}
        term_id = str(term.get("id") or "")
        term_label = str(term.get("label") or "")
        qualifier = str(ann.get("qualifier") or "")
        if is_bp_annotation(ann) and term_id not in target_terms and action != "MODIFY":
            source = "new_proposal" if action == "NEW" else "reviewed_annotation"
            add_process_term(
                process_terms,
                term_id,
                term_label,
                source,
                action,
                qualifier,
                str(ann.get("evidence_type") or ""),
            )

        review_block = ann.get("review") or {}
        if action != "MODIFY" or not is_bp_annotation(ann):
            continue
        for replacement in review_block.get("proposed_replacement_terms") or []:
            replacement_id = str(replacement.get("id") or "")
            replacement_label = str(replacement.get("label") or "")
            if (
                replacement_id
                and replacement_id in bp_terms
                and replacement_id not in target_terms
            ):
                add_process_term(
                    process_terms,
                    replacement_id,
                    replacement_label,
                    "modify_replacement",
                    action,
                    evidence_type=str(ann.get("evidence_type") or ""),
                )

    for core in review.get("core_functions") or []:
        for term in core.get("directly_involved_in") or []:
            term_id = str(term.get("id") or "")
            if term_id and term_id not in target_terms:
                add_process_term(
                    process_terms,
                    term_id,
                    str(term.get("label") or ""),
                    "core_function",
                    "",
                )

    return sorted(
        process_terms.values(),
        key=lambda term: (
            term.source,
            term.term_id,
            term.review_action,
            term.evidence_type,
            term.qualifier,
        ),
    )


def share(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


def row_bucket(
    row: dict[str, str],
    outside_replacements: list[tuple[str, str]],
    likely_terms: list[ProcessTerm],
    opposite_sign_terms: list[ProcessTerm],
    process_terms: list[ProcessTerm],
) -> str:
    action = row["action"]
    if action == "NEW":
        return "new_target_proposal"
    if action in NON_RETAINED_ACTIONS:
        return "not_retained"
    if action == "UNDECIDED":
        return "undecided"
    if action == "PENDING":
        raise ValueError("PENDING is not a reviewed action")
    if action == "TOO_GENERAL":
        # The superseding row carries the useful BP; inspect its bucket if it
        # also stays in the target branch.
        return "superseded_too_general"
    if outside_replacements:
        return "explicit_downstream_replacement"
    if likely_terms:
        return "likely_downstream_present"
    if opposite_sign_terms:
        return "opposite_sign_downstream_present"
    if action == "MODIFY":
        return "target_branch_refinement"
    if not process_terms:
        return "no_other_bp"
    if row["has_role_mf"] == "true":
        return "role_mf_but_no_likely_downstream_bp"
    return "only_other_bp"


def outside_replacements(
    row: dict[str, str], target_terms: set[str], bp_terms: set[str]
) -> list[tuple[str, str]]:
    ids = row["replacement_term_ids"].split("|") if row["replacement_term_ids"] else []
    labels = (
        row["replacement_term_labels"].split("|")
        if row["replacement_term_labels"]
        else []
    )
    return [
        (term_id, label)
        for term_id, label in zip(ids, labels, strict=True)
        if term_id in bp_terms and term_id not in target_terms
    ]


def ras_coarse_context_applies(
    row: dict[str, str],
    path_target_families: set[str],
) -> bool:
    return row["term_family"] == "Ras" or (
        row["term_family"] == "small_GTPase" and "Ras" in path_target_families
    )


def coarse_context_categories_for_row(
    process: ProcessTerm,
    demote_ras_cell_behavior: bool,
) -> tuple[str, ...]:
    categories = list(process.coarse_context_categories)
    if demote_ras_cell_behavior:
        categories.extend(process.ras_coarse_context_categories)
    return tuple(dict.fromkeys(categories))


def admitted_categories(
    row: dict[str, str],
    process: ProcessTerm,
    demote_ras_cell_behavior: bool,
) -> set[str]:
    categories = set(process.categories).intersection(
        EXPECTED_CATEGORIES_BY_FAMILY[row["term_family"]]
    )
    if demote_ras_cell_behavior and process.ras_coarse_context_categories:
        categories.discard("actin_cytoskeleton")
    return categories


def category_matching_process_terms(
    row: dict[str, str],
    process_terms: list[ProcessTerm],
    demote_ras_cell_behavior: bool,
) -> list[ProcessTerm]:
    return [
        term
        for term in process_terms
        if admitted_categories(row, term, demote_ras_cell_behavior)
    ]


def coarse_context_process_terms(
    row: dict[str, str],
    process_terms: list[ProcessTerm],
    demote_ras_cell_behavior: bool,
) -> list[ProcessTerm]:
    if row["term_family"] not in {"Ras", "small_GTPase"}:
        return []
    return [
        term
        for term in process_terms
        if coarse_context_categories_for_row(term, demote_ras_cell_behavior)
    ]


def current_coverage_process_terms(
    process_terms: list[ProcessTerm],
) -> list[ProcessTerm]:
    new_proposal_term_ids = {
        term.term_id for term in process_terms if term.source == "new_proposal"
    }
    return [
        term
        for term in process_terms
        if term.source != "new_proposal"
        and not (
            term.source == "core_function" and term.term_id in new_proposal_term_ids
        )
    ]


def relevant_process_terms(
    row: dict[str, str],
    category_terms: list[ProcessTerm],
) -> list[ProcessTerm]:
    target_sign = row["term_sign"] or term_sign(row["term_label"])
    return [term for term in category_terms if sign_compatible(target_sign, term)]


def opposite_sign_process_terms(
    row: dict[str, str],
    category_terms: list[ProcessTerm],
) -> list[ProcessTerm]:
    likely = set(relevant_process_terms(row, category_terms))
    return [term for term in category_terms if term not in likely]


def covering_evidence_order(bucket: str) -> int:
    try:
        return COVERING_EVIDENCE_ORDER.index(bucket)
    except ValueError:
        return len(COVERING_EVIDENCE_ORDER)


def ordered_evidence_buckets(buckets: Iterable[str]) -> list[str]:
    return sorted(
        set(buckets),
        key=lambda bucket: (covering_evidence_order(bucket), bucket),
    )


def strongest_covering_evidence_bucket(terms: list[ProcessTerm]) -> str:
    buckets = ordered_evidence_buckets(term.evidence_bucket for term in terms)
    return buckets[0] if buckets else ""


def distinct_term_count(terms: Iterable[ProcessTerm]) -> int:
    return len({term.term_id for term in terms})


def process_term_rows(
    rows_by_path: dict[str, list[dict[str, str]]],
    terms_by_path: dict[str, list[ProcessTerm]],
) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for path, terms in terms_by_path.items():
        first_row = rows_by_path[path][0]
        for term in terms:
            out.append(
                {
                    "organism": first_row["organism"],
                    "gene": first_row["gene"],
                    "term_id": term.term_id,
                    "term_label": term.term_label,
                    "source": term.source,
                    "review_action": term.review_action,
                    "evidence_type": term.evidence_type,
                    "evidence_bucket": term.evidence_bucket,
                    "qualifier": term.qualifier,
                    "categories": unique_join(term.categories),
                    "coarse_context_categories": unique_join(
                        term.coarse_context_categories
                    ),
                    "path": path,
                }
            )
    return out


def collect_value_loss_rows(
    target_terms: dict[str, str],
    reviewed_rows: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    target_ids = set(target_terms)
    bp_terms = load_bp_term_ids()
    rows_by_path: dict[str, list[dict[str, str]]] = defaultdict(list)
    reviews_by_path: dict[str, dict[str, object]] = {}
    process_terms_by_path: dict[str, list[ProcessTerm]] = {}

    for row in reviewed_rows:
        rows_by_path[row["path"]].append(row)

    for rel_path, rows in rows_by_path.items():
        review = load_review(REPO / rel_path)
        reviews_by_path[rel_path] = review
        annotations = target_annotations(review, target_ids)
        if len(annotations) != len(rows):
            raise ValueError(
                f"{rel_path} has {len(annotations)} target annotations but "
                f"local_reviewed_target_rows.tsv has {len(rows)} rows"
            )
        for index, (row, ann) in enumerate(
            zip(rows, annotations, strict=True), start=1
        ):
            assert_same_annotation(row, ann, rel_path, index)
        process_terms_by_path[rel_path] = collect_process_terms(
            review, target_ids, bp_terms
        )

    value_rows: list[dict[str, str]] = []
    for row in reviewed_rows:
        process_terms = process_terms_by_path[row["path"]]
        coverage_terms = current_coverage_process_terms(process_terms)
        path_target_families = {
            target_row["term_family"] for target_row in rows_by_path[row["path"]]
        }
        demote_ras_cell_behavior = ras_coarse_context_applies(row, path_target_families)
        category_terms = category_matching_process_terms(
            row, coverage_terms, demote_ras_cell_behavior
        )
        likely_terms = relevant_process_terms(row, category_terms)
        opposite_sign_terms = opposite_sign_process_terms(row, category_terms)
        coarse_context_terms = coarse_context_process_terms(
            row, coverage_terms, demote_ras_cell_behavior
        )
        categories = sorted(
            {
                category
                for term in likely_terms
                for category in admitted_categories(row, term, demote_ras_cell_behavior)
            },
            key=category_order,
        )
        opposite_sign_categories = sorted(
            {
                category
                for term in opposite_sign_terms
                for category in admitted_categories(row, term, demote_ras_cell_behavior)
            },
            key=category_order,
        )
        coarse_context_categories = sorted(
            {
                category
                for term in coarse_context_terms
                for category in coarse_context_categories_for_row(
                    term, demote_ras_cell_behavior
                )
            },
            key=coarse_context_category_order,
        )
        replacements = outside_replacements(row, target_ids, bp_terms)
        core_terms = [term for term in likely_terms if term.source == "core_function"]
        covering_evidence_buckets = ordered_evidence_buckets(
            term.evidence_bucket for term in likely_terms
        )
        bucket = row_bucket(
            row, replacements, likely_terms, opposite_sign_terms, process_terms
        )

        value_rows.append(
            {
                "organism": row["organism"],
                "gene": row["gene"],
                "accession": row["accession"],
                "role": row["role"],
                "role_source": row["role_source"],
                "has_role_mf": row["has_role_mf"],
                "term_id": row["term_id"],
                "term_label": row["term_label"],
                "term_family": row["term_family"],
                "term_sign": term_sign(row["term_label"]),
                "evidence_type": row["evidence_type"],
                "evidence_bucket": evidence_bucket(row["evidence_type"]),
                "original_reference_id": row["original_reference_id"],
                "action": row["action"],
                "value_loss_bucket": bucket,
                "outside_replacement_count": str(len(replacements)),
                "outside_replacement_ids": "|".join(
                    replacement[0] for replacement in replacements
                ),
                "outside_replacement_labels": "|".join(
                    replacement[1] for replacement in replacements
                ),
                "kept_non_target_bp_source_count": str(len(process_terms)),
                "kept_non_target_bp_count": str(distinct_term_count(process_terms)),
                "likely_downstream_bp_source_count": str(len(likely_terms)),
                "likely_downstream_bp_count": str(distinct_term_count(likely_terms)),
                "core_downstream_bp_source_count": str(len(core_terms)),
                "core_downstream_bp_count": str(distinct_term_count(core_terms)),
                "strongest_likely_downstream_evidence_bucket": (
                    strongest_covering_evidence_bucket(likely_terms)
                ),
                "likely_downstream_evidence_buckets": unique_join(
                    covering_evidence_buckets
                ),
                "likely_downstream_categories": unique_join(categories),
                "likely_downstream_term_ids": unique_join(
                    term.term_id for term in likely_terms
                ),
                "likely_downstream_labels": unique_join(
                    term.term_label for term in likely_terms
                ),
                "likely_downstream_sources": unique_join(
                    term.source for term in likely_terms
                ),
                "coarse_context_bp_source_count": str(len(coarse_context_terms)),
                "coarse_context_bp_count": str(
                    distinct_term_count(coarse_context_terms)
                ),
                "coarse_context_categories": unique_join(coarse_context_categories),
                "coarse_context_term_ids": unique_join(
                    term.term_id for term in coarse_context_terms
                ),
                "coarse_context_labels": unique_join(
                    term.term_label for term in coarse_context_terms
                ),
                "opposite_sign_downstream_bp_source_count": str(
                    len(opposite_sign_terms)
                ),
                "opposite_sign_downstream_bp_count": str(
                    distinct_term_count(opposite_sign_terms)
                ),
                "opposite_sign_downstream_categories": unique_join(
                    opposite_sign_categories
                ),
                "opposite_sign_downstream_term_ids": unique_join(
                    term.term_id for term in opposite_sign_terms
                ),
                "opposite_sign_downstream_labels": unique_join(
                    term.term_label for term in opposite_sign_terms
                ),
                "path": row["path"],
            }
        )

    return value_rows, process_term_rows(rows_by_path, process_terms_by_path)


def category_order(category: str) -> int:
    return list(PROCESS_CATEGORY_LABELS).index(category)


def coarse_context_category_order(category: str) -> int:
    return list(COARSE_CONTEXT_CATEGORY_LABELS).index(category)


def ordered_bucket_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    total = len(rows)
    counts = Counter(row["value_loss_bucket"] for row in rows)
    return [
        {
            "value_loss_bucket": bucket,
            "count": str(counts[bucket]),
            "share": share(counts[bucket], total),
        }
        for bucket in BUCKET_ORDER
        if counts[bucket]
    ]


def family_role_bucket_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    family_index = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_index = {role: index for index, role in enumerate(ROLE_ORDER)}
    bucket_index = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}
    total = len(rows)
    counts = Counter(
        (row["term_family"], row["role"], row["value_loss_bucket"]) for row in rows
    )
    out = []
    for family, role, bucket in sorted(
        counts,
        key=lambda key: (
            family_index.get(key[0], 999),
            role_index.get(key[1], 999),
            bucket_index.get(key[2], 999),
        ),
    ):
        count = counts[(family, role, bucket)]
        out.append(
            {
                "term_family": family,
                "role": role,
                "value_loss_bucket": bucket,
                "count": str(count),
                "share": share(count, total),
            }
        )
    return out


def example_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    bucket_index = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}
    bucket_counts: Counter[str] = Counter()
    examples: list[dict[str, str]] = []
    seen: set[tuple[str, str, str, str, str, str]] = set()
    for row in sorted(
        rows,
        key=lambda row: (
            bucket_index[row["value_loss_bucket"]],
            row["organism"],
            row["gene"],
            row["term_family"],
            row["role"],
            row["term_label"],
            row["evidence_type"],
        ),
    ):
        bucket = row["value_loss_bucket"]
        if bucket_counts[bucket] >= EXAMPLES_PER_BUCKET:
            continue
        key = (
            bucket,
            row["organism"],
            row["gene"],
            row["role"],
            row["term_family"],
            row["term_label"],
        )
        if key in seen:
            continue
        seen.add(key)
        bucket_counts[bucket] += 1
        examples.append({field: row[field] for field in EXAMPLE_FIELDS})
    return examples


def single_term_likely_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [
        {field: row[field] for field in SINGLE_TERM_LIKELY_FIELDS}
        for row in sorted(
            rows,
            key=lambda row: (
                row["organism"],
                row["gene"],
                row["term_family"],
                row["role"],
                row["term_label"],
                row["evidence_type"],
                row["original_reference_id"],
            ),
        )
        if row["action"] != "NEW"
        and row["value_loss_bucket"] == "likely_downstream_present"
        and row["likely_downstream_bp_count"] == "1"
    ]


def md_escape(value: object) -> str:
    return str(value).replace("|", "\\|")


def markdown_table(headers: list[str], rows: Iterable[Iterable[object]]) -> list[str]:
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(md_escape(cell) for cell in row) + " |")
    return lines


def bucket_description(bucket: str) -> str:
    return {
        "explicit_downstream_replacement": (
            "the target row already has a proposed outside-branch replacement"
        ),
        "likely_downstream_present": (
            "a kept non-target BP/core process on the same gene matches the "
            "target family's expected downstream area"
        ),
        "new_target_proposal": "new target-branch proposal, not a current GOA row",
        "no_other_bp": "no kept or proposed non-target BP was found on the same review",
        "not_retained": "`MARK_AS_OVER_ANNOTATED` or `REMOVE` in the local review",
        "only_other_bp": (
            "non-target BP exists, but only outside the expected downstream "
            "areas and without a role MF row"
        ),
        "opposite_sign_downstream_present": (
            "after no sign-compatible match is found, a same-gene BP matches "
            "the expected downstream area with the opposite sign"
        ),
        "role_mf_but_no_likely_downstream_bp": (
            "after higher-priority buckets and no-other-BP rows, a role MF is "
            "present but no likely downstream BP is"
        ),
        "superseded_too_general": (
            "`TOO_GENERAL` in the local review, meaning a more-specific BP "
            "row already supersedes this target row"
        ),
        "target_branch_refinement": (
            "after no outside replacement or likely downstream BP is found, "
            "`MODIFY` only to a different target-branch term"
        ),
        "undecided": "`UNDECIDED` in the local review",
    }[bucket]


def format_categories(categories: Iterable[str]) -> str:
    return "; ".join(PROCESS_CATEGORY_LABELS[category] for category in categories)


def yn(value: str) -> str:
    return "yes" if value == "true" else "no"


def covering_evidence_table_rows(
    rows: list[dict[str, str]], covering_buckets: list[str]
) -> list[list[object]]:
    target_buckets = ordered_evidence_buckets(row["evidence_bucket"] for row in rows)
    counts = Counter(
        (
            row["evidence_bucket"],
            row["strongest_likely_downstream_evidence_bucket"],
        )
        for row in rows
    )
    return [
        [target_bucket]
        + [
            counts[(target_bucket, covering_bucket)]
            for covering_bucket in covering_buckets
        ]
        for target_bucket in target_buckets
        if any(counts[(target_bucket, bucket)] for bucket in covering_buckets)
    ]


def covering_evidence_columns(rows: list[dict[str, str]]) -> list[str]:
    return ordered_evidence_buckets(
        row["strongest_likely_downstream_evidence_bucket"]
        for row in rows
        if row["strongest_likely_downstream_evidence_bucket"]
    )


def distinct_coverage_bucket(row: dict[str, str]) -> str:
    count = int(row["likely_downstream_bp_count"])
    if count == 1:
        return "1"
    if count <= 3:
        return "2-3"
    return "4+"


def distinct_coverage_table_rows(rows: list[dict[str, str]]) -> list[list[object]]:
    counts = Counter(distinct_coverage_bucket(row) for row in rows)
    return [
        [bucket, counts[bucket], share(counts[bucket], len(rows))]
        for bucket in ("1", "2-3", "4+")
        if counts[bucket]
    ]


def role_mf_distinct_coverage_table_rows(
    rows: list[dict[str, str]],
) -> list[list[object]]:
    buckets = ("1", "2-3", "4+")
    counts = Counter(
        (row["has_role_mf"], distinct_coverage_bucket(row)) for row in rows
    )
    return [
        [label]
        + [counts[(has_role_mf, bucket)] for bucket in buckets]
        + [sum(counts[(has_role_mf, bucket)] for bucket in buckets)]
        for has_role_mf, label in (("true", "yes"), ("false", "no"))
        if any(counts[(has_role_mf, bucket)] for bucket in buckets)
    ]


def likely_action_table_rows(rows: list[dict[str, str]]) -> list[list[object]]:
    def action_bucket(row: dict[str, str]) -> str:
        if row["action"] == "MODIFY":
            return "in-branch MODIFY"
        return row["action"]

    order = ["ACCEPT", "KEEP_AS_NON_CORE", "in-branch MODIFY"]
    counts = Counter(action_bucket(row) for row in rows)
    return [
        [action, counts[action], share(counts[action], len(rows))]
        for action in order
        if counts[action]
    ]


def likely_source_table_rows(rows: list[dict[str, str]]) -> list[list[object]]:
    counts = Counter(
        (
            "includes retained existing BP annotation"
            if "reviewed_annotation" in row["likely_downstream_sources"].split("|")
            else "proposed replacement or core function only"
        )
        for row in rows
    )
    order = [
        "includes retained existing BP annotation",
        "proposed replacement or core function only",
    ]
    return [
        [source, counts[source], share(counts[source], len(rows))]
        for source in order
        if counts[source]
    ]


def family_mapping_rows(rows: list[dict[str, str]]) -> list[list[object]]:
    family_index = {family: index for index, family in enumerate(FAMILY_ORDER)}
    labels_by_family_category: dict[tuple[str, str], Counter[str]] = defaultdict(
        Counter
    )
    rows_by_family = Counter(row["term_family"] for row in rows)

    for row in rows:
        family = row["term_family"]
        for category in row["likely_downstream_categories"].split("|"):
            if not category:
                continue
            for label in row["likely_downstream_labels"].split("|"):
                if category in categorize_process(label):
                    labels_by_family_category[(family, category)][label] += 1

    table_rows: list[list[object]] = []
    for family in sorted(rows_by_family, key=lambda family: family_index[family]):
        observed = sorted(
            {
                category
                for row in rows
                if row["term_family"] == family
                for category in row["likely_downstream_categories"].split("|")
                if category
            },
            key=category_order,
        )
        examples = []
        for category in observed:
            labels = labels_by_family_category[(family, category)]
            if labels:
                examples.append(
                    f"{PROCESS_CATEGORY_LABELS[category]}: {labels.most_common(1)[0][0]}"
                )
        table_rows.append(
            [
                family,
                STATIC_MAPPING_BY_FAMILY[family],
                rows_by_family[family],
                f"{len(EXPECTED_CATEGORIES_BY_FAMILY[family])}/"
                f"{len(PROCESS_CATEGORY_LABELS)}",
                format_categories(observed) if observed else "",
                "; ".join(examples[:3]),
            ]
        )
    return table_rows


def unexercised_family_sentence(rows: list[dict[str, str]]) -> str:
    observed = {row["term_family"] for row in rows}
    unexercised = [
        family
        for family in FAMILY_ORDER
        if family != "outside_target" and family not in observed
    ]
    if not unexercised:
        return ""
    return (
        "No local reviewed target rows exercise the "
        + ", ".join(unexercised)
        + " gates in this branch."
    )


def broad_gate_sentence(
    rows: list[dict[str, str]], likely: list[dict[str, str]]
) -> str:
    pieces = []
    for family in ("small_GTPase", "Ras"):
        family_rows = [row for row in rows if row["term_family"] == family]
        likely_rows = [row for row in likely if row["term_family"] == family]
        pieces.append(
            f"{family} {len(likely_rows)}/{len(family_rows)} "
            f"({len(EXPECTED_CATEGORIES_BY_FAMILY[family])}/"
            f"{len(PROCESS_CATEGORY_LABELS)} admitted categories)"
        )
    return (
        "The broadest gates contribute "
        + "; ".join(pieces)
        + ". The root `small_GTPase` gate is the union of every family gate, "
        "so it rejects generic BPs but does not discriminate among small-GTPase "
        "families."
    )


def high_value_group_rows(rows: list[dict[str, str]]) -> list[list[object]]:
    family_index = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_index = {role: index for index, role in enumerate(ROLE_ORDER)}
    bucket_index = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}
    evidence_index = {
        bucket: index for index, bucket in enumerate(COVERING_EVIDENCE_ORDER)
    }
    counts = Counter(
        (
            row["term_family"],
            row["role"],
            row["value_loss_bucket"],
            row["evidence_bucket"],
        )
        for row in rows
    )
    return [
        [family, role, bucket, evidence, count]
        for (family, role, bucket, evidence), count in sorted(
            counts.items(),
            key=lambda item: (
                -item[1],
                family_index.get(item[0][0], 999),
                role_index.get(item[0][1], 999),
                bucket_index.get(item[0][2], 999),
                evidence_index.get(item[0][3], 999),
            ),
        )[:HIGH_VALUE_TABLE_ROWS]
    ]


def evidence_count_rows(rows: list[dict[str, str]]) -> list[list[object]]:
    counts = Counter(row["evidence_bucket"] for row in rows)
    return [
        [bucket, counts[bucket], share(counts[bucket], len(rows))]
        for bucket in ordered_evidence_buckets(counts)
    ]


def write_summary(rows: list[dict[str, str]]) -> None:
    existing = [row for row in rows if row["action"] != "NEW"]
    retained = [
        row
        for row in existing
        if row["action"] not in NON_RETAINED_ACTIONS | {"TOO_GENERAL", "UNDECIDED"}
    ]
    explicit = [
        row
        for row in existing
        if row["value_loss_bucket"] == "explicit_downstream_replacement"
    ]
    likely = [
        row
        for row in existing
        if row["value_loss_bucket"] == "likely_downstream_present"
    ]
    target_only = [
        row for row in existing if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
    ]
    no_non_target_bp = [
        row for row in retained if int(row["kept_non_target_bp_count"]) == 0
    ]
    coarse_context_only = [
        row
        for row in retained
        if int(row["coarse_context_bp_count"])
        and int(row["likely_downstream_bp_count"]) == 0
    ]
    single_likely = single_term_likely_rows(rows)

    bucket_rows = ordered_bucket_rows(existing)
    family_rows = family_mapping_rows(existing)

    lines = [
        "# Same-Gene Value-Loss Triage",
        "",
        "Generated by `value_loss.py` from local reviewed GO:0007264-branch "
        "rows. The downstream-process categories are label heuristics used "
        "for triage; a matching process on the same gene is evidence that "
        "the target row may be redundant, not proof that it is. Conversely, "
        "absence of a category match is a lead to inspect, not proof that the "
        "target row is unique.",
        "",
        "## Snapshot",
        "",
        f"- existing target rows triaged: {len(existing)}",
        f"- retained target rows: {len(retained)}",
        f"- rows with explicit outside-branch replacements: {len(explicit)}",
        f"- rows with a likely downstream BP already on the same gene: {len(likely)}",
        f"- retained rows still carrying likely unique target-branch BP information: {len(target_only)}",
        f"- retained rows with no kept/proposed non-target BP on the same reviewed gene: "
        f"{len(no_non_target_bp)}",
        "",
        broad_gate_sentence(existing, likely),
        "",
        "`*_bp_source_count` columns count distinct source tuples from reviewed "
        "annotations, `NEW` proposals, `MODIFY` replacements, and "
        "`core_functions`. "
        "`*_bp_count` columns deduplicate those sources by GO term ID. "
        "`kept_non_target_bp_count` is not directly comparable to "
        "`has_non_target_bp` from `local_review_actions.tsv`, which was "
        "calculated from raw cached GOA before local review actions and "
        "`MODIFY` replacements were applied.",
        "",
        "Non-target `NEW` proposals are written to `local_same_gene_bp_terms.tsv` "
        "for auditability but excluded from likely downstream and coarse-context "
        "matching. A `core_function` process is excluded too when it has the "
        "same GO ID as a `NEW` proposal on the same gene, because that process "
        "is a local proposal rather than existing BP coverage.",
        "",
        "Ras receptor-pathway terms, generic cell proliferation/fate terms, "
        "and migration/motility/axon-guidance labels on Ras-like target rows "
        "are written to `coarse_context_*`, but they are not counted as likely "
        "downstream coverage: receptor pathways contain the Ras activation "
        "step, while proliferation/differentiation/fate and cell-behavior "
        "labels are coarser outcomes.",
        "",
        "## Value-Loss Buckets",
        "",
    ]
    lines += markdown_table(
        ["Bucket", "Rows", "Share", "Meaning"],
        [
            [
                row["value_loss_bucket"],
                row["count"],
                row["share"],
                bucket_description(row["value_loss_bucket"]),
            ]
            for row in bucket_rows
        ],
    )

    lines += [
        "",
        "`NEW`, non-retained, `UNDECIDED`, and `TOO_GENERAL` actions leave the "
        "cascade first. Remaining retained rows are assigned to the first "
        "matching evidence bucket in this order: outside-branch replacement, "
        "sign-compatible likely downstream BP, opposite-sign downstream BP, "
        "target-branch `MODIFY`, no other BP, role-MF-only, then only other BP.",
    ]

    covering_columns = covering_evidence_columns(likely)
    if covering_columns:
        covering_rows = covering_evidence_table_rows(likely, covering_columns)
        lines += [
            "",
            "## Likely Downstream Coverage by Evidence",
            "",
            "The `likely_downstream_present` bucket uses same-gene coverage only; "
            "it does not require the covering downstream row to have the same "
            "evidence strength or to be a core-function row. This table splits "
            "those rows by target-row evidence bucket and the strongest covering "
            "evidence on the same gene. The evidence order is experimental, "
            "IBA, other, IEA, then core function; `other` is a residual bucket "
            "for non-experimental, non-IBA, non-IEA evidence such as ISO, ISS, "
            "IC, TAS, and NAS.",
            "",
        ]
        lines += markdown_table(
            ["Target evidence"] + covering_columns,
            covering_rows,
        )

    distinct_coverage_rows = distinct_coverage_table_rows(likely)
    if distinct_coverage_rows:
        lines += [
            "",
            "## Likely Downstream Coverage by Distinct Terms",
            "",
            "This table deduplicates the covering same-gene sources by GO term "
            "ID, separating rows that rest on a single distinct downstream term "
            "from rows with two or more distinct candidate replacements.",
            "",
        ]
        lines += markdown_table(
            ["Distinct likely downstream terms", "Rows", "Share"],
            distinct_coverage_rows,
        )
        role_mf_distinct_coverage_rows = role_mf_distinct_coverage_table_rows(likely)
        lines += [
            "",
            "Split by whether the target gene already carries a GTPase role MF:",
            "",
        ]
        lines += markdown_table(
            ["Role MF present", "1 term", "2-3 terms", "4+ terms", "Total"],
            role_mf_distinct_coverage_rows,
        )

    if single_likely:
        lines += [
            "",
            "## Single-Term Likely Downstream Matches",
            "",
            "These rows have exactly one distinct likely downstream same-gene "
            "BP term. They are the `likely_downstream_present` stratum most "
            "sensitive to an incidental category match, so each row is "
            "listed explicitly for audit.",
            "",
        ]
        lines += markdown_table(
            [
                "Organism",
                "Gene",
                "Family",
                "Role",
                "Role MF",
                "Target term",
                "Target evidence",
                "Target reference",
                "Downstream term",
                "Covering sources",
                "Coarse context terms",
            ],
            [
                [
                    row["organism"],
                    row["gene"],
                    row["term_family"],
                    row["role"],
                    yn(row["has_role_mf"]),
                    row["term_label"],
                    row["evidence_type"],
                    row["original_reference_id"],
                    row["likely_downstream_labels"],
                    row["likely_downstream_sources"],
                    row["coarse_context_labels"],
                ]
                for row in single_likely
            ],
        )

    likely_action_rows = likely_action_table_rows(likely)
    if likely_action_rows:
        lines += [
            "",
            "## Likely Downstream Rows by Target Action",
            "",
            "`target_branch_refinement` contains only in-branch `MODIFY` rows "
            "that lack a higher-priority same-gene match. This table shows "
            "the action composition of rows already assigned to "
            "`likely_downstream_present`.",
            "",
        ]
        lines += markdown_table(
            ["Target action", "Rows", "Share"],
            likely_action_rows,
        )

    likely_source_rows = likely_source_table_rows(likely)
    if likely_source_rows:
        lines += [
            "",
            "## Likely Downstream Rows by Covering Source",
            "",
            "`reviewed_annotation` sources are retained existing GOA rows; "
            "`modify_replacement` and `core_function` sources are local "
            "review statements rather than current GOA annotations. "
            "`new_proposal` sources are audit-only and are excluded from this "
            "coverage bucket.",
            "",
        ]
        lines += markdown_table(
            ["Covering source stratum", "Rows", "Share"],
            likely_source_rows,
        )

    if coarse_context_only:
        lines += [
            "",
            "## Coarse Ras Context Without Mechanistic Coverage",
            "",
            "These retained rows have same-gene receptor-pathway, generic "
            "proliferation/fate, or Ras-side migration/motility/axon-guidance "
            "BPs, but no sign-compatible downstream BP. "
            "The coarse terms are useful review context, not replacements for "
            "a target-branch Ras activation step.",
            "",
        ]
        lines += markdown_table(
            [
                "Organism",
                "Gene",
                "Family",
                "Role",
                "Target term",
                "Target evidence",
                "Target reference",
                "Bucket",
                "Coarse context terms",
            ],
            [
                [
                    row["organism"],
                    row["gene"],
                    row["term_family"],
                    row["role"],
                    row["term_label"],
                    row["evidence_type"],
                    row["original_reference_id"],
                    row["value_loss_bucket"],
                    row["coarse_context_labels"],
                ]
                for row in sorted(
                    coarse_context_only,
                    key=lambda row: (
                        row["organism"],
                        row["gene"],
                        row["term_family"],
                        row["role"],
                        row["term_label"],
                    ),
                )
            ],
        )

    lines += [
        "",
        "## Candidate Family Mappings",
        "",
    ]
    lines += markdown_table(
        [
            "Family",
            "Candidate replacement area",
            "Rows",
            "Admitted categories",
            "Observed local categories",
            "Observed examples",
        ],
        family_rows,
    )
    unexercised_sentence = unexercised_family_sentence(existing)
    if unexercised_sentence:
        lines += ["", unexercised_sentence]

    high_value = [
        row for row in rows if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
    ]
    high_value_evidence_rows = evidence_count_rows(high_value)
    high_value_rows = high_value_group_rows(high_value)
    high_value_role_mf = Counter(row["has_role_mf"] for row in high_value)
    lines += [
        "",
        "## Rows Most Likely To Lose Information",
        "",
    ]
    lines += markdown_table(
        ["Target evidence", "Rows", "Share"],
        high_value_evidence_rows,
    )
    lines += ["", "Grouped by family, role, bucket, and target-row evidence:", ""]
    lines += markdown_table(
        ["Family", "Role", "Bucket", "Target evidence", "Rows"],
        high_value_rows,
    )
    high_value_shown = sum(row[4] for row in high_value_rows)

    lines += [
        "",
        f"The grouped table is capped at the top {HIGH_VALUE_TABLE_ROWS} "
        f"family/role/bucket groups, covering {high_value_shown} of "
        f"{len(high_value)} rows in these buckets. "
        f"`local_value_loss_examples.tsv` is capped at "
        f"{EXAMPLES_PER_BUCKET} deduplicated examples per bucket.",
        "",
        "The highest-value buckets are retained rows that reach "
        "`opposite_sign_downstream_present`, `target_branch_refinement`, "
        "`no_other_bp`, `role_mf_but_no_likely_downstream_bp`, or "
        "`only_other_bp` after the higher-priority outside-replacement and "
        "sign-compatible likely-downstream checks fail. Removing the "
        f"{high_value_role_mf['true']} rows that already have a same-gene "
        "role MF without a downstream mapping would turn a process-level "
        "switch statement into only a molecular-function statement; removing "
        f"the other {high_value_role_mf['false']} rows would lose the local "
        "GTPase-switch statement entirely.",
        "",
        "Role groupings inherit the provisional calls from the local inventory "
        "pass; they are useful for prioritizing examples but should be audited "
        "before treating any single row as a policy exemplar.",
        "",
        "`opposite_sign_downstream_present` is a triage flag rather than proof "
        "that the target and candidate downstream rows contradict each other: "
        "opposite signs only oppose each other when they regulate the same "
        "process. Same-gene matches with a different sign are kept out of "
        "the sign-compatible likely-downstream bucket so a curator can inspect "
        "them explicitly.",
    ]
    no_other_bp_rows = [
        row for row in retained if row["value_loss_bucket"] == "no_other_bp"
    ]
    target_branch_without_non_target = len(no_non_target_bp) - len(no_other_bp_rows)
    if target_branch_without_non_target:
        lines += [
            "",
            f"{target_branch_without_non_target} of the {len(no_non_target_bp)} "
            "retained rows with no kept/proposed non-target BP are `MODIFY` "
            "rows with a target-branch replacement, so they fall under "
            "`target_branch_refinement` rather than `no_other_bp`.",
        ]

    (OUT / "local_value_loss_analysis.md").write_text("\n".join(lines) + "\n")


def write_summary_json(rows: list[dict[str, str]]) -> None:
    existing = [row for row in rows if row["action"] != "NEW"]
    summary = {
        "reviewed_target_rows": len(rows),
        "existing_target_rows": len(existing),
        "value_loss_buckets_existing": dict(
            Counter(row["value_loss_bucket"] for row in existing).most_common()
        ),
        "value_loss_buckets_all": dict(
            Counter(row["value_loss_bucket"] for row in rows).most_common()
        ),
        "existing_rows_by_family_role_bucket": {
            "|".join(key): count
            for key, count in Counter(
                (
                    row["term_family"],
                    row["role"],
                    row["value_loss_bucket"],
                )
                for row in existing
            ).most_common()
        },
    }
    (OUT / "local_value_loss_analysis.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))


def main() -> None:
    target_terms = {
        row["term_id"]: row["term_label"] for row in read_tsv(OUT / "target_terms.tsv")
    }
    assert_family_map_matches_target_terms(target_terms)
    assert_value_loss_family_maps_complete()

    reviewed_rows = read_tsv(OUT / "local_reviewed_target_rows.tsv")
    inventory_rows = read_tsv(OUT / "local_review_actions.tsv")
    rows_with_flags = merge_role_mf_flags(reviewed_rows, inventory_rows)

    value_rows, process_rows = collect_value_loss_rows(target_terms, rows_with_flags)
    write_tsv(
        OUT / "local_value_loss_rows.tsv",
        value_rows,
        VALUE_LOSS_ROW_FIELDS,
    )
    write_tsv(
        OUT / "local_same_gene_bp_terms.tsv",
        process_rows,
        PROCESS_TERM_FIELDS,
    )
    write_tsv(
        OUT / "local_value_loss_counts_by_bucket.tsv",
        ordered_bucket_rows([row for row in value_rows if row["action"] != "NEW"]),
        BUCKET_COUNT_FIELDS,
    )
    write_tsv(
        OUT / "local_value_loss_counts_by_family_role_bucket.tsv",
        family_role_bucket_rows([row for row in value_rows if row["action"] != "NEW"]),
        FAMILY_ROLE_BUCKET_FIELDS,
    )
    write_tsv(
        OUT / "local_value_loss_examples.tsv",
        example_rows(value_rows),
        EXAMPLE_FIELDS,
    )
    write_tsv(
        OUT / "local_value_loss_single_term_likely.tsv",
        single_term_likely_rows(value_rows),
        SINGLE_TERM_LIKELY_FIELDS,
    )
    write_summary(value_rows)
    write_summary_json(value_rows)


if __name__ == "__main__":
    main()
