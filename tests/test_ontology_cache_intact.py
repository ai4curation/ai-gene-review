"""Offline tests for the ontology cache intactness gate; no upstream calls.

The gate runs once a week at most and only when a run resolved from empty, so
its refusal path would otherwise go years without executing. Each case here is
a way a half-finished download has been seen to leave the directory.
"""

import importlib.util
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_file(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


intact = load_file("ontology_cache_intact", ".github/scripts/ontology_cache_intact.py")


def whole_database(path: Path) -> Path:
    """A database whose page table accounts for every byte of the file.

    That identity holds in SQLite's default rollback-journal mode and not under
    WAL, where page_count reports the logical size including frames not yet
    checkpointed into the main file. Nothing here sets WAL; a later change that
    did would break this helper's invariant rather than the gate's.
    """
    con = sqlite3.connect(path)
    con.execute("create table statements (subject, predicate, object)")
    con.execute("insert into statements values ('a', 'b', 'c')")
    con.commit()
    con.close()
    return path


def test_whole_database_has_no_fault(tmp_path):
    assert intact.fault(whole_database(tmp_path / "go.db")) is None


def test_truncated_database_is_short_of_its_page_table(tmp_path):
    path = whole_database(tmp_path / "go.db")
    data = path.read_bytes()
    path.write_bytes(data[: len(data) - 100])
    reason = intact.fault(path)
    assert reason is not None
    assert "page table" in reason


def test_zero_byte_database_is_not_whole(tmp_path):
    """SQLite reads a zero-length file as a valid empty database."""
    path = tmp_path / "go.db"
    path.touch()
    reason = intact.fault(path)
    assert reason is not None
    assert "0 pages" in reason


def test_database_without_schema_is_not_whole(tmp_path):
    path = tmp_path / "go.db"
    con = sqlite3.connect(path)
    con.execute("create table statements (subject)")
    con.execute("drop table statements")
    con.commit()
    con.close()
    reason = intact.fault(path)
    assert reason is not None
    assert "schema" in reason


def test_main_passes_a_whole_set(tmp_path):
    whole_database(tmp_path / "go.db")
    whole_database(tmp_path / "chebi.db")
    assert intact.main(["ontology_cache_intact", str(tmp_path)]) == 0


def test_main_refuses_a_set_with_one_bad_database(tmp_path):
    whole_database(tmp_path / "go.db")
    (tmp_path / "chebi.db").touch()
    assert intact.main(["ontology_cache_intact", str(tmp_path)]) == 1


def test_main_refuses_an_empty_directory(tmp_path):
    assert intact.main(["ontology_cache_intact", str(tmp_path)]) == 1


def test_main_refuses_a_missing_directory(tmp_path):
    assert intact.main(["ontology_cache_intact", str(tmp_path / "absent")]) == 1


def test_file_that_is_not_a_database_is_refused(tmp_path):
    """The one shape the page table cannot catch: the header is unreadable.

    sqlite3.DatabaseError subclasses sqlite3.Error, which is what fault()
    catches; narrowing that to OperationalError would let this through.
    """
    path = tmp_path / "go.db"
    path.write_bytes(b"not a database" * 100)
    reason = intact.fault(path)
    assert reason is not None
    assert "cannot be read" in reason


def test_directory_named_like_a_database_is_refused(tmp_path):
    """find -type f would skip it and rglob matches it, so this fails closed.

    Which branch of fault() catches it is a detail of SQLite's unix VFS, not a
    property of this script: opening a directory read-only raised at connect
    here (3.45.1, 'cannot be opened (disk I/O error)') and can instead succeed
    and fail on the first pragma, giving 'cannot be read'. Either refusal is
    correct, so the assertion stays on the refusal rather than its wording.
    """
    (tmp_path / "go.db").mkdir()
    assert intact.fault(tmp_path / "go.db") is not None


def test_main_counts_a_database_in_a_subdirectory(tmp_path):
    """The workflow counts with find, which descends, so this must too."""
    nested = tmp_path / "sub"
    nested.mkdir()
    whole_database(nested / "go.db")
    assert intact.main(["ontology_cache_intact", str(tmp_path)]) == 0
