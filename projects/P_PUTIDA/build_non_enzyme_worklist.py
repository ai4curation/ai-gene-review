#!/usr/bin/env python3
"""Build the unreviewed non-enzyme, non-TF PSEPK worklist."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO


DEFAULT_PROJECT_DIR = Path("projects/P_PUTIDA")
DEFAULT_GENES_DIR = Path("genes/PSEPK")

ENZYME_NAME_RE = re.compile(
    r"\b("
    r"acyltransferase|aminotransferase|deacetylase|deaminase|decarboxylase|"
    r"dehydratase|dehydrogenase|dioxygenase|epimerase|glycosyltransferase|"
    r"hydrolase|isomerase|kinase|ligase|lyase|methyltransferase|monooxygenase|"
    r"mutase|nuclease|oxidase|oxidoreductase|oxygenase|peptidase|phosphatase|"
    r"protease|racemase|reductase|synthase|synthetase|transferase"
    r")\b",
    re.IGNORECASE,
)
CATALYTIC_FUNCTION_RE = re.compile(r"\bcataly[sz]es\b", re.IGNORECASE)


@dataclass(frozen=True)
class WorklistGroup:
    group_id: str
    label: str
    proposed_order: int
    patterns: tuple[re.Pattern[str], ...]

    def matches(self, row: dict[str, str], metadata: dict[str, str]) -> bool:
        text = searchable_text(row, metadata)
        return any(pattern.search(text) for pattern in self.patterns)


def compile_patterns(*patterns: str) -> tuple[re.Pattern[str], ...]:
    return tuple(re.compile(pattern, re.IGNORECASE) for pattern in patterns)


GROUPS: tuple[WorklistGroup, ...] = (
    WorklistGroup(
        "chemoreceptors_chemotaxis",
        "Chemoreceptors and chemotaxis",
        20,
        compile_patterns(
            r"\bchemotaxis\b",
            r"\bchemoreceptor\b",
            r"\bmethyl-accepting chemotaxis\b",
            r"\bchemotactic-signal transducer\b",
        ),
    ),
    WorklistGroup(
        "flagellum",
        "Flagellum assembly and motility",
        30,
        compile_patterns(r"\bflagell", r"\bbasal body\b", r"\bhook protein\b"),
    ),
    WorklistGroup(
        "pili",
        "Pili, fimbriae, and twitching motility",
        40,
        compile_patterns(r"\bpilus\b", r"\bpili\b", r"\bfimbria", r"\btwitching\b"),
    ),
    WorklistGroup(
        "secretion_systems",
        "Protein secretion systems",
        50,
        compile_patterns(
            r"\bsecretion\b",
            r"\bsecretin\b",
            r"\btype [ivx]+ secretion\b",
            r"\bt[2346]ss\b",
            r"\btwin-arginine\b",
            r"\bSec[ABCDEFGY]\b",
            r"\bTat[ABC]\b",
            r"\bVgrG\b",
            r"\bHcp\b",
        ),
    ),
    WorklistGroup(
        "abc_transporters",
        "ABC transporters and solute-binding proteins",
        10,
        compile_patterns(
            r"\bABC\b",
            r"\bATP-binding cassette\b",
            r"\bsubstrate-binding\b",
            r"\bsolute-binding\b",
            r"\bperiplasmic binding protein\b",
        ),
    ),
    WorklistGroup(
        "mfs_transporters",
        "MFS transporters",
        11,
        compile_patterns(r"\bMFS\b", r"\bmajor facilitator\b"),
    ),
    WorklistGroup(
        "tonb_outer_membrane",
        "TonB-dependent receptors and outer-membrane porins",
        12,
        compile_patterns(
            r"\bTonB\b",
            r"\bouter membrane receptor\b",
            r"\bporin\b",
            r"\bOpr[A-Z0-9]*\b",
        ),
    ),
    WorklistGroup(
        "other_transporters",
        "Other transporters and membrane carriers",
        13,
        compile_patterns(
            r"\bantiporter\b",
            r"\bchannel\b",
            r"\befflux\b",
            r"\bexporter\b",
            r"\bimporter\b",
            r"\bpermease\b",
            r"\bsymporter\b",
            r"\btranslocase\b",
            r"\btransport",
        ),
    ),
    WorklistGroup(
        "outer_membrane_envelope",
        "Outer-membrane and envelope proteins",
        60,
        compile_patterns(
            r"\bcell envelope\b",
            r"\bcell wall\b",
            r"\blipoprotein\b",
            r"\blipopolysaccharide\b",
            r"\bouter membrane\b",
            r"\bpeptidoglycan\b",
        ),
    ),
    WorklistGroup(
        "ribosome_translation",
        "Ribosome and translation factors",
        70,
        compile_patterns(
            r"\bribosom",
            r"\btranslation\b",
            r"\belongation factor\b",
            r"\binitiation factor\b",
            r"\brelease factor\b",
        ),
    ),
    WorklistGroup(
        "chaperones",
        "Chaperones and protein-folding factors",
        80,
        compile_patterns(
            r"\bchaperon",
            r"\bco-chaperone\b",
            r"\bfoldase\b",
            r"\bheat shock\b",
            r"\btrigger factor\b",
        ),
    ),
    WorklistGroup(
        "toxin_antitoxin",
        "Toxin-antitoxin systems",
        90,
        compile_patterns(r"\btoxin\b", r"\bantitoxin\b", r"\baddiction module\b"),
    ),
    WorklistGroup(
        "mobile_phage",
        "Phage and mobile-element proteins",
        100,
        compile_patterns(
            r"\bintegrase\b",
            r"\bphage\b",
            r"\bprophage\b",
            r"\btranspos",
            r"\bTniQ\b",
        ),
    ),
    WorklistGroup(
        "binding_and_structural",
        "Binding and structural proteins",
        110,
        compile_patterns(
            r"\bbinding\b",
            r"\bscaffold\b",
            r"\bstructural\b",
            r"\bnucleoid\b",
        ),
    ),
    WorklistGroup(
        "duf_unknown",
        "DUF and unknown-function proteins",
        900,
        compile_patterns(
            r"\bDUF\d+\b",
            r"\bUPF\d+\b",
            r"\bhypothetical\b",
            r"\buncharacteri[sz]ed\b",
            r"\bunknown function\b",
            r"\bfunction_unknown\b",
            r"\bdomain_family_orphan\b",
        ),
    ),
    WorklistGroup(
        "other_named",
        "Other named non-enzyme proteins",
        800,
        compile_patterns(r"."),
    ),
)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def searchable_text(row: dict[str, str], metadata: dict[str, str]) -> str:
    return " ".join(
        [
            row.get("primary_gene", ""),
            row.get("ordered_locus", ""),
            row.get("protein_name", ""),
            row.get("keywords", ""),
            row.get("primary_bucket_id", ""),
            row.get("primary_bucket_label", ""),
            row.get("primary_module_area", ""),
            metadata.get("Function [CC]", ""),
        ]
    )


def load_metadata(project_dir: Path) -> dict[str, dict[str, str]]:
    metadata = read_tsv(project_dir / "data" / "psepk_uniprot_metadata.tsv")
    return {row["Entry"]: row for row in metadata}


def load_tf_accessions(project_dir: Path) -> set[str]:
    rows = read_tsv(project_dir / "tf_census" / "data" / "candidates.tsv")
    return {row["accession"] for row in rows if row.get("accession")}


def reviewed_identifiers(genes_dir: Path) -> tuple[set[str], set[str]]:
    review_names: set[str] = set()
    accessions: set[str] = set()
    for review_path in sorted(genes_dir.glob("*/*-ai-review.yaml")):
        review_names.add(review_path.parent.name)
        for line in review_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("id:"):
                accessions.add(line.split(":", 1)[1].strip().strip("'\""))
                break
    return review_names, accessions


def is_enzyme(row: dict[str, str], metadata: dict[str, str]) -> bool:
    if row.get("ec_numbers", "").strip():
        return True
    if CATALYTIC_FUNCTION_RE.search(metadata.get("Function [CC]", "")):
        return True
    return bool(ENZYME_NAME_RE.search(row.get("protein_name", "")))


def assign_group(row: dict[str, str], metadata: dict[str, str]) -> WorklistGroup:
    for group in GROUPS:
        if group.matches(row, metadata):
            return group
    msg = f"{row.get('suggested_review_name', '')} did not match any worklist group"
    raise ValueError(msg)


def build_worklist(
    project_dir: Path = DEFAULT_PROJECT_DIR,
    genes_dir: Path = DEFAULT_GENES_DIR,
) -> list[dict[str, str]]:
    partition = read_tsv(project_dir / "data" / "psepk_pathway_partition.tsv")
    metadata_by_accession = load_metadata(project_dir)
    tf_accessions = load_tf_accessions(project_dir)
    reviewed_names, reviewed_accessions = reviewed_identifiers(genes_dir)

    rows: list[dict[str, str]] = []
    for row in partition:
        accession = row.get("uniprot_accession", "")
        review_name = row.get("suggested_review_name", "")
        metadata = metadata_by_accession.get(accession, {})
        if accession in tf_accessions:
            continue
        if review_name in reviewed_names or accession in reviewed_accessions:
            continue
        if is_enzyme(row, metadata):
            continue

        group = assign_group(row, metadata)
        rows.append(
            {
                "proposed_order": str(group.proposed_order),
                "group_id": group.group_id,
                "group_label": group.label,
                "suggested_review_name": review_name,
                "uniprot_accession": accession,
                "ordered_locus": row.get("ordered_locus", ""),
                "primary_gene": row.get("primary_gene", ""),
                "protein_name": row.get("protein_name", ""),
                "primary_bucket_id": row.get("primary_bucket_id", ""),
                "primary_bucket_label": row.get("primary_bucket_label", ""),
                "primary_module_area": row.get("primary_module_area", ""),
            }
        )

    rows.sort(
        key=lambda row: (
            int(row["proposed_order"]),
            row["ordered_locus"],
            row["suggested_review_name"].casefold(),
            row["uniprot_accession"],
        )
    )
    return rows


def write_tsv(rows: list[dict[str, str]], handle: TextIO) -> None:
    fieldnames = [
        "proposed_order",
        "group_id",
        "group_label",
        "suggested_review_name",
        "uniprot_accession",
        "ordered_locus",
        "primary_gene",
        "protein_name",
        "primary_bucket_id",
        "primary_bucket_label",
        "primary_module_area",
    ]
    writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)


def write_summary(rows: list[dict[str, str]], handle: TextIO) -> None:
    counts = Counter(row["group_id"] for row in rows)
    for group in sorted(GROUPS, key=lambda candidate: candidate.proposed_order):
        count = counts.get(group.group_id, 0)
        if count:
            handle.write(f"{group.proposed_order}\t{group.group_id}\t{count}\t{group.label}\n")


def write_markdown(rows: list[dict[str, str]], handle: TextIO) -> None:
    counts = Counter(row["group_id"] for row in rows)
    total = sum(counts.values())
    handle.write("| Order | Group | Proteins |\n")
    handle.write("|---:|---|---:|\n")
    for group in sorted(GROUPS, key=lambda candidate: candidate.proposed_order):
        count = counts.get(group.group_id, 0)
        if count:
            handle.write(f"| {group.proposed_order} | {group.label} | {count} |\n")
    handle.write(f"|  | **Total** | **{total}** |\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Build the unreviewed PSEPK worklist after excluding EC/catalytic "
            "proteins, TF-census proteins, and existing genes/PSEPK reviews."
        )
    )
    parser.add_argument("--project-dir", type=Path, default=DEFAULT_PROJECT_DIR)
    parser.add_argument("--genes-dir", type=Path, default=DEFAULT_GENES_DIR)
    parser.add_argument(
        "--format",
        choices=["tsv", "summary", "markdown"],
        default="tsv",
        help="Output the full worklist, a tabular count summary, or a Markdown table.",
    )
    args = parser.parse_args()

    rows = build_worklist(args.project_dir, args.genes_dir)
    if args.format == "summary":
        write_summary(rows, sys.stdout)
    elif args.format == "markdown":
        write_markdown(rows, sys.stdout)
    else:
        write_tsv(rows, sys.stdout)


if __name__ == "__main__":
    main()
