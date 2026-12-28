"""Custom best-practices validator for gene review YAML files.

Schema, term, and reference validation are handled by the standard
LinkML CLI tools (``linkml-validate``, ``linkml-term-validator``,
``linkml-reference-validator``) invoked from the justfile.  This
module contains only the domain-specific best-practices checks that
have no upstream equivalent.

Example:
    >>> from ai_gene_review.validation import validate_gene_review
    >>> from pathlib import Path
    >>> # Example usage with a gene review file
    >>> # report = validate_gene_review(Path("genes/human/GENE/GENE-ai-review.yaml"))
    >>> # if report.is_valid:
    >>> #     print("Valid!")
    >>> # else:
    >>> #     print(f"Validation errors: {report.error_count}")
"""

from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple, Callable
import yaml
import time
from contextlib import contextmanager
from linkml_runtime.utils.schemaview import SchemaView  # type: ignore[import-untyped]

from ai_gene_review.validation.folded_scalar import (
    check_folded_scalar_hyphens,
)
from ai_gene_review.validation.alternative_records import validate_alternative_records
from ai_gene_review.validation.gene_model_issues import validate_gene_model_issues
from ai_gene_review.validation.action_consistency import (
    check_action_consistency,
    go_ancestors,
)
from ai_gene_review.validation.nd_policy import check_nd_policy
from ai_gene_review.validation.ontology_change_policy import (
    check_ontology_change_policy,
)
from ai_gene_review.validation.paint_loss_check import check_paint_losses, has_paint_losses
from ai_gene_review.validation.decomposition import (
    check_decomposition,
    go_is_a_ancestors,
    go_names,
)
from ai_gene_review.validation.ec_class_consistency import (
    check_ec_class_consistency,
    go_term_ecs,
)
from ai_gene_review.validation.protein_binding_policy import (
    check_protein_binding_policy,
)
from ai_gene_review.validation.cytoplasm_policy import check_cytoplasm_policy
from ai_gene_review.validation.viral_host_terms import (
    check_viral_host_terms,
    go_viral_lookup,
)
from ai_gene_review.validation.validation_report import (
    ValidationReport,
    ValidationSeverity,
    BatchValidationReport,
)
from ai_gene_review.validation.goa_validator import GOAValidator
from ai_gene_review.validation.local_source_text import (
    validate_local_source_quotes,
)
from ai_gene_review.validation.uniprot_quote_source import (
    validate_record_sections,
    validate_uniprot_quote_sources,
)
from ai_gene_review.validation.goa_support import validate_goa_support
from ai_gene_review.validation.lrv_upgrade_baseline import baseline_note, baselined_cause
from ai_gene_review.validation.tree_evidence import check_tree_evidence
from ai_gene_review.validation.obsolete_authored_terms import (
    build_label_lookup,
    check_obsolete_authored_terms,
)
from ai_gene_review.validation.source_statement_defects import validate_statement_defects
from ai_gene_review.mod_providers import is_mod_description_file
from ai_gene_review.taxon import is_ncbitaxon_curie
from ai_gene_review.validation.supporting_text import (
    cached_record_has_no_body,
    cached_text_missing,
    LITERATURE_PREFIXES,
    build_supporting_text_validator,
    cached_full_text_available,
    is_unfetchable,
)


PROPAGATION_REVIEW_EVIDENCE_TYPES = {"IBA", "ISO"}
# Actions that challenge a propagated annotation. TOO_GENERAL is deliberately absent:
# it accepts the propagated claim as true and only judges the term uninformative.
PROPAGATION_REVIEW_ACTIONS = {
    "REMOVE",
    "MODIFY",
    "MARK_AS_OVER_ANNOTATED",
    "UNDECIDED",
}


@contextmanager
def timer(name: str, callback: Optional[Callable] = None):
    """Context manager for timing operations with optional progress callback."""
    start = time.perf_counter()
    if callback:
        callback(f"{name}...")
    try:
        yield
    finally:
        duration = time.perf_counter() - start
        if callback:
            callback(f"{name} ({duration:.2f}s)")


def get_project_root() -> Path:
    """Get the project root directory (contains conf/, scripts/, genes/).

    Returns:
        Path to the project root
    """
    return Path(__file__).parent.parent.parent.parent


def get_schema_path() -> Path:
    """Get the path to the LinkML schema file.

    Returns:
        Path to the gene_review.yaml schema file
    """
    return Path(__file__).parent.parent / "schema" / "gene_review.yaml"


def validate_reference_finding_supporting_text(
    data: Dict[str, Any],
    report: ValidationReport,
    publications_dir: Optional[Path] = None,
) -> None:
    """Validate quotes stored directly on top-level reference findings.

    `references[].findings[].supporting_text` inherits its literature
    identifier from the parent reference, so the external reference validator
    does not see it as a normal `supported_by` evidence item. Check these
    quotes explicitly with the same deterministic substring validator.
    """
    if publications_dir is None:
        publications_dir = get_project_root() / "publications"
    validator, resolved_publications_dir = build_supporting_text_validator(
        publications_dir
    )
    if validator is None:
        report.add_issue(
            ValidationSeverity.WARNING,
            "Finding supporting text validation dependency is unavailable",
            path="references",
            validation_category="ReferenceValidator",
            check_type="reference_finding_supporting_text",
        )
        return

    for i, reference in enumerate(data.get("references", [])):
        if not isinstance(reference, dict):
            continue
        reference_id = reference.get("id")
        if not isinstance(reference_id, str):
            continue
        if reference_id.split(":", 1)[0].upper() not in LITERATURE_PREFIXES:
            continue
        cache_has_full_text = cached_full_text_available(
            reference_id,
            resolved_publications_dir,
        )
        for j, finding in enumerate(reference.get("findings", [])):
            if not isinstance(finding, dict):
                continue
            supporting_text = finding.get("supporting_text")
            if not isinstance(supporting_text, str) or not supporting_text.strip():
                continue
            path = f"references[{i}].findings[{j}].supporting_text"
            try:
                result = validator.validate(supporting_text, reference_id)
            except Exception as exc:  # noqa: BLE001 - external publication cache
                # A crash while checking is not a pass. Downgrading here would let a
                # snippet through unverified for reasons that have nothing to do with
                # whether it is correct, which is precisely the skipping the rule forbids.
                report.add_issue(
                    ValidationSeverity.ERROR,
                    (
                        f"Finding supporting text could not be checked for "
                        f"{reference_id}: {type(exc).__name__}: {exc}"
                    ),
                    path=path,
                    suggestion=(
                        "Cache the publication so the quote can be verified against it"
                    ),
                    validation_category="ReferenceValidator",
                    check_type="reference_finding_supporting_text",
                )
                continue
            if result.is_valid:
                continue
            message = str(getattr(result, "message", "") or "")
            # A snippet must be deterministically checkable against the cache, and a
            # failure to match is an error. There is no downgrade path: every branch that
            # used to soften this made an unverified quote indistinguishable from a
            # verified one, which is the only thing this check exists to tell apart.
            #
            # Findings carry no full_text_request: declaring that you cannot check a
            # quote is not the same as checking it.
            severity = ValidationSeverity.ERROR
            if is_unfetchable(message):
                prefix = "Finding supporting text could not be checked"
                suggestion = (
                    "Cache the publication so the quote can be verified, or quote a "
                    "substring of text that is cached"
                )
            elif cache_has_full_text is False and cached_record_has_no_body(
                reference_id, resolved_publications_dir
            ):
                # A stub: cached, reports no full text, and has no abstract either. Telling
                # the author to quote the cached abstract is impossible advice -- there is
                # no abstract. The metadata fetch failed, so the remedy is to re-fetch.
                prefix = (
                    "Finding supporting text cannot be checked: the cached record has no "
                    "abstract or full-text body"
                )
                suggestion = (
                    "Re-fetch the record with cache_publication(pmid, force=True), which "
                    "re-downloads by PMID regardless of the full_text_attempted tag, then "
                    "re-quote from the repaired cache"
                )
            elif cache_has_full_text is False:
                prefix = (
                    "Finding supporting text is absent from the available "
                    "abstract-only cache"
                )
                suggestion = (
                    "Quote a verbatim substring of the cached abstract, or fetch the "
                    "full text into the cache so the quote can be verified"
                )
            elif cached_text_missing(reference_id, resolved_publications_dir):
                # Nothing cached under this identifier, so there is no publication text to
                # take a substring of. The final branch's advice ("an exact substring from
                # the cached publication") is impossible here in the same way the
                # abstract-only advice was impossible for a bodyless stub.
                #
                # Gated on the absence of the FILE, not on cache_has_full_text is None.
                # None means "not recorded", which is a different thing: 90 cached records
                # carrying a full PMC body resolved to None under the old content_type
                # allow-list, and this branch would have told their authors to go cache a
                # record that is already there.
                prefix = (
                    "Finding supporting text cannot be checked: no cached publication for "
                    "this reference"
                )
                suggestion = (
                    "Cache the publication first (just fetch-gene-pmids, or "
                    "cache_publication(pmid, force=True)), then quote from it"
                )
            else:
                prefix = "Finding supporting text is not a verbatim publication substring"
                suggestion = (
                    "Replace the quote with an exact substring from the cached publication"
                )
            # A failure listed in the linkml-reference-validator 0.9 upgrade baseline
            # is a warning for its grace period; the baseline only shrinks.
            cause = baselined_cause(path, reference_id, supporting_text)
            if cause is not None:
                severity = ValidationSeverity.WARNING
                message += baseline_note(cause)
            report.add_issue(
                severity,
                f"{prefix} for {reference_id}: {message}",
                path=path,
                suggestion=suggestion,
                validation_category="ReferenceValidator",
                check_type="reference_finding_supporting_text",
            )


def validate_reference_replacements(
    data: Dict[str, Any], report: ValidationReport,
) -> None:
    """Require declared replacement targets and reject self-links and cycles.

    This checks curated metadata only; it never rewrites a source identifier or
    changes the publication against which a snippet is validated.
    """
    references = [r for r in data.get("references", []) if isinstance(r, dict)]
    reference_ids = {r.get("id") for r in references}
    replacements = {}
    paths = {}
    for i, reference in enumerate(references):
        review = reference.get("reference_review") or {}
        replacement = review.get("replacement") or {}
        target = replacement.get("reference_id")
        if not target:
            continue
        source = reference.get("id")
        path = f"references[{i}].reference_review.replacement.reference_id"
        message = None
        if target == source:
            message = f"Reference {source} cannot replace itself"
        elif target not in reference_ids:
            message = f"Replacement references non-existent reference ID: {target}"
        if message:
            report.add_issue(
                ValidationSeverity.ERROR, message, path=path,
                validation_category="BestPractices", check_type="reference_replacement",
            )
        else:
            replacements[source] = target
            paths[source] = path

    checked = set()
    for source in replacements:
        trail = set()
        current = source
        while current in replacements and current not in checked:
            if current in trail:
                report.add_issue(
                    ValidationSeverity.ERROR,
                    f"Reference replacement cycle includes {current}",
                    path=paths[current], validation_category="BestPractices",
                    check_type="reference_replacement",
                )
                break
            trail.add(current)
            current = replacements[current]
        checked.update(trail)


def load_schema() -> SchemaView:
    """Load the LinkML schema.

    Returns:
        SchemaView object for the gene review schema

    Raises:
        FileNotFoundError: If schema file is not found
    """
    schema_path = get_schema_path()
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    return SchemaView(str(schema_path))


# ---------------------------------------------------------------------------
# Main validation entry points
# ---------------------------------------------------------------------------

def validate_gene_review(
    yaml_file: Path | str,
    schema_path: Optional[Path | str] = None,
    check_best_practices: bool = True,
    check_goa: bool = True,
    check_supporting_text: bool = True,
    progress_callback: Optional[Callable] = None,
    publications_dir: Optional[Path] = None,
    check_ontology: bool = False,
) -> ValidationReport:
    """Run custom best-practices checks on a gene review YAML file.

    Schema, term, and reference validation are handled by the standard
    LinkML CLI tools invoked from the justfile.  This function runs only
    the domain-specific checks that have no upstream equivalent.

    Args:
        yaml_file: Path to the YAML file to validate
        schema_path: Unused (kept for backward compatibility)
        check_best_practices: Whether to check for best practices (soft failures)
        check_goa: Whether to validate against GOA file (enabled by default)
        check_supporting_text: Whether to validate inherited quotes on reference findings
        progress_callback: Optional callback function to report progress steps
        publications_dir: Optional publication-cache directory for quote and availability checks
        check_ontology: Whether to run checks that need the GO hierarchy (loads the
            local GO database)

    Returns:
        ValidationReport with detailed validation results

    Example:
        >>> # Create a test file
        >>> import tempfile, yaml
        >>> from pathlib import Path
        >>> data = {
        ...     "id": "Q12345",
        ...     "gene_symbol": "TEST",
        ...     "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        ...     "description": "A test gene for demonstration purposes"
        ... }
        >>> with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        ...     yaml.dump(data, f)
        ...     test_file = Path(f.name)
        >>> report = validate_gene_review(test_file)  # doctest: +ELLIPSIS
        ...
        >>> print("Valid!" if report.is_valid else f"Errors: {report.error_count}")
        Valid!
        >>> test_file.unlink()  # Clean up
    """
    yaml_file_path: Path = Path(yaml_file)
    report = ValidationReport(file_path=yaml_file_path, is_valid=True)

    if progress_callback:
        progress_callback("Checking file existence")

    if not yaml_file_path.exists():
        report.add_issue(
            ValidationSeverity.ERROR, f"File not found: {yaml_file_path}", path=None
        )
        return report

    with open(yaml_file_path, "r") as f:
        data = yaml.safe_load(f)

    if check_best_practices:
        if progress_callback:
            progress_callback("Best practices validation")

        check_best_practices_rules(
            data,
            report,
            yaml_file_path,
            check_supporting_text=check_supporting_text,
            progress_callback=progress_callback,
            publications_dir=publications_dir,
            check_ontology=check_ontology,
            check_goa=check_goa,
        )
        # Local sources need no network, so this runs even when reference
        # validation is off (validate-all's best-practices pass): the external
        # validator skips file: and Reactome: quotes entirely.
        validate_local_source_quotes(data, report, yaml_file_path)
        validate_uniprot_quote_sources(data, report, yaml_file=yaml_file_path)
        validate_record_sections(data, report)
        validate_goa_support(data, report, yaml_file_path)
        validate_statement_defects(data, report)

    return report


def _check_proposed_molecular_function(
    core_func: dict, i: int, proposed_terms_by_name: dict, report: ValidationReport
) -> None:
    """Check a core function's proposed_molecular_function.

    It must be a string naming a top-level proposed_new_terms entry, must not be
    combined with molecular_function (the point of the slot is to stop carrying an
    obsolete or ill-fitting id), and must be grounded: supported_by on the core
    function or on the proposed term, since it can never trace to an existing
    annotation.
    """
    path = f"core_functions[{i}].proposed_molecular_function"
    proposed_mf = core_func.get("proposed_molecular_function")
    if not isinstance(proposed_mf, str):
        report.add_issue(
            ValidationSeverity.ERROR,
            f"proposed_molecular_function must be a proposed_new_terms name (a string), got {type(proposed_mf).__name__}",
            path=path,
            suggestion="Use the proposed_name string, not a {id, label} term",
        )
        return
    if core_func.get("molecular_function"):
        report.add_issue(
            ValidationSeverity.ERROR,
            f"Core function sets both molecular_function and proposed_molecular_function '{proposed_mf}'",
            path=path,
            suggestion="Drop molecular_function; the proposed term replaces it until GO creates one",
        )
    proposed = proposed_terms_by_name.get(proposed_mf)
    if proposed is None:
        names = sorted(n for n in proposed_terms_by_name if isinstance(n, str))
        report.add_issue(
            ValidationSeverity.ERROR,
            f"Core function proposed_molecular_function '{proposed_mf}' does not match any proposed_new_terms entry"
            + (f" (available: {', '.join(repr(n) for n in names)})" if names else " (there are none)"),
            path=path,
            suggestion="Add a proposed_new_terms entry whose proposed_name matches exactly, with a definition and justification",
        )
        return
    if not core_func.get("supported_by") and not proposed.get("supported_by"):
        report.add_issue(
            ValidationSeverity.ERROR,
            f"Proposed molecular function '{proposed_mf}' has no supported_by on the core function or the proposed term",
            path=path,
            suggestion="A proposed activity can never trace to an existing annotation, so it needs its own evidence",
        )


def check_best_practices_rules(
    data: Dict[str, Any],
    report: ValidationReport,
    yaml_file: Optional[Path] = None,
    check_supporting_text: bool = True,
    progress_callback: Optional[Callable] = None,
    publications_dir: Optional[Path] = None,
    check_ontology: bool = False,
    check_goa: bool = True,
) -> None:
    """Check for best practices and add soft failures (warnings).

    This function contains only the custom domain-specific checks.
    Schema, term-label, and reference/snippet validation are handled
    by the CLI tools invoked from the justfile.

    Args:
        data: The parsed YAML data
        report: ValidationReport to add warnings to
        yaml_file: Path to YAML file for GOA validation (if enabled)
        check_supporting_text: Whether to validate inherited quotes on reference findings
        progress_callback: Optional callback function to report progress steps
        publications_dir: Optional publication-cache directory for quote and availability checks
        check_ontology: Whether to run checks that need the GO hierarchy
    """
    if progress_callback:
        progress_callback("Running best-practices checks")

    # Note: GO branch validation for core_functions is handled by
    # linkml-term-validator CLI (invoked from justfile), not here.

    if check_supporting_text:
        validate_reference_finding_supporting_text(data, report, publications_dir)
    validate_reference_replacements(data, report)
    validate_alternative_records(data, report)
    validate_gene_model_issues(data, report)
    check_protein_binding_policy(data, report)
    # Eukaryotic GO:0005737 is never a core location (projects/CYTOPLASM.md). The
    # domain comes from the UniProt record beside the review; with the ontology, the
    # advice names any asserted location that makes the row TOO_GENERAL.
    check_cytoplasm_policy(
        data,
        report,
        Path(yaml_file) if yaml_file is not None else None,
        ancestors=go_ancestors() if check_ontology else None,
    )
    check_nd_policy(data, report, yaml_file)
    check_tree_evidence(data, report, Path(yaml_file) if yaml_file is not None else None)
    check_ontology_change_policy(data, report)
    # Author-supplied GO ids are checked for obsoletion here because neither the
    # (deliberately absent) existing-annotation id check nor the core_functions
    # dynamic enums reach it: an obsoleted term is still branch-reachable.
    check_obsolete_authored_terms(
        data,
        report,
        build_label_lookup(get_project_root(), use_ontology=check_ontology),
    )
    check_decomposition(
        data,
        report,
        get_project_root(),
        is_a_ancestors=go_is_a_ancestors if check_ontology else None,
        names=go_names if check_ontology else None,
    )
    check_action_consistency(
        data, report, ancestors=go_ancestors() if check_ontology else None
    )
    if check_ontology and yaml_file is not None:
        check_ec_class_consistency(data, report, Path(yaml_file), go_term_ecs())
        # GO restricts intracellular terms to cellular organisms; a viral protein's
        # location is stated with the host-cell terms (projects/CYTOPLASM.md).
        check_viral_host_terms(data, report, Path(yaml_file), go_viral_lookup())
    if has_paint_losses(data):
        from ai_gene_review.validation.module_validator import load_paint_index

        check_paint_losses(
            data, report, load_paint_index(get_project_root() / "interpro" / "panther")
        )
    if yaml_file is not None:
        # Source-level check: a folded scalar turns a newline into a space, so a
        # hyphenated compound split across lines renders as two words. Invisible to
        # anything that inspects the parsed document, because both forms parse fine.
        check_folded_scalar_hyphens(Path(yaml_file), report)

    # Check for TODO in description
    if "description" in data and "TODO" in str(data["description"]):
        report.add_issue(
            ValidationSeverity.WARNING,
            "Description contains TODO placeholder",
            path="description",
            suggestion="Complete the gene description",
            validation_category="BestPractices",
            check_type="todo_placeholder",
        )

    # Check for missing references
    if "references" not in data or not data["references"]:
        report.add_issue(
            ValidationSeverity.WARNING,
            "No references provided",
            path="references",
            suggestion="Add relevant literature references",
            validation_category="BestPractices",
            check_type="missing_references",
        )

    # Check that all original_reference_ids in annotations point to valid references
    if "existing_annotations" in data and data["existing_annotations"]:
        # Build set of valid reference IDs
        valid_ref_ids = set()
        if "references" in data and data["references"]:
            for ref in data["references"]:
                if isinstance(ref, dict) and "id" in ref:
                    valid_ref_ids.add(ref["id"])

        # Check each annotation's original_reference_id
        for i, annotation in enumerate(data["existing_annotations"]):
            if isinstance(annotation, dict) and "original_reference_id" in annotation:
                ref_id = annotation["original_reference_id"]
                if ref_id and ref_id not in valid_ref_ids:
                    report.add_issue(
                        ValidationSeverity.ERROR,
                        f"Annotation references non-existent reference ID: {ref_id}",
                        path=f"existing_annotations[{i}].original_reference_id",
                        suggestion=f"Add a reference with ID '{ref_id}' to the references section or correct the reference ID",
                    )

    # Check for structured propagation reviews on corrective IBA/ISO decisions.
    # These annotations depend on source genes/nodes; corrective calls should
    # distinguish source-side defects from propagation-side defects mechanically.
    if "existing_annotations" in data and data["existing_annotations"]:
        for i, annotation in enumerate(data["existing_annotations"]):
            if not isinstance(annotation, dict):
                continue
            evidence_type = annotation.get("evidence_type")
            review = annotation.get("review")
            if not isinstance(review, dict):
                continue
            action = review.get("action")
            if (
                evidence_type in PROPAGATION_REVIEW_EVIDENCE_TYPES
                and action in PROPAGATION_REVIEW_ACTIONS
                and not review.get("propagation_review")
            ):
                report.add_issue(
                    ValidationSeverity.WARNING,
                    (
                        f"{evidence_type} annotation with action {action} is missing "
                        "structured propagation_review metadata"
                    ),
                    path=f"existing_annotations[{i}].review.propagation_review",
                    suggestion=(
                        "Add propagation_review with root_cause, failure_modes, "
                        "and source_entities when source genes/nodes were inspected"
                    ),
                    validation_category="BestPractices",
                    check_type="missing_propagation_review",
                )

    # Helper function to validate file references
    def validate_file_reference(ref_id: str, path: str) -> None:
        """Validate a file reference and add issues to report if invalid.

        File references are resolved in this order:
        1. Relative to genes/ directory (for gene-specific files like SPECIES/GENE/file.md)
        2. Relative to project root (for shared files like interpro/panther/PTHR10314/notes.md)
        """
        if ref_id.startswith("file:"):
            # Extract the file path after 'file:'
            file_path_str = ref_id[5:]  # Remove 'file:' prefix

            # Check if the file exists relative to the genes directory first,
            # then fall back to project root for shared resources
            genes_path = Path("genes") / file_path_str
            root_path = Path(file_path_str)

            # Determine which path to use
            if genes_path.exists():
                full_path = genes_path
            elif root_path.exists():
                full_path = root_path
            else:
                report.add_issue(
                    ValidationSeverity.ERROR,
                    f"File reference points to non-existent file: {file_path_str}",
                    path=path,
                    suggestion=f"Ensure the file exists at: genes/{file_path_str} or {file_path_str}",
                    validation_category="ReferenceValidator",
                    check_type="file_not_found",
                )
                return

            if not full_path.is_file():
                report.add_issue(
                    ValidationSeverity.ERROR,
                    f"File reference points to a directory, not a file: {file_path_str}",
                    path=path,
                    suggestion="File references must point to actual files, not directories",
                    validation_category="ReferenceValidator",
                    check_type="file_is_directory",
                )

    # Additional review citations may point to local evidence outside references.
    for i, annotation in enumerate(data.get("existing_annotations") or []):
        if not isinstance(annotation, dict):
            continue
        review = annotation.get("review")
        if not isinstance(review, dict):
            continue
        for j, ref_id in enumerate(review.get("additional_reference_ids") or []):
            if isinstance(ref_id, str):
                validate_file_reference(
                    ref_id,
                    f"existing_annotations[{i}].review.additional_reference_ids[{j}]",
                )

    # Check file: references in main references section
    if "references" in data and data["references"]:
        for i, ref in enumerate(data["references"]):
            if isinstance(ref, dict) and "id" in ref:
                validate_file_reference(ref["id"], f"references[{i}].id")

                # Also check findings.supported_by in references
                findings = ref.get("findings", [])
                for j, finding in enumerate(findings):
                    if isinstance(finding, dict):
                        supported_by_list = finding.get("supported_by", [])
                        for k, sb in enumerate(supported_by_list):
                            if isinstance(sb, dict) and "reference_id" in sb:
                                validate_file_reference(
                                    sb["reference_id"],
                                    f"references[{i}].findings[{j}].supported_by[{k}].reference_id",
                                )

    # Check for PENDING annotations (placeholder state that should be resolved)
    if "existing_annotations" in data and data["existing_annotations"]:
        pending_count = 0
        pending_examples: List[str] = []
        for i, annotation in enumerate(data["existing_annotations"]):
            if isinstance(annotation, dict) and "review" in annotation:
                review = annotation.get("review", {})
                if isinstance(review, dict) and review.get("action") == "PENDING":
                    pending_count += 1
                    if len(pending_examples) < 3:  # Collect first 3 examples
                        term = annotation.get("term", {})
                        term_label = (
                            term.get("label", "unknown")
                            if isinstance(term, dict)
                            else "unknown"
                        )
                        pending_examples.append(f"{term_label}")

        if pending_count > 0:
            examples_text = ", ".join(pending_examples)
            if pending_count > 3:
                examples_text += f" ... and {pending_count - 3} more"
            report.add_issue(
                ValidationSeverity.WARNING,
                f"Review incomplete: {pending_count} annotations marked as PENDING ({examples_text})",
                path="existing_annotations",
                suggestion="Complete the review by resolving PENDING annotations",
                validation_category="BestPractices",
                check_type="pending_annotations",
            )

    # Check for review-term-consistency: all annotations to the same term should have the same action
    RELATION_ONLY_MODIFY = "MODIFY (relation only)"
    if "existing_annotations" in data and data["existing_annotations"]:
        # Build a map from term ID to list of (index, action, evidence_code) tuples
        term_actions: Dict[str, List[Tuple[int, str, str]]] = {}
        # Relation-only MODIFY rows, held back from the comparison (see below)
        relation_only: Dict[str, List[Tuple[int, str, str]]] = {}

        for i, annotation in enumerate(data["existing_annotations"]):
            if isinstance(annotation, dict):
                term = annotation.get("term", {})
                if isinstance(term, dict) and "id" in term:
                    term_id = term["id"]

                    review = annotation.get("review", {})
                    if isinstance(review, dict) and "action" in review:
                        action = review["action"]
                        # Skip PENDING actions in consistency check
                        if action == "PENDING":
                            continue
                        # A NOT row asserts the opposite claim to the positive
                        # rows on the same term, so its action is not expected
                        # to match theirs (accepting a function and removing
                        # its contradicting negation is consistent).
                        if annotation.get("negated"):
                            continue
                        evidence_code = annotation.get("evidence_type", "unknown")
                        # A relation-only MODIFY (its only replacement is the
                        # row's own term) corrects the gene-product-to-term
                        # relation, e.g. GOA ``enables`` on a complex-level
                        # activity that a subunit only ``contributes_to``. It
                        # endorses the term, so it is held back here and only
                        # compared when another row doubts the term.
                        if action == "MODIFY":
                            replacement_ids = {
                                r.get("id")
                                for r in review.get("proposed_replacement_terms") or []
                                if isinstance(r, dict)
                            }
                            if replacement_ids == {term_id}:
                                relation_only.setdefault(term_id, []).append(
                                    (i, RELATION_ONLY_MODIFY, evidence_code)
                                )
                                continue

                        if term_id not in term_actions:
                            term_actions[term_id] = []
                        term_actions[term_id].append((i, action, evidence_code))

        # A relation-only MODIFY agrees with rows that keep the term (ACCEPT,
        # KEEP_AS_NON_CORE, NEW) but conflicts with a row that doubts it
        # (REMOVE, MARK_AS_OVER_ANNOTATED, TOO_GENERAL, UNDECIDED, or a MODIFY
        # to another term), so in that case it rejoins the comparison. It
        # rejoins under its own label, so that it differs from a MODIFY that
        # moves another row off the term.
        term_keeping_actions = {"ACCEPT", "KEEP_AS_NON_CORE", "NEW"}
        for term_id, held_back in relation_only.items():
            others = term_actions.get(term_id, [])
            if any(action not in term_keeping_actions for _, action, _ in others):
                term_actions[term_id] = sorted(others + held_back)

        # Check for inconsistencies
        for term_id, actions_list in term_actions.items():
            if len(actions_list) > 1:
                # Skip consistency check for GO:0005515 (protein binding) as it's a special case
                if term_id == "GO:0005515":
                    continue

                unique_actions = set(action for _, action, _ in actions_list)

                if len(unique_actions) > 1:
                    # Special case: NEW annotations with supported_by are allowed to coexist
                    if "NEW" in unique_actions:
                        new_annotations_valid = True
                        for idx, action, _ in actions_list:
                            if action == "NEW":
                                annotation = data["existing_annotations"][idx]
                                review = annotation.get("review", {})
                                supported_by = review.get("supported_by", [])
                                if not supported_by or len(supported_by) == 0:
                                    new_annotations_valid = False
                                    break

                        if new_annotations_valid:
                            non_new_actions = set(
                                action
                                for _, action, _ in actions_list
                                if action != "NEW"
                            )
                            if len(non_new_actions) <= 1:
                                continue

                    # Special case: IPI rows with distinct PMIDs are evaluated
                    # per-reference (each IntAct row is anchored to a specific
                    # interaction paper). Divergent actions across rows then
                    # reflect "different papers support different conclusions"
                    # rather than curator inconsistency. The canonical example
                    # is GO:0042802 identical protein binding on BRAF/RB1 where
                    # some IPI rows demonstrate self-association and others
                    # cite papers about heterotypic interactions.
                    all_ipi = all(ec == "IPI" for _, _, ec in actions_list)
                    if all_ipi:
                        references = []
                        for idx, _, _ in actions_list:
                            annotation = data["existing_annotations"][idx]
                            ref_id = annotation.get("original_reference_id")
                            if ref_id:
                                references.append(ref_id)
                        if (
                            len(references) == len(actions_list)
                            and len(set(references)) == len(references)
                        ):
                            continue

                    # Special case: REMOVE rows anchored to a citation that
                    # none of the kept rows cite. A REMOVE action means "this
                    # specific GOA row should not exist"; when it is anchored
                    # to a reference distinct from every kept row, the
                    # divergence reflects a citation-specific rejection (e.g. a
                    # wrong-gene paper wrongly attributed to this gene, or a
                    # review that does not substantiate the term) rather than a
                    # term-level judgment. As long as every non-REMOVE row
                    # shares a single action, the term-level decision is itself
                    # consistent, so the REMOVE divergence is not curator error.
                    if "REMOVE" in unique_actions:
                        non_remove_actions = set(
                            action
                            for _, action, _ in actions_list
                            if action != "REMOVE"
                        )
                        if len(non_remove_actions) == 1:
                            remove_refs = set()
                            kept_refs = set()
                            refs_complete = True
                            for idx, action, _ in actions_list:
                                annotation = data["existing_annotations"][idx]
                                ref_id = annotation.get("original_reference_id")
                                if not ref_id:
                                    refs_complete = False
                                    break
                                if action == "REMOVE":
                                    remove_refs.add(ref_id)
                                else:
                                    kept_refs.add(ref_id)
                            if (
                                refs_complete
                                and remove_refs
                                and not (remove_refs & kept_refs)
                            ):
                                continue

                    # Get the term label for better error messages
                    term_label = None
                    for annotation in data["existing_annotations"]:
                        if isinstance(annotation, dict):
                            term = annotation.get("term", {})
                            if isinstance(term, dict) and term.get("id") == term_id:
                                term_label = term.get("label", term_id)
                                break

                    action_summary = []
                    for action in sorted(unique_actions):
                        evidence_codes = [
                            ec for _, a, ec in actions_list if a == action
                        ]
                        action_summary.append(f"{action} ({', '.join(evidence_codes)})")

                    report.add_issue(
                        ValidationSeverity.WARNING,
                        f"Inconsistent review actions for term {term_id} ({term_label or 'unknown'}): {'; '.join(action_summary)}",
                        path="existing_annotations",
                        suggestion="All annotations to the same term should have consistent review actions, regardless of evidence type",
                        validation_category="BestPractices",
                        check_type="inconsistent_review_actions",
                    )

    # Check for usage of deep research results (including falcon, gemini, etc.)
    if "existing_annotations" in data and data["existing_annotations"]:
        def _is_research_ref(sb: object) -> bool:
            if not isinstance(sb, dict) or "reference_id" not in sb:
                return False
            ref_id = sb["reference_id"]
            return (
                isinstance(ref_id, str)
                and ref_id.startswith("file:")
                and "research" in ref_id
                and ref_id.endswith(".md")
            )

        has_research_support = False

        for annotation in data["existing_annotations"]:
            if isinstance(annotation, dict):
                review = annotation.get("review", {})
                if isinstance(review, dict):
                    if any(_is_research_ref(sb) for sb in review.get("supported_by", [])):
                        has_research_support = True
                        break

        # Also accept deep research cited at the core_functions level — reviewers
        # often ground existing_annotations in primary literature PMIDs while
        # using deep research synthesis to support the distilled core functions.
        if not has_research_support and isinstance(data.get("core_functions"), list):
            for cf in data["core_functions"]:
                if isinstance(cf, dict) and any(
                    _is_research_ref(sb) for sb in cf.get("supported_by", [])
                ):
                    has_research_support = True
                    break

        if not has_research_support:
            if yaml_file is not None:
                # MOD gene descriptions are curator-written source text, not AI deep
                # research, so leaving one uncited is not what this check is about.
                research_files = [
                    f for f in yaml_file.parent.glob("*research*.md")
                    if not is_mod_description_file(f.name)
                ]
                if research_files:
                    research_file_names = [
                        f.name for f in research_files[:3]
                    ]
                    examples = ", ".join(research_file_names)
                    if len(research_files) > 3:
                        examples += f" and {len(research_files) - 3} more"

                    report.add_issue(
                        ValidationSeverity.WARNING,
                        f"No annotations reference available deep research files ({examples})",
                        path="existing_annotations",
                        suggestion="Consider using deep research findings to support annotation decisions where relevant",
                        validation_category="BestPractices",
                        check_type="no_deep_research_results",
                    )

    # Check for missing core functions
    if "core_functions" not in data or not data["core_functions"]:
        report.add_issue(
            ValidationSeverity.WARNING,
            "No core functions defined",
            path="core_functions",
            suggestion="Define the core molecular functions of the gene",
            validation_category="BestPractices",
            check_type="missing_core_functions",
        )
    else:
        # Validate that core function terms are properly supported
        accepted_terms = set()
        proposed_replacement_terms = set()
        new_annotation_terms = set()

        if "existing_annotations" in data and data["existing_annotations"]:
            for annotation in data["existing_annotations"]:
                if isinstance(annotation, dict):
                    review = annotation.get("review", {})
                    if isinstance(review, dict):
                        action = review.get("action")

                        if action == "ACCEPT":
                            term = annotation.get("term", {})
                            if isinstance(term, dict) and "id" in term:
                                accepted_terms.add(term["id"])

                        if action == "NEW":
                            term = annotation.get("term", {})
                            if isinstance(term, dict) and "id" in term:
                                new_annotation_terms.add(term["id"])

                        if action == "MODIFY":
                            replacements = review.get("proposed_replacement_terms", [])
                            if replacements:
                                for replacement in replacements:
                                    if (
                                        isinstance(replacement, dict)
                                        and "id" in replacement
                                    ):
                                        proposed_replacement_terms.add(
                                            replacement["id"]
                                        )

        modified_terms = set()
        if "existing_annotations" in data and data["existing_annotations"]:
            for annotation in data["existing_annotations"]:
                if isinstance(annotation, dict):
                    review = annotation.get("review", {})
                    if isinstance(review, dict):
                        action = review.get("action")

                        if action == "MODIFY":
                            term = annotation.get("term", {})
                            if isinstance(term, dict) and "id" in term:
                                term_id = term["id"]
                                if (
                                    term_id not in accepted_terms
                                    and term_id not in proposed_replacement_terms
                                ):
                                    modified_terms.add(term_id)

        core_function_terms = set()
        proposed_terms_by_name = {
            term.get("proposed_name"): term
            for term in data.get("proposed_new_terms") or []
            if isinstance(term, dict)
        }

        # An NTR replacement in a MODIFY should name the same proposed term, so the
        # MODIFY side and the core-function side point at one proposal.
        for k, ann in enumerate(data.get("existing_annotations") or []):
            review = ann.get("review") if isinstance(ann, dict) else None
            for rt in (review or {}).get("proposed_replacement_terms") or []:
                if not (isinstance(rt, dict) and rt.get("id") == "NTR"):
                    continue
                label = str(rt.get("label") or "")
                if not any(label.startswith(n) for n in proposed_terms_by_name if isinstance(n, str) and n):
                    report.add_issue(
                        ValidationSeverity.WARNING,
                        f"NTR replacement '{label}' does not start with any proposed_new_terms name",
                        path=f"existing_annotations[{k}].review.proposed_replacement_terms",
                        suggestion="Start the NTR label with the proposed_name of a proposed_new_terms entry",
                        validation_category="BestPractices",
                        check_type="ntr_replacement_not_in_proposed_new_terms",
                    )

        for i, core_func in enumerate(data["core_functions"]):
            if isinstance(core_func, dict):
                # Get the molecular_function term
                mol_func = core_func.get("molecular_function", {})
                if isinstance(mol_func, dict) and "id" in mol_func:
                    term_id = mol_func["id"]
                    term_label = mol_func.get("label", term_id)
                    core_function_terms.add(term_id)

                    is_from_annotations = (
                        term_id in accepted_terms
                        or term_id in new_annotation_terms
                        or term_id in proposed_replacement_terms
                    )

                    supported_by = core_func.get("supported_by", [])
                    has_support = bool(supported_by)

                    # Validate file references in supported_by
                    for j, sb in enumerate(supported_by):
                        if isinstance(sb, dict) and "reference_id" in sb:
                            validate_file_reference(
                                sb["reference_id"],
                                f"core_functions[{i}].supported_by[{j}].reference_id",
                            )

                    if not is_from_annotations and not has_support:
                        report.add_issue(
                            ValidationSeverity.ERROR,
                            f"Core function term {term_id} ({term_label}) is not from an ACCEPTED/NEW annotation and lacks supported_by references",
                            path=f"core_functions[{i}].molecular_function",
                            suggestion="Either use a term from ACCEPTED/NEW existing annotations/proposed replacements, or add supported_by references",
                        )

                    # A BIOLOGY gap on the MF aspect may mark a contested activity deliberately
                    # left out of the NEW rows. Read the core function's own gaps, and the
                    # top-level gaps only when this is the review's only core function. The
                    # gap need not be about this term, so keep the issue but lower it to
                    # INFO and drop the NEW advice.
                    candidate_gaps = list(core_func.get("knowledge_gaps") or [])
                    if len(data["core_functions"]) == 1:
                        candidate_gaps += data.get("knowledge_gaps") or []
                    has_mf_gap = any(
                        isinstance(gap, dict)
                        and isinstance(gap.get("gap_kind"), list)
                        and "BIOLOGY" in gap["gap_kind"]
                        and gap.get("dark_aspect") == "MF_DARK"
                        for gap in candidate_gaps
                    )
                    if not is_from_annotations and has_support:
                        report.add_issue(
                            ValidationSeverity.INFO if has_mf_gap else ValidationSeverity.WARNING,
                            f"Core function term {term_id} ({term_label}) is not reflected in existing_annotations block",
                            path=f"core_functions[{i}].molecular_function",
                            suggestion=(
                                "The review has an MF_DARK knowledge gap; if that gap is about this "
                                "activity, leaving it out of NEW rows is intended"
                                if has_mf_gap
                                else "Consider adding this term to existing_annotations with action: NEW if it's a novel annotation"
                            ),
                            validation_category="BestPractices",
                            check_type="core_function_molecular_function_not_in_annotations",
                        )

                # proposed_molecular_function: the core activity when GO has no term yet
                if "proposed_molecular_function" in core_func:
                    _check_proposed_molecular_function(
                        core_func, i, proposed_terms_by_name, report
                    )

                # Check locations field (should be CC terms)
                locations = core_func.get("locations", [])
                for j, location in enumerate(locations):
                    if isinstance(location, dict) and "id" in location:
                        loc_id = location["id"]
                        loc_label = location.get("label", loc_id)
                        core_function_terms.add(loc_id)

                        if loc_id in modified_terms:
                            report.add_issue(
                                ValidationSeverity.ERROR,
                                f"Location term {loc_id} ({loc_label}) was marked for MODIFY and should not be used directly",
                                path=f"core_functions[{i}].locations[{j}]",
                                suggestion="Use the proposed replacement term instead of the original term marked for modification",
                            )
                            continue

                        is_from_annotations = (
                            loc_id in accepted_terms
                            or loc_id in new_annotation_terms
                            or loc_id in proposed_replacement_terms
                        )

                        supported_by = core_func.get("supported_by", [])
                        has_support = bool(supported_by)

                        if not is_from_annotations and not has_support:
                            report.add_issue(
                                ValidationSeverity.ERROR,
                                f"Location term {loc_id} ({loc_label}) is not from an ACCEPTED/NEW annotation and the core function lacks supported_by references",
                                path=f"core_functions[{i}].locations[{j}]",
                                suggestion="Either use a location from ACCEPTED/NEW existing annotations/proposed replacements, or add supported_by references to the core function",
                            )

                        if not is_from_annotations and has_support:
                            report.add_issue(
                                ValidationSeverity.WARNING,
                                f"Location term {loc_id} ({loc_label}) is not reflected in existing_annotations block",
                                path=f"core_functions[{i}].locations[{j}]",
                                suggestion="Consider adding this term to existing_annotations with action: NEW if it's a novel annotation",
                                validation_category="BestPractices",
                                check_type="core_function_location_not_in_annotations",
                            )

                # Check directly_involved_in field (should be BP terms)
                directly_involved = core_func.get("directly_involved_in", [])
                for j, process in enumerate(directly_involved):
                    if isinstance(process, dict) and "id" in process:
                        proc_id = process["id"]
                        proc_label = process.get("label", proc_id)
                        core_function_terms.add(proc_id)

                        is_from_annotations = (
                            proc_id in accepted_terms
                            or proc_id in new_annotation_terms
                            or proc_id in proposed_replacement_terms
                        )

                        supported_by = core_func.get("supported_by", [])
                        has_support = bool(supported_by)

                        if not is_from_annotations and not has_support:
                            report.add_issue(
                                ValidationSeverity.ERROR,
                                f"Process term {proc_id} ({proc_label}) is not from an ACCEPTED/NEW annotation and the core function lacks supported_by references",
                                path=f"core_functions[{i}].directly_involved_in[{j}]",
                                suggestion="Either use a process from ACCEPTED/NEW existing annotations/proposed replacements, or add supported_by references to the core function",
                            )

                        if not is_from_annotations and has_support:
                            report.add_issue(
                                ValidationSeverity.WARNING,
                                f"Process term {proc_id} ({proc_label}) is not reflected in existing_annotations block",
                                path=f"core_functions[{i}].directly_involved_in[{j}]",
                                suggestion="Consider adding this term to existing_annotations with action: NEW if it's a novel annotation",
                                validation_category="BestPractices",
                                check_type="core_function_process_not_in_annotations",
                            )

                # Check in_complex field
                in_complex = core_func.get("in_complex")
                if isinstance(in_complex, dict) and "id" in in_complex:
                    complex_id = in_complex["id"]
                    complex_label = in_complex.get("label", complex_id)
                    core_function_terms.add(complex_id)

                    is_from_annotations = (
                        complex_id in accepted_terms
                        or complex_id in new_annotation_terms
                        or complex_id in proposed_replacement_terms
                    )

                    supported_by = core_func.get("supported_by", [])
                    has_support = bool(supported_by)

                    if not is_from_annotations and not has_support:
                        report.add_issue(
                            ValidationSeverity.ERROR,
                            f"Complex term {complex_id} ({complex_label}) is not from an ACCEPTED/NEW annotation and the core function lacks supported_by references",
                            path=f"core_functions[{i}].in_complex",
                            suggestion="Either use a complex from ACCEPTED/NEW existing annotations/proposed replacements, or add supported_by references to the core function",
                        )

                    if not is_from_annotations and has_support:
                        report.add_issue(
                            ValidationSeverity.WARNING,
                            f"Complex term {complex_id} ({complex_label}) is not reflected in existing_annotations block",
                            path=f"core_functions[{i}].in_complex",
                            suggestion="Consider adding this term to existing_annotations with action: NEW if it's a novel annotation",
                        )

    # Check for file references in existing_annotations.review.supported_by
    if "existing_annotations" in data and data["existing_annotations"]:
        for i, annotation in enumerate(data["existing_annotations"]):
            if isinstance(annotation, dict):
                review = annotation.get("review", {})
                if isinstance(review, dict):
                    supported_by_list = review.get("supported_by", [])
                    for j, sb in enumerate(supported_by_list):
                        if isinstance(sb, dict) and "reference_id" in sb:
                            validate_file_reference(
                                sb["reference_id"],
                                f"existing_annotations[{i}].review.supported_by[{j}].reference_id",
                            )

    # Match quote validation's cache root and full-text availability semantics.
    # Nested publication directories must not shadow the repository cache.
    cache_dir = publications_dir if publications_dir is not None else get_project_root() / "publications"
    # Check for ACCEPT annotations with PMIDs lacking supported_by.
    if "existing_annotations" in data and data["existing_annotations"]:
        for i, annotation in enumerate(data["existing_annotations"]):
            if isinstance(annotation, dict):
                review = annotation.get("review", {})
                if isinstance(review, dict) and review.get("action") == "ACCEPT":
                    ref_id = annotation.get("original_reference_id", "")
                    if ref_id and ref_id.startswith("PMID:"):
                        supported_by = review.get("supported_by", [])
                        if not supported_by:
                            full_text_available = cached_full_text_available(
                                ref_id, cache_dir
                            )

                            if full_text_available:
                                report.add_issue(
                                    ValidationSeverity.WARNING,
                                    f"ACCEPT annotation with {ref_id} lacks supported_by references",
                                    path=f"existing_annotations[{i}].review.supported_by",
                                    suggestion=f"Add supported_by with reference_id and supporting_text from {ref_id}",
                                )

    # Check for incomplete taxon information
    if "taxon" in data:
        taxon = data["taxon"]
        if isinstance(taxon, dict):
            if "id" in taxon and not is_ncbitaxon_curie(taxon["id"]):
                report.add_issue(
                    ValidationSeverity.ERROR,
                    "Taxon ID must be an NCBITaxon:<digits> CURIE",
                    path="taxon.id",
                    suggestion="Use the NCBI taxonomy id from the UniProt OX line, e.g. 'NCBITaxon:9606'",
                )

    # Check description length
    if "description" in data and len(str(data["description"])) < 20:
        report.add_issue(
            ValidationSeverity.WARNING,
            "Description is very short",
            path="description",
            suggestion="Provide a more detailed description of the gene",
        )

    # Validate against GOA file if enabled
    if check_goa and yaml_file is not None and "existing_annotations" in data:
        if progress_callback:
            progress_callback("Validating against GOA")
        goa_validator = GOAValidator()
        goa_result = goa_validator.validate_against_goa(yaml_file)

        if not goa_result.is_valid:
            if goa_result.error_message:
                report.add_issue(
                    ValidationSeverity.ERROR,
                    f"GOA validation: {goa_result.error_message}",
                    path="existing_annotations",
                    suggestion="Use a non-NEW review action for annotations already present in GOA, or remove the duplicate NEW entry",
                    validation_category="GOAValidator",
                    check_type="new_annotation_exists_in_goa",
                )

            if goa_result.missing_in_yaml:
                missing_count = len(goa_result.missing_in_yaml)
                missing_examples: List[str] = []
                for ann in goa_result.missing_in_yaml[:5]:
                    missing_examples.append(
                        f"{ann.go_id} ({ann.go_term}) - {ann.evidence_code} - {ann.reference}"
                    )

                if missing_count <= 5:
                    detail = ": " + "; ".join(missing_examples)
                else:
                    detail = (
                        " (showing first 5): "
                        + "; ".join(missing_examples)
                        + f" ... and {missing_count - 5} more"
                    )

                report.add_issue(
                    ValidationSeverity.ERROR,
                    f"Missing {missing_count} annotations from GOA{detail}",
                    path="existing_annotations",
                    suggestion="Review GOA file and add missing annotations or document why they were excluded",
                )

            if goa_result.missing_in_goa:
                missing_count = len(goa_result.missing_in_goa)
                extra_examples: List[str] = []
                for ann_dict in goa_result.missing_in_goa[:5]:
                    go_id = ann_dict.get("term", {}).get("id", "unknown")
                    go_label = ann_dict.get("term", {}).get("label", "unknown")
                    evidence = ann_dict.get("evidence_type", "unknown")
                    ref = ann_dict.get("original_reference_id", "unknown")
                    extra_examples.append(f"{go_id} ({go_label}) - {evidence} - {ref}")

                if missing_count <= 5:
                    detail = ": " + "; ".join(extra_examples)
                else:
                    detail = (
                        " (showing first 5): "
                        + "; ".join(extra_examples)
                        + f" ... and {missing_count - 5} more"
                    )

                report.add_issue(
                    ValidationSeverity.ERROR,
                    f"Found {missing_count} annotations not in GOA{detail}",
                    path="existing_annotations",
                    suggestion="Verify these annotations are correct or remove if not supported by GOA",
                )

            if goa_result.mismatched_evidence:
                report.add_issue(
                    ValidationSeverity.WARNING,
                    f"Found {len(goa_result.mismatched_evidence)} evidence type mismatches with GOA file",
                    path="existing_annotations",
                    suggestion="Consider updating evidence types to match GOA file",
                )


def validate_multiple_files(
    yaml_files: List[Path | str],
    schema_path: Optional[Path | str] = None,
    check_best_practices: bool = True,
    check_goa: bool = True,
    check_supporting_text: bool = True,
    show_progress: bool = False,
) -> BatchValidationReport:
    """Validate multiple gene review YAML files.

    Args:
        yaml_files: List of paths to YAML files
        schema_path: Unused (kept for backward compatibility)
        check_best_practices: Whether to check for best practices
        check_goa: Whether to validate against GOA files
        check_supporting_text: Whether to validate inherited quotes on reference findings
        show_progress: Whether to show a progress bar for multiple files

    Returns:
        BatchValidationReport with results for all files

    Example:
        >>> # Create test files
        >>> import tempfile, yaml
        >>> from pathlib import Path
        >>> files = []
        >>> for i in range(2):
        ...     data = {
        ...         "id": f"Q{i}",
        ...         "gene_symbol": f"TEST{i}",
        ...         "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        ...         "description": f"Test gene {i}"
        ...     }
        ...     with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        ...         yaml.dump(data, f)
        ...         files.append(Path(f.name))
        >>> batch_report = validate_multiple_files(files)  # doctest: +ELLIPSIS
        ...
        >>> print(f"Valid: {batch_report.valid_files}, Invalid: {batch_report.invalid_files}")
        Valid: 2, Invalid: 0
        >>> for f in files:
        ...     f.unlink()  # Clean up
    """
    batch_report = BatchValidationReport()

    if show_progress and len(yaml_files) > 1:
        from rich.progress import (
            Progress,
            SpinnerColumn,
            TextColumn,
            BarColumn,
            TaskProgressColumn,
            TimeElapsedColumn,
        )

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            TimeElapsedColumn(),
            console=None,
        ) as progress:
            main_task = progress.add_task("Validating files...", total=len(yaml_files))

            for yaml_file in yaml_files:
                yaml_file_path = Path(yaml_file)
                progress.update(
                    main_task, description=f"Validating {yaml_file_path.name}"
                )

                def step_callback(step: str):
                    progress.update(
                        main_task, description=f"{yaml_file_path.name}: {step}"
                    )

                report = validate_gene_review(
                    yaml_file_path,
                    schema_path,
                    check_best_practices,
                    check_goa,
                    check_supporting_text,
                    progress_callback=step_callback,
                )
                batch_report.reports.append(report)
                progress.advance(main_task)
    else:
        for yaml_file in yaml_files:
            yaml_file = Path(yaml_file)
            report = validate_gene_review(
                yaml_file,
                schema_path,
                check_best_practices,
                check_goa,
                check_supporting_text,
            )
            batch_report.reports.append(report)

    return batch_report


def get_validation_summary(results: Dict[str, Tuple[bool, List[str]]]) -> str:
    """Legacy function for backward compatibility.

    Args:
        results: Dictionary from old validate_multiple_files

    Returns:
        Human-readable summary string
    """
    batch_report = BatchValidationReport()

    for file_path, (is_valid, errors) in results.items():
        report = ValidationReport(file_path=Path(file_path), is_valid=is_valid)
        for error in errors:
            report.add_issue(ValidationSeverity.ERROR, error)
        batch_report.reports.append(report)

    return batch_report.summary()


def validate_rule_review(
    yaml_file: Path | str,
    schema_path: Optional[Path | str] = None,
    check_publications: bool = True,
    progress_callback: Optional[Callable] = None,
) -> ValidationReport:
    """Validate a rule review YAML file.

    Schema and reference validation are handled by the CLI tools
    invoked from the justfile.  This is a minimal stub that checks
    file existence.

    Args:
        yaml_file: Path to the YAML file to validate
        schema_path: Unused (kept for backward compatibility)
        check_publications: Unused (handled by linkml-reference-validator CLI)
        progress_callback: Optional callback function to report progress steps

    Returns:
        ValidationReport with detailed validation results

    Example:
        >>> # Example: validate_rule_review(Path("rules/reviews/ARBA00026249-review.yaml"))
    """
    yaml_file_path: Path = Path(yaml_file)
    report = ValidationReport(file_path=yaml_file_path, is_valid=True)

    if not yaml_file_path.exists():
        report.add_issue(
            ValidationSeverity.ERROR, f"File not found: {yaml_file_path}", path=None
        )

    return report
