"""Online refresh validation with progressive NCBI taxonomy membership checks.

Use LTV's real LinkML plugins, retaining its strict label/binding checks. Only the
canonical NCBITaxonEnum opts out of saturation; other dynamic enums still expand
fully. Plugin instances are local to this sequential validator process. Offline
replay continues to use the unmodified LTV CLI.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from linkml.validator import Validator
from linkml.validator.loaders import default_loader_for_file
from linkml_runtime.linkml_model import EnumDefinition
from linkml_runtime.utils.schemaview import SchemaView
from linkml_term_validator.plugins import BindingValidationPlugin, DynamicEnumPlugin
from linkml_term_validator.plugins.base import BaseOntologyPlugin
from linkml_term_validator.utils import OntologyServiceUnavailableError


def progressive_taxonomy(enum: EnumDefinition) -> bool:
    """Recognize only the repository's unrestricted taxonomy binding.

    Refuse a changed definition rather than silently broadening this exception or
    falling back to full-taxonomy expansion. A renamed or additional enum rooted
    at NCBITaxon:1 also requires explicit review. The LTV definition hash still
    keys the cache, so a similarly named stale file never receives this policy.
    """
    query = enum.reachable_from
    if enum.name != "NCBITaxonEnum":
        if query and "NCBITaxon:1" in (query.source_nodes or []):
            raise ValueError(
                f"Unsupported taxonomy-root enum {enum.name!r}: NCBITaxon:1 "
                "requires the canonical NCBITaxonEnum definition for progressive "
                "refresh; refusing whole-taxonomy expansion"
            )
        return False
    if not (
        query
        and list(query.source_nodes or []) == ["NCBITaxon:1"]
        and list(query.relationship_types or []) == ["rdfs:subClassOf"]
        and query.include_self
        and not query.is_direct
        and not query.traverse_up
        and not query.source_ontology
        and not any(
            getattr(enum, key)
            for key in (
                "permissible_values",
                "include",
                "minus",
                "inherits",
                "matches",
                "concepts",
            )
        )
    ):
        raise ValueError("Unsupported NCBITaxonEnum definition for progressive refresh")
    return True


def progressive_cache_files(schemas: list[Path], cache: Path) -> set[str]:
    """Identify permitted partial files using LTV's own definition-key algorithm.

    These two private LTV helpers are deliberately isolated here; real-validator
    tests verify compatibility with the installed/pinned LTV cache format.
    """
    plugin = BindingValidationPlugin(cache_dir=cache)
    files = set()
    for schema in schemas:
        for enum in SchemaView(str(schema)).all_enums().values():
            if progressive_taxonomy(enum):
                path = plugin._get_enum_cache_file(
                    enum.name, plugin._get_enum_cache_key(enum)
                )
                files.add(path.relative_to(cache).as_posix())
    return files


class ProgressiveTaxonomyMixin(BaseOntologyPlugin):
    """Select progressive membership only for the canonical taxonomy enum."""

    def is_value_in_enum(
        self, value: str, enum_def: EnumDefinition, schema_view: Any = None
    ) -> bool:
        """Delegate the actual membership check and cache write to LTV."""
        previous = self.config.saturate_enum_caches
        if progressive_taxonomy(enum_def):
            self.config.saturate_enum_caches = False
        try:
            return super().is_value_in_enum(value, enum_def, schema_view)
        finally:
            self.config.saturate_enum_caches = previous


class RefreshBindingPlugin(ProgressiveTaxonomyMixin, BindingValidationPlugin):
    """Strict LTV binding/label validation with selective saturation."""


class RefreshDynamicEnumPlugin(ProgressiveTaxonomyMixin, DynamicEnumPlugin):
    """LTV dynamic-enum validation with selective saturation."""


def main(argv: list[str] | None = None) -> int:
    """Validate a batch, preserving the LTV output/exit contracts of coverage."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--schema", required=True, type=Path)
    parser.add_argument("--target-class", required=True)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--cache-dir", required=True, type=Path)
    args = parser.parse_args(argv)
    options = dict(
        cache_dir=args.cache_dir,
        oak_config_path=args.config,
        cache_labels=True,
        cache_enum_expansions=True,
        saturate_enum_caches=True,
        offline=False,
    )
    validator = Validator(
        schema=str(args.schema),
        validation_plugins=[
            RefreshDynamicEnumPlugin(**options),
            RefreshBindingPlugin(validate_labels=True, strict=True, **options),
        ],
    )
    failed = 0
    issues = 0
    for path in args.files:
        try:
            report = validator.validate_source(
                default_loader_for_file(path), target_class=args.target_class
            )
        except OntologyServiceUnavailableError as exc:
            print(f"Ontology service unavailable: {exc}\nTerms could not be checked.")
            return 2
        if report.results:
            failed += 1
            issues += len(report.results)
            print(
                f"\n❌ {path.name} - {len(report.results)} issue(s):"
                if len(args.files) > 1
                else f"\n❌ Validation failed with {len(report.results)} issue(s):"
            )
            for result in report.results:
                emoji = "❌" if result.severity.name == "ERROR" else "⚠️ "
                print(f"  {emoji} {result.severity.name}: {result.message}")
                for context in result.context or []:
                    print(f"      {context}")
        elif len(args.files) > 1:
            print(f"✅ {path.name}")
    if len(args.files) > 1:
        print(
            f"Summary: {failed}/{len(args.files)} files failed, {issues} total issue(s)"
            if failed
            else f"✅ All {len(args.files)} files passed validation"
        )
    elif not failed:
        print("✅ Validation passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
