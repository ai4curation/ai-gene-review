"""Splitting a corpus over processes must not lose a file, an error or the order."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from ai_gene_review.cli import _validate_multiple_files_cli
from ai_gene_review.validation import parallel, quote_check, schema_batch

ROOT = Path(__file__).resolve().parents[1]
HISTORY_SCHEMA = ROOT / "src/ai_gene_review/schema/history.yaml"


@pytest.fixture
def many_files(tmp_path):
    """More files than MIN_ITEMS, so the batch really is split."""
    paths = [tmp_path / f"{n:04}.yaml" for n in range(parallel.MIN_ITEMS + 50)]
    for path in paths:
        path.write_text("{}\n")
    return paths


def _nothing() -> None:
    pass


def _fail_on_last(n: int) -> int:
    if n == parallel.MIN_ITEMS + 49:
        raise ValueError(f"item {n}")
    return n * 2


def test_ordered_map_keeps_order_and_raises_worker_errors():
    items = range(parallel.MIN_ITEMS + 49)
    assert list(parallel.ordered_map(_fail_on_last, items, _nothing)) == [n * 2 for n in items]
    with pytest.raises(ValueError, match=f"item {parallel.MIN_ITEMS + 49}"):
        list(parallel.ordered_map(_fail_on_last, range(parallel.MIN_ITEMS + 50), _nothing))


def test_schema_batch_reports_every_invalid_file_once(many_files, capsys):
    args = ["-s", str(HISTORY_SCHEMA), "-C", "HistoryRecord", *map(str, many_files)]
    assert schema_batch.main(args) == 1
    lines = capsys.readouterr().out.splitlines()
    reported = [p for p in many_files if any(f"[{p}/0]" in line for line in lines)]
    assert reported == many_files


def test_schema_batch_fails_on_a_malformed_file(many_files):
    many_files[-1].write_text("id: [unterminated")
    with pytest.raises(yaml.YAMLError, match=many_files[-1].name):
        schema_batch.main(
            ["-s", str(HISTORY_SCHEMA), "-C", "HistoryRecord", *map(str, many_files)]
        )


def test_quote_check_reports_bad_quote_and_malformed_file(many_files, capsys):
    many_files[0].write_text("id: [unterminated")
    many_files[-1].write_text(
        "evidence: [{reference_id: 'file:pyproject.toml', supporting_text: 'absent zzqx text'}]\n"
    )
    assert quote_check.main([str(p) for p in many_files]) == 1
    output = capsys.readouterr().out
    assert f"ERROR {many_files[0]}: not valid YAML" in output
    assert "[file:pyproject.toml] not a verbatim substring" in output
    assert "1 not found in their source" in output
    assert "; 1 unparseable file;" in output
    assert f"{len(many_files)} files" in output


def test_output_does_not_depend_on_the_worker_count(many_files, monkeypatch, capsys):
    bad = [many_files[0], many_files[125], many_files[-1]]
    for path in bad:
        path.write_text(
            f"evidence: [{{reference_id: 'file:pyproject.toml', supporting_text: 'zzqx {path.stem}'}}]\n"
        )
    outputs = []
    for workers in (1, 4):
        monkeypatch.setattr(parallel, "MAX_WORKERS", workers)
        assert quote_check.main([str(p) for p in many_files]) == 1
        outputs.append(capsys.readouterr().out)
    assert outputs[0] == outputs[1]
    positions = [outputs[0].index(str(path)) for path in bad]
    assert positions == sorted(positions)


def test_gene_review_reports_do_not_depend_on_the_worker_count(many_files, monkeypatch):
    many_files[0].write_text("id: [unterminated")
    many_files[-1].write_text("{id: P1, gene_symbol: A, existing_annotations: [{}]}\n")
    runs = []
    for workers in (1, 4):
        monkeypatch.setattr(parallel, "MAX_WORKERS", workers)
        batch = _validate_multiple_files_cli(
            many_files, ROOT / "src/ai_gene_review/schema/gene_review.yaml",
            check_best_practices=True, check_goa=False, check_references=False,
            check_schema=False, check_terms=False,
        )
        runs.append([(r.file_path, r.is_valid, [i.message for i in r.issues]) for r in batch.reports])
    assert runs[0] == runs[1]
    assert [path for path, _, _ in runs[0]] == [path.resolve() for path in many_files]
    assert not runs[0][0][1]


def _broken_initializer() -> None:
    raise RuntimeError("cannot prepare")


def test_failing_initializer_fails_instead_of_hanging():
    """Run in a subprocess, so that a hang is a failure and not a stuck suite."""
    code = (
        "from tests.test_parallel_checks import _broken_initializer, _fail_on_last\n"
        "from ai_gene_review.validation.parallel import MIN_ITEMS, ordered_map\n"
        "if __name__ == '__main__':\n"
        "    list(ordered_map(_fail_on_last, range(MIN_ITEMS), _broken_initializer))\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, timeout=60
    )
    assert result.returncode != 0
    assert "BrokenProcessPool" in result.stderr
    assert "cannot prepare" in result.stderr


@pytest.mark.parametrize("workers", [[], ["-n", "2"]], ids=["serial", "xdist"])
@pytest.mark.parametrize("target,fails", [("genes/new.txt", True), ("other.txt", False)])
def test_protected_tree_guard_works_with_and_without_xdist(tmp_path, workers, target, fails):
    """The root conftest must still fail a run whose tests write into curated data."""
    shutil.copyfile(ROOT / "conftest.py", tmp_path / "conftest.py")
    (tmp_path / "genes").mkdir()
    (tmp_path / "genes/kept.txt").write_text("kept\n")
    (tmp_path / "test_writer.py").write_text(
        f"def test_write():\n    open({str(tmp_path / target)!r}, 'w').close()\n"
    )
    for command in (["init", "-q"], ["add", "."]):
        subprocess.run(["git", *command], cwd=tmp_path, check=True)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *workers],
        cwd=tmp_path, capture_output=True, text=True, timeout=120,
    )
    assert "1 passed" in result.stdout, result.stdout + result.stderr
    assert (result.returncode != 0) is fails, result.stdout
    assert result.stdout.count("tests modified committed") == int(fails)
