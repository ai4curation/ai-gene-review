"""Splitting a corpus over processes must not lose a file, an error or the order."""

from pathlib import Path

import pytest

from ai_gene_review import parallel
from ai_gene_review.validation import quote_check, schema_batch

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
    with pytest.raises(Exception):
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
    assert "(1 blocking, 0 baselined); 1 unparseable file;" in output
    assert f"{len(many_files)} files" in output


@pytest.mark.parametrize("cpus", [1, 4])
def test_result_does_not_depend_on_the_worker_count(many_files, monkeypatch, capsys, cpus):
    monkeypatch.setattr(parallel.os, "cpu_count", lambda: cpus)
    assert quote_check.main([str(p) for p in many_files]) == 0
    assert f"{len(many_files)} files" in capsys.readouterr().out
