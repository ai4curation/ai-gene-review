"""Batch LinkML schema validation with libyaml input parsing.

Validation remains LinkML's closed JSON Schema plugin. Only the YAML scanner
changes; source filenames, multi-document/list inputs and error exit status are
retained. Strict duplicate-key checks remain a separate CI check, as before.
Large batches are split over processes; every file is still validated and
reported in input order.
"""

from collections.abc import Iterator
from pathlib import Path
from typing import Any

import click
import yaml
from linkml.validator import Validator
from linkml.validator.loaders import YamlLoader
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml.validator.report import Severity

from ai_gene_review.validation.parallel import ordered_map
from ai_gene_review.yaml_utils import SafeLoader


class FastYamlLoader(YamlLoader):
    """LinkML's YAML instance boundaries, parsed by PyYAML's safe C loader."""

    def iter_instances(self) -> Iterator[Any]:
        with open(self.source) as stream:
            for document in yaml.load_all(stream, Loader=SafeLoader):
                if isinstance(document, list):
                    yield from document
                else:
                    yield document


#: This process's validator and target class, set by ``_prepare``.
_state: dict[str, Any] = {}


def _prepare(schema: Path, target_class: str) -> None:
    """Build the closed-schema validator once per process."""
    _state["validator"] = Validator(
        schema, validation_plugins=[JsonschemaValidationPlugin(closed=True)]
    )
    _state["target_class"] = target_class


def _validate(path: Path) -> list[tuple[bool, str]]:
    """Return ``(is_error, output line)`` for every problem in one file."""
    results = _state["validator"].iter_results_from_source(
        FastYamlLoader(path), _state["target_class"]
    )
    return [
        (
            result.severity == Severity.ERROR,
            f"[{result.severity.value}] [{path}/{result.instance_index}] {result.message}",
        )
        for result in results
    ]


@click.command()
@click.option("-s", "--schema", type=click.Path(path_type=Path), required=True)
@click.option("-C", "--target-class", required=True)
@click.argument("files", nargs=-1, type=click.Path(path_type=Path), required=True)
def cli(schema: Path, target_class: str, files: tuple[Path, ...]) -> int:
    """Validate FILES with LinkML's closed schema and safe libyaml parsing."""
    issues = 0
    failed = False
    for problems in ordered_map(_validate, files, _prepare, (schema, target_class)):
        for is_error, line in problems:
            issues += 1
            failed |= is_error
            print(line)
    if not issues:
        print("No issues found")
    return int(failed)


def main(argv: list[str] | None = None) -> int:
    return cli.main(args=argv, standalone_mode=False)


if __name__ == "__main__":
    raise SystemExit(main())
