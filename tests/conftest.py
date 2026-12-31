"""Shared test configuration and fixtures.

Provides automatic VCR cassette recording/replay for integration tests.
"""

import builtins
import os
from pathlib import Path

import pytest
import vcr

from ai_gene_review import render
from ai_gene_review.tools import backfill_record_sections
from ai_gene_review.validation import (
    local_source_text,
    quote_check,
    quote_truncation,
    source_statement_defects,
    uniprot_quote_source,
)
from tests.frozen_repo import FROZEN_REPO


CASSETTES_DIR = Path(__file__).parent / "cassettes"
WORKING_TREE_GENES = Path(__file__).resolve().parents[1] / "genes"


def pytest_addoption(parser):
    """Add --vcr-record CLI option."""
    parser.addoption(
        "--vcr-record",
        default="none",
        choices=["none", "new_episodes", "all"],
        help=(
            "VCR record mode: "
            "'none' replays existing cassettes (default), "
            "'new_episodes' records only new requests, "
            "'all' re-records everything"
        ),
    )


@pytest.fixture(autouse=True)
def _no_uniprot_http_waits(monkeypatch):
    """Keep the shared UniProt helper's pacing and back-off out of the test suite.

    Without this, any test that reaches a migrated caller pays 0.1 s of pacing
    per request, and one that strays onto a failing network pays ~30 s of
    back-off. Tests that check the waits patch ``uniprot_http._sleep`` again
    themselves, which overrides this.
    """
    from ai_gene_review import uniprot_http

    monkeypatch.setattr(uniprot_http, "_sleep", lambda _seconds: None)
    monkeypatch.setattr(uniprot_http, "MIN_INTERVAL", 0)


@pytest.fixture(autouse=True)
def _vcr_cassette(request):
    """Auto-apply VCR cassette to @pytest.mark.integration tests.

    Non-integration tests are unaffected (fixture is a no-op).
    Cassettes are stored at tests/cassettes/<module>/<test_node_name>.yaml.
    Parametrized tests get unique cassettes via pytest's node name.
    """
    marker = request.node.get_closest_marker("integration")
    if marker is None:
        yield
        return

    # Allow tests to opt out of VCR (e.g. oaklib downloads multi-GB databases)
    if request.node.get_closest_marker("vcr_skip"):
        yield
        return

    record_mode = request.config.getoption("--vcr-record")

    # Build cassette path from test module and node name
    module_name = request.node.module.__name__.rsplit(".", 1)[-1]
    # node name includes parametrize suffixes, e.g. test_foo[param1-param2]
    test_name = request.node.name
    cassette_dir = CASSETTES_DIR / module_name
    cassette_dir.mkdir(parents=True, exist_ok=True)
    cassette_path = str(cassette_dir / f"{test_name}.yaml")

    my_vcr = vcr.VCR(
        record_mode=record_mode,
        cassette_library_dir=str(cassette_dir),
        decode_compressed_response=True,
        match_on=["method", "uri", "body"],
        filter_headers=["Authorization", "X-API-Key", "Cookie"],
    )

    with my_vcr.use_cassette(cassette_path):
        yield


@pytest.fixture
def frozen_local_sources(monkeypatch):
    """Resolve ``file:`` and ``Reactome:`` quote sources in the frozen repository.

    The quote checks default to the live checkout, where refetching a record would
    change what a test reads. Any other ``project_root`` is left alone.
    """
    original = local_source_text.resolve_local_source

    def resolve(reference_id, project_root=local_source_text.PROJECT_ROOT):
        if project_root == local_source_text.PROJECT_ROOT:
            project_root = FROZEN_REPO
        return original(reference_id, project_root)

    for module in (
        local_source_text,
        backfill_record_sections,
        quote_check,
        quote_truncation,
        render,
        source_statement_defects,
        uniprot_quote_source,
    ):
        monkeypatch.setattr(module, "resolve_local_source", resolve)


@pytest.fixture
def forbid_working_tree_genes(monkeypatch):
    """Fail if the code under test reads anything under the working-tree ``genes/``.

    Benchmark generators must read gene inputs at the declared review snapshot
    commit, so an ordinary curation edit to a gene review cannot stale them.
    """

    def check(path) -> None:
        if Path(os.path.abspath(os.fspath(path))).is_relative_to(WORKING_TREE_GENES):
            raise AssertionError(f"working-tree gene file consulted: {path}")

    def guarded_method(name: str):
        original = getattr(Path, name)

        def wrapper(self, *args, **kwargs):
            check(self)
            return original(self, *args, **kwargs)

        return wrapper

    for name in ("open", "read_text", "read_bytes", "exists", "is_file", "iterdir"):
        monkeypatch.setattr(Path, name, guarded_method(name))

    def guarded_search(name: str):
        # ``REPO_ROOT.glob("genes/...")`` starts outside genes/, so check every match too.
        original = getattr(Path, name)

        def wrapper(self, *args, **kwargs):
            check(self)
            for match in original(self, *args, **kwargs):
                check(match)
                yield match

        return wrapper

    for name in ("glob", "rglob"):
        monkeypatch.setattr(Path, name, guarded_search(name))

    def guarded_listing(original):
        def wrapper(path="."):
            if isinstance(path, (str, os.PathLike)):
                check(path)
            return original(path)

        return wrapper

    monkeypatch.setattr(os, "scandir", guarded_listing(os.scandir))
    monkeypatch.setattr(os, "listdir", guarded_listing(os.listdir))

    original_open = builtins.open

    def guarded_open(file, *args, **kwargs):
        if isinstance(file, (str, os.PathLike)):
            check(file)
        return original_open(file, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", guarded_open)


@pytest.fixture
def no_network_subprocess_env(tmp_path):
    """Block and record DNS/socket attempts in Python subprocesses via audit hooks."""
    guard_dir = tmp_path / "network_guard"
    guard_dir.mkdir()
    attempted = guard_dir / "network_attempted"
    (guard_dir / "sitecustomize.py").write_text(
        "import sys\nfrom pathlib import Path\n"
        "def forbid_network(event, args):\n"
        "    if event in ('socket.connect', 'socket.getaddrinfo'):\n"
        f"        Path({str(attempted)!r}).write_text(f'{{event}} {{args!r}}')\n"
        "        raise RuntimeError('Network forbidden in offline validation test')\n"
        "sys.addaudithook(forbid_network)\n"
    )
    env = os.environ.copy()
    env["PYTHONPATH"] = str(guard_dir) + os.pathsep + env.get("PYTHONPATH", "")
    return env, attempted
