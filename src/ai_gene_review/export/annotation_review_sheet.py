"""Export proposed annotation actions as GO "annotation review" ticket sheets.

GO's annotation-review tickets (the ``annotation review`` label on the
go-annotation tracker) attach a Google Sheet copied from the template
"Review Annotations template Ticket - Review annotations to GOID". Each row is
one existing GO annotation; the requester fills in the first column and the
contributing group answers in the next two. This module turns the actions in
AI Gene Review YAML files into rows of that sheet, so proposals can be sent to
the groups that made the annotations.

The first 17 columns are the template's, in its order and with its field
conventions (read from filled-in ticket sheets): ``bioentity`` and
``bioentity_isoform`` are CURIEs (``bioentity_isoform`` repeats ``bioentity``
when the annotation is not isoform-specific), ``reference`` is ``PMID:``/
``GO_REF:``, ``evidence_type`` is the GO evidence code, ``date`` is
``YYYYMMDD``, ``panther_family`` is ``PANTHER:PTHRnnnnn`` and ``taxon`` is
``NCBITaxon:nnnn``. Extra ``aigr_*`` columns follow for the reviewer's
rationale.

Where each field comes from:

* From the review YAML: ``bioentity`` (UniProt id), ``bioentity_label``,
  ``reference``, ``annotation_class(_label)``, ``evidence_type``,
  ``bioentity_isoform``, ``annotation_extension_class`` and ``taxon``.
* From the gene's local ``GENE-goa.tsv`` (no network lookup): ``assigned_by``,
  ``date``, ``qualifier`` and ``evidence_with``; ``bioentity`` and
  ``qualifier`` prefer the GOA value when a row matches. One sheet row is
  written per matching GOA row, because an annotation review asks each group
  about its own row. When no GOA row matches, these fields stay empty and
  ``aigr_goa_match`` says so.
* From the gene's ``GENE-uniprot.txt``: ``panther_family`` (the family-level
  ``DR PANTHER`` line).

The library writes every action-selected row; the CLI additionally leaves out
bare ``GO:0005515`` protein binding unless asked (``--include-protein-binding``)
or a ``--term`` filter is given (which then decides, with ``--descendants``,
whether protein binding is in scope).

``NEW`` proposals are not existing rows, so they are written to a separate
``-new`` file with the same columns and ``Add ...`` as the suggested action.
"""

from __future__ import annotations

import csv
import glob
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from ai_gene_review.export.propagation_rows import read_goa_rows
from ai_gene_review.yaml_utils import safe_load

TEMPLATE_COLUMNS: list[str] = [
    "Suggested action (by annotation review requester)",
    "COMMENT (FIXED /OK) - by Contributor",
    "Git handle of respondent",
    "assigned_by",
    "bioentity",
    "bioentity_label",
    "reference",
    "qualifier",
    "annotation_class",
    "annotation_class_label",
    "evidence_type",
    "evidence_with",
    "bioentity_isoform",
    "panther_family",
    "date",
    "annotation_extension_class",
    "taxon",
]

EXTRA_COLUMNS: list[str] = [
    "aigr_action",
    "aigr_proposed_replacement_terms",
    "aigr_proposed_replacement_labels",
    "aigr_summary",
    "aigr_reason",
    "aigr_supporting_references",
    "aigr_source_defects",
    "aigr_goa_match",
    "aigr_review_file",
    "aigr_review_url",
]

COLUMNS: list[str] = TEMPLATE_COLUMNS + EXTRA_COLUMNS

DEFAULT_ACTIONS: tuple[str, ...] = ("REMOVE", "MODIFY", "MARK_AS_OVER_ANNOTATED")

# Bare protein binding rows are removed by a blanket policy, not gene-specific
# reasoning, and are most of the rows; the CLI leaves them out unless asked.
PROTEIN_BINDING = "GO:0005515"

# Delimited output format -> csv dialect.
DIALECTS: dict[str, str] = {"tsv": "excel-tab", "csv": "excel"}

# All output formats. xlsx keeps the template's dropdown, frozen header,
# filter and colours (see annotation_review_workbook).
FORMATS: tuple[str, ...] = ("tsv", "csv", "xlsx")

SITE_URL = "https://ai4curation.io/ai-gene-review"

# GAF-style relation names for the predicates used in review extensions.
EXTENSION_RELATIONS: dict[str, str] = {
    "BFO:0000050": "part_of",
    "BFO:0000051": "has_part",
    "BFO:0000066": "occurs_in",
    "RO:0000066": "occurs_in",
    "RO:0000057": "has_participant",
    "RO:0002213": "positively_regulates",
    "RO:0002211": "regulates",
    "RO:0002212": "negatively_regulates",
    "RO:0002231": "has_start_location",
    "RO:0002232": "has_end_location",
    "RO:0002233": "has_input",
    "RO:0002234": "has_output",
    "RO:0002411": "causally_upstream_of",
    "RO:0002490": "existence_overlaps",
    "RO:0002565": "results_in_movement_of",
    "RO:0002629": "directly_positively_regulates",
    "RO:0002630": "directly_negatively_regulates",
    "RO:0012003": "acts_on_population_of",
}


@dataclass
class SheetRows:
    """Rows for existing annotations, and for proposed NEW annotations."""

    existing: list[dict[str, str]] = field(default_factory=list)
    new: list[dict[str, str]] = field(default_factory=list)


def clean(value: Any) -> str:
    """Flatten a value to one line for a spreadsheet cell.

    >>> clean("a\\n  b\\tc ")
    'a b c'
    >>> clean(None)
    ''
    """
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def term_text(term: dict[str, Any]) -> str:
    """Render a term as ``ID label`` (or the label alone for an NTR).

    >>> term_text({"id": "GO:0006284", "label": "base-excision repair"})
    'GO:0006284 base-excision repair'
    >>> term_text({"id": "NTR", "label": "holdase activity"})
    'new term (requested): holdase activity'
    """
    tid = clean(term.get("id"))
    label = clean(term.get("label"))
    if tid.upper() == "NTR":
        return f"new term (requested): {label}"
    return f"{tid} {label}".strip()


def suggested_action(review: dict[str, Any]) -> str:
    """Phrase a review action the way annotation-review tickets do.

    >>> suggested_action({"action": "REMOVE", "summary": "Not supported."})
    'Remove. Not supported.'
    >>> suggested_action({"action": "MODIFY", "proposed_replacement_terms": [
    ...     {"id": "GO:0006284", "label": "base-excision repair"}]})
    'Replace by GO:0006284 base-excision repair'
    >>> suggested_action({"action": "MODIFY", "proposed_replacement_terms": [
    ...     {"id": "GO:1", "label": "a"}, {"id": "GO:2", "label": "b"}]})
    'Replace by GO:1 a or GO:2 b'
    >>> suggested_action({"action": "KEEP_AS_NON_CORE"})
    "OK as annotated; peripheral to the gene's main function"
    """
    action = review.get("action", "")
    replacements = review.get("proposed_replacement_terms") or []
    replace_text = " or ".join(term_text(t) for t in replacements)
    directive = {
        "REMOVE": "Remove",
        "MODIFY": f"Replace by {replace_text}" if replace_text else "Replace",
        "MARK_AS_OVER_ANNOTATED": (
            "Possible over-annotation; please consider whether a narrower term "
            "is right, or removal"
        ),
        "TOO_GENERAL": (
            f"Consider replacing by {replace_text}"
            if replace_text
            else "OK; a more specific term is already annotated"
        ),
        "UNDECIDED": "Please check",
        "ACCEPT": "OK",
        "KEEP_AS_NON_CORE": "OK as annotated; peripheral to the gene's main function",
        "NEW": "Add",
    }.get(action, action)
    summary = clean(review.get("summary"))
    return f"{directive}. {summary}" if summary else directive


def extension_text(extensions: Optional[list[dict[str, Any]]]) -> str:
    """Render review extensions in GAF column-16 style.

    >>> extension_text([{"predicate": "RO:0002233", "term": {"id": "UniProtKB:Q8N884"}},
    ...                 {"predicate": "BFO:0000066", "term": {"id": "CL:0000540"}}])
    'has_input(UniProtKB:Q8N884),occurs_in(CL:0000540)'
    >>> extension_text(None)
    ''
    """
    parts = []
    for ext in extensions or []:
        predicate = str(ext.get("predicate", ""))
        relation = EXTENSION_RELATIONS.get(predicate, predicate)
        parts.append(f"{relation}({ext.get('term', {}).get('id', '')})")
    return ",".join(parts)


def supporting_references(review: dict[str, Any]) -> str:
    """List the references a review row cites, in order and without repeats.

    >>> supporting_references({"supported_by": [{"reference_id": "PMID:1"},
    ...     {"reference_id": "PMID:2"}, {"reference_id": "PMID:1"}],
    ...     "additional_reference_ids": ["PMID:3"]})
    'PMID:1|PMID:2|PMID:3'
    """
    refs = [s.get("reference_id", "") for s in review.get("supported_by") or []]
    refs += list(review.get("additional_reference_ids") or [])
    return "|".join(dict.fromkeys(r for r in refs if r))


def source_defects_text(review: dict[str, Any]) -> str:
    """Summarize a row's source defects as ``TYPE->CHANGE (CONFIDENCE)``.

    >>> source_defects_text({"source_defects": [{"defect_type": "WRONG_TERM",
    ...     "requested_change": "DELETE_ROW", "confidence": "PROBABLE"}]})
    'WRONG_TERM->DELETE_ROW (PROBABLE)'
    """
    parts = []
    for d in review.get("source_defects") or []:
        text = f"{d.get('defect_type', '')}->{d.get('requested_change', '')}"
        if d.get("confidence"):
            text += f" ({d['confidence']})"
        parts.append(text)
    return "; ".join(parts)


def panther_family(uniprot_path: Path) -> str:
    """Return the family-level PANTHER id from a UniProt flat file, if any.

    >>> import tempfile
    >>> p = Path(tempfile.mkdtemp()) / "x-uniprot.txt"
    >>> _ = p.write_text("DR   PANTHER; PTHR21642:SF4; X; 1.\\nDR   PANTHER; PTHR21642; Y; 1.\\n")
    >>> panther_family(p)
    'PANTHER:PTHR21642'
    """
    if not uniprot_path.exists():
        return ""
    for line in uniprot_path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"DR   PANTHER; (PTHR\d+);", line)
        if match:
            return f"PANTHER:{match.group(1)}"
    return ""


def read_goa(goa_path: Path) -> list[dict[str, str]]:
    """Read a ``GENE-goa.tsv`` file, or return no rows when it is absent."""
    return read_goa_rows(goa_path) if goa_path.exists() else []


def _with_from_set(value: str) -> set[str]:
    return {x for x in re.split(r"[|,]", value or "") if x}


def match_goa_rows(
    annotation: dict[str, Any], goa_rows: list[dict[str, str]]
) -> list[dict[str, str]]:
    """Find the GOA rows a review entry stands for.

    Rows match on term, evidence code, reference, negation, isoform and (when
    the review records one) qualifier. The review stub merges rows that differ
    only in WITH/FROM, so all such rows are returned; when the entry lists
    ``supporting_entities``, rows whose WITH/FROM lies within that list are
    preferred.

    >>> goa = [
    ...   {"GENE PRODUCT ID": "P1", "QUALIFIER": "enables", "GO TERM": "GO:1",
    ...    "GO EVIDENCE CODE": "IPI", "REFERENCE": "PMID:9", "WITH/FROM": "UniProtKB:A"},
    ...   {"GENE PRODUCT ID": "P1", "QUALIFIER": "enables", "GO TERM": "GO:1",
    ...    "GO EVIDENCE CODE": "IPI", "REFERENCE": "PMID:9", "WITH/FROM": "UniProtKB:B"},
    ...   {"GENE PRODUCT ID": "P1", "QUALIFIER": "NOT|enables", "GO TERM": "GO:1",
    ...    "GO EVIDENCE CODE": "IPI", "REFERENCE": "PMID:9", "WITH/FROM": ""}]
    >>> ann = {"term": {"id": "GO:1"}, "evidence_type": "IPI",
    ...        "original_reference_id": "PMID:9", "qualifier": "enables"}
    >>> len(match_goa_rows(ann, goa))
    2
    >>> len(match_goa_rows({**ann, "supporting_entities": ["UniProtKB:B"]}, goa))
    1
    >>> [r["QUALIFIER"] for r in match_goa_rows({**ann, "negated": True}, goa)]
    ['NOT|enables']
    """
    term_id = annotation.get("term", {}).get("id")
    negated = bool(annotation.get("negated"))
    isoform = annotation.get("isoform")
    qualifier = annotation.get("qualifier")
    matches = []
    for row in goa_rows:
        row_qualifier = row.get("QUALIFIER", "")
        product = row.get("GENE PRODUCT ID", "")
        row_isoform = product if "-" in product else None
        if (
            row.get("GO TERM") == term_id
            and row.get("GO EVIDENCE CODE") == annotation.get("evidence_type")
            and row.get("REFERENCE") == annotation.get("original_reference_id")
            and ("NOT" in row_qualifier.split("|")) == negated
            and row_isoform == isoform
            and (not qualifier or row_qualifier.split("|")[-1] == qualifier)
        ):
            matches.append(row)
    entities = set(annotation.get("supporting_entities") or [])
    if entities and len(matches) > 1:
        narrowed = [
            r for r in matches if _with_from_set(r.get("WITH/FROM", "")) <= entities
        ]
        if narrowed:
            return narrowed
    return matches


def review_url(review_path: Path, genes_dir: Path) -> str:
    """Return the published review page URL for a review YAML file.

    Paths are compared resolved, so an absolute review path works with a
    relative ``genes_dir``; a review outside ``genes_dir`` is an error.

    >>> review_url(Path("genes/human/CCM2/CCM2-ai-review.yaml"), Path("genes"))
    'https://ai4curation.io/ai-gene-review/genes/human/CCM2/CCM2-ai-review.html'
    >>> review_url(Path("genes/human/CCM2/CCM2-ai-review.yaml").resolve(), Path("genes"))
    'https://ai4curation.io/ai-gene-review/genes/human/CCM2/CCM2-ai-review.html'
    """
    rel = review_path.resolve().relative_to(genes_dir.resolve()).with_suffix(".html")
    return f"{SITE_URL}/genes/{rel.as_posix()}"


def _qualifier_text(annotation: dict[str, Any]) -> str:
    qualifier = annotation.get("qualifier") or ""
    if annotation.get("negated"):
        return f"NOT|{qualifier}" if qualifier else "NOT"
    return qualifier


def rows_for_review(
    review_path: Path,
    genes_dir: Path,
    actions: Iterable[str] = DEFAULT_ACTIONS,
    term_filter: Optional[Callable[[str], bool]] = None,
    evidence: Optional[Iterable[str]] = None,
    exclude_evidence: Optional[Iterable[str]] = None,
    assigned_by: Optional[Iterable[str]] = None,
    taxa: Optional[Iterable[str]] = None,
) -> SheetRows:
    """Build sheet rows for one gene review YAML file."""
    data = safe_load(review_path.read_text(encoding="utf-8")) or {}
    action_set = set(actions)
    evidence_set = set(evidence or [])
    exclude_set = set(exclude_evidence or [])
    group_set = {g.lower() for g in assigned_by or []}
    taxon_id = (data.get("taxon") or {}).get("id", "")
    if taxa and taxon_id not in set(taxa):
        return SheetRows()

    gene_dir = review_path.parent
    symbol = data.get("gene_symbol", "")
    stem = review_path.name.removesuffix("-ai-review.yaml")
    goa_path = gene_dir / f"{stem}-goa.tsv"
    goa_rows = read_goa(goa_path)
    family = panther_family(gene_dir / f"{stem}-uniprot.txt")
    accession = data.get("id", "")
    bioentity = accession if ":" in accession else f"UniProtKB:{accession}"
    review_file = Path(os.path.relpath(review_path)).as_posix()
    url = review_url(review_path, genes_dir)

    result = SheetRows()
    for annotation in data.get("existing_annotations") or []:
        review = annotation.get("review") or {}
        action = review.get("action", "")
        term = annotation.get("term") or {}
        evidence_code = annotation.get("evidence_type", "")
        if action not in action_set:
            continue
        if term_filter and not term_filter(term.get("id", "")):
            continue
        if evidence_set and evidence_code not in evidence_set:
            continue
        if evidence_code in exclude_set:
            continue
        isoform = annotation.get("isoform")
        isoform_curie = f"UniProtKB:{isoform}" if isoform else bioentity
        replacements = review.get("proposed_replacement_terms") or []
        base = {
            "Suggested action (by annotation review requester)": suggested_action(
                review
            ),
            "assigned_by": "",
            "bioentity": bioentity,
            "bioentity_label": symbol,
            "reference": annotation.get("original_reference_id", ""),
            "qualifier": _qualifier_text(annotation),
            "annotation_class": term.get("id", ""),
            "annotation_class_label": term.get("label", ""),
            "evidence_type": evidence_code,
            "evidence_with": "|".join(annotation.get("supporting_entities") or []),
            "bioentity_isoform": isoform_curie,
            "panther_family": family,
            "date": "",
            "annotation_extension_class": extension_text(annotation.get("extensions")),
            "taxon": taxon_id,
            "aigr_action": action,
            "aigr_proposed_replacement_terms": "|".join(
                clean(t.get("id")) for t in replacements
            ),
            "aigr_proposed_replacement_labels": "|".join(
                clean(t.get("label")) for t in replacements
            ),
            "aigr_summary": review.get("summary", ""),
            "aigr_reason": review.get("reason", ""),
            "aigr_supporting_references": supporting_references(review),
            "aigr_source_defects": source_defects_text(review),
            "aigr_goa_match": "",
            "aigr_review_file": review_file,
            "aigr_review_url": url,
        }
        if action == "NEW":
            base["aigr_goa_match"] = "not applicable (proposed new annotation)"
            if not group_set:
                result.new.append(_finish(base))
            continue
        matches = match_goa_rows(annotation, goa_rows)
        if not matches:
            base["aigr_goa_match"] = (
                f"no matching row in {goa_path.name}"
                if goa_rows
                else f"{goa_path.name} missing or empty"
            )
            if not group_set:
                result.existing.append(_finish(base))
            continue
        for goa in matches:
            if group_set and goa.get("ASSIGNED BY", "").lower() not in group_set:
                continue
            product_db = goa.get("GENE PRODUCT DB", "")
            product_id = goa.get("GENE PRODUCT ID", "")
            row = dict(base)
            row["assigned_by"] = goa.get("ASSIGNED BY", "")
            row["bioentity"] = f"{product_db}:{product_id.split('-')[0]}"
            row["bioentity_isoform"] = f"{product_db}:{product_id}"
            row["qualifier"] = goa.get("QUALIFIER", "") or base["qualifier"]
            row["evidence_with"] = goa.get("WITH/FROM", "")
            row["date"] = goa.get("DATE", "")
            row["aigr_goa_match"] = "matched"
            result.existing.append(_finish(row))
    return result


def _finish(row: dict[str, str]) -> dict[str, str]:
    return {col: clean(row.get(col, "")) for col in COLUMNS}


def _sort_key(row: dict[str, str]) -> tuple[str, ...]:
    return (
        row["assigned_by"],
        row["bioentity_label"],
        row["annotation_class"],
        row["reference"],
        row["evidence_with"],
    )


def collect_rows(
    review_paths: Iterable[Path], genes_dir: Path, **filters: Any
) -> SheetRows:
    """Build and sort sheet rows across many review files."""
    combined = SheetRows()
    for path in sorted(set(review_paths)):
        rows = rows_for_review(path, genes_dir, **filters)
        combined.existing.extend(rows.existing)
        combined.new.extend(rows.new)
    combined.existing.sort(key=_sort_key)
    combined.new.sort(key=_sort_key)
    return combined


def _review_paths_in(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    return sorted(path.rglob("*-ai-review.yaml"))


def resolve_reviews(
    paths: Iterable[str] = (),
    project: Optional[Path] = None,
    list_file: Optional[Path] = None,
    genes_dir: Path = Path("genes"),
) -> tuple[list[Path], list[str]]:
    """Resolve review YAML files from paths/globs, a project page or a list file.

    Each path may be a review YAML, a gene folder, an organism folder or a glob;
    a path that resolves to nothing is an error. A project page contributes its
    frontmatter ``genes``, looked up under its ``species`` (or under any organism
    when none is listed); project genes without a review yet are returned as the
    second element rather than raising, since projects list planned genes too.
    A list file holds one path, glob or ``organism/GENE`` entry per line (``#``
    comments allowed).
    """
    from ai_gene_review.render_projects import _as_string_list, parse_frontmatter

    specs = list(paths)
    if list_file:
        for line in list_file.read_text().splitlines():
            line = line.split("#", 1)[0].strip()
            if line:
                specs.append(line)
    found: list[Path] = []
    for spec in specs:
        if any(ch in spec for ch in "*?["):
            matched = sorted(glob.glob(spec)) or sorted(
                glob.glob(str(genes_dir / spec))
            )
            if not matched:
                raise FileNotFoundError(f"glob matched nothing: {spec}")
            for m in matched:
                found.extend(_review_paths_in(Path(m)))
            continue
        existing = [c for c in (Path(spec), genes_dir / spec) if c.exists()]
        if not existing:
            raise FileNotFoundError(f"no review found for {spec}")
        found.extend(_review_paths_in(existing[0]))
    missing: list[str] = []
    if project:
        frontmatter, _ = parse_frontmatter(project.read_text())
        species = _as_string_list(frontmatter.get("species")) or ["*"]
        for entry in _as_string_list(frontmatter.get("genes")):
            gene_species, gene = species, entry
            if "/" in entry:  # the CODE/symbol form, e.g. worm/dpy-31
                code, gene = entry.split("/", 1)
                gene_species = [code]
            hits = [
                hit
                for sp in gene_species
                for hit in sorted(genes_dir.glob(f"{sp}/{gene}/{gene}-ai-review.yaml"))
            ]
            if hits:
                found.extend(hits)
            else:
                missing.append(entry)
    return sorted(set(found)), missing


def descendant_filter(
    term_ids: Iterable[str], adapter: str = "sqlite:obo:go"
) -> Callable[[str], bool]:
    """Return a predicate true for the given GO terms and their is_a/part_of descendants."""
    from ai_gene_review.gocam_compartments import oak_ancestor_fn

    ancestors = oak_ancestor_fn(adapter)
    targets = set(term_ids)
    return lambda term_id: not targets.isdisjoint(ancestors(term_id))


def _slug(text: str) -> str:
    """Make a filename-safe group slug.

    >>> _slug("ARUK-UCL")
    'ARUK-UCL'
    >>> _slug("")
    'unassigned'
    """
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", text) or "unassigned"


def write_table(rows: list[dict[str, str]], path: Path) -> Path:
    """Write rows as UTF-8 TSV or CSV (chosen by suffix) with LF line endings."""
    dialect = DIALECTS[path.suffix.lstrip(".")]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=COLUMNS, dialect=dialect, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)
    return path


def write_sheets(
    rows: SheetRows,
    output: Path,
    formats: Iterable[str] = FORMATS,
    split_by_group: bool = False,
) -> list[Path]:
    """Write ``<output>.<fmt>``, ``<output>-new.<fmt>`` and optional per-group files.

    ``output`` is a path prefix without a suffix. The ``-new`` file is written
    only when there are NEW rows; per-group files use the GOA ``assigned_by``.
    With ``split_by_group`` the main ``.xlsx`` also gets one tab per group.
    """
    from ai_gene_review.export.annotation_review_workbook import write_workbook

    formats = list(formats)
    unknown = [f for f in formats if f not in FORMATS]
    if unknown:
        raise ValueError(f"unsupported format(s) {unknown}; use {list(FORMATS)}")
    written: list[Path] = []
    groups: dict[str, list[dict[str, str]]] = {}
    if split_by_group:
        for row in rows.existing:
            groups.setdefault(row["assigned_by"], []).append(row)
    # Raw group names as keys; write_workbook names the "" tab "unassigned".
    tabs = {g: groups[g] for g in sorted(groups, key=lambda g: g or "unassigned")}

    def write(table: list[dict[str, str]], path: Path, with_tabs: bool = False) -> Path:
        if path.suffix == ".xlsx":
            return write_workbook(table, path, tabs if with_tabs else None)
        return write_table(table, path)

    for fmt in formats:
        written.append(
            write(rows.existing, output.with_name(f"{output.name}.{fmt}"), True)
        )
        if rows.new:
            written.append(
                write(rows.new, output.with_name(f"{output.name}-new.{fmt}"))
            )
        for group, group_rows in sorted(groups.items()):
            written.append(
                write(
                    group_rows, output.with_name(f"{output.name}-{_slug(group)}.{fmt}")
                )
            )
    return written
