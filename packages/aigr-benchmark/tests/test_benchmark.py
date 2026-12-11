"""Tests for time-split benchmark building, checks, export and scoring (no network).

Tests over the benchmarks committed in ai-gene-review are in that repository's
``tests/test_benchmark_committed.py``.
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

import pytest
import yaml
from typer.testing import CliRunner

from aigr_benchmark.build import (
    add_decoys,
    collapse_rows,
    control_items,
    control_target,
    goa_candidates,
    make_item,
    review_targets,
)
from aigr_benchmark import knowledge
from aigr_benchmark.checks import (
    Context,
    homolog_leakage,
    knowledge_category,
    near_duplicate,
    novelty,
    opposite_polarity_current,
    prior_prediction,
    run_checks,
    SCHEMA,
    validate_schema,
)
from aigr_benchmark.cli import benchmark_app
from aigr_benchmark.importers import peptalk as peptalk_importer
from aigr_benchmark.importers import reviews as reviews_importer
from aigr_benchmark.predictions import read_prediction_set, verdicts
from aigr_benchmark.run import export, score, score_markdown
from aigr_benchmark.sources import (
    Annotation,
    InformationContent,
    Ontology,
    by_protein,
)


#: The installed package folder, which holds the schema and generated models.
PACKAGE = SCHEMA.parents[1]

# root F -> kinase -> {ser kinase, tyr kinase}; obsolete old kinase replaced by ser kinase
OBO = """
[Term]
id: GO:0003674
name: molecular_function
namespace: molecular_function

[Term]
id: GO:0004672
name: protein kinase activity
namespace: molecular_function
is_a: GO:0003674

[Term]
id: GO:0106310
name: protein serine kinase activity
namespace: molecular_function
is_a: GO:0004672

[Term]
id: GO:0004713
name: protein tyrosine kinase activity
namespace: molecular_function
is_a: GO:0004672

[Term]
id: GO:0000001
name: old kinase
namespace: molecular_function
is_obsolete: true
replaced_by: GO:0106310

[Term]
id: GO:0005575
name: cellular_component
namespace: cellular_component

[Term]
id: GO:0005634
name: nucleus
namespace: cellular_component
is_a: GO:0005575
"""


def gaf(
    protein: str,
    term: str,
    evidence: str,
    reference: str = "PMID:1",
    aspect: str = "F",
    qualifier: str = "enables",
    date: str = "20260101",
) -> Annotation:
    """Build an Annotation through the GAF parser."""
    acc = protein.split(":", 1)[1]
    line = "\t".join(
        [
            "UniProtKB",
            acc,
            f"G{acc}",
            qualifier,
            term,
            reference,
            evidence,
            "",
            aspect,
            f"protein {acc}",
            "",
            "protein",
            "taxon:9606",
            date,
            "UniProt",
        ]
    )
    return Annotation.from_gaf_line(line)


@pytest.fixture
def ctx() -> Context:
    """Baseline and current releases over the toy ontology."""
    onto = Ontology.parse(OBO.splitlines())
    baseline = [
        gaf("UniProtKB:P1", "GO:0004672", "IDA"),  # P1 knows kinase (general)
        gaf("UniProtKB:P2", "GO:0000001", "IDA"),  # P2 knows obsolete -> ser kinase
        gaf("UniProtKB:P3", "GO:0004713", "IBA"),  # P3 predicted tyr kinase only
        gaf("UniProtKB:P4", "GO:0106310", "IDA"),  # P4 homolog of P5
        gaf("UniProtKB:P6", "GO:0005634", "IDA", aspect="C"),  # P6 knows a CC term only
    ]
    current = baseline + [
        gaf("UniProtKB:P1", "GO:0106310", "IDA", "PMID:10"),
        gaf("UniProtKB:P1", "GO:0106310", "IMP", "PMID:11"),
        gaf("UniProtKB:P2", "GO:0106310", "EXP", "PMID:12"),
        gaf("UniProtKB:P3", "GO:0004713", "IDA", "PMID:13"),
        gaf("UniProtKB:P5", "GO:0106310", "IDA", "PMID:14"),
        gaf("UniProtKB:P6", "GO:0004672", "IDA", "PMID:15", qualifier="NOT|enables"),
        gaf("UniProtKB:P7", "GO:0004713", "IEA", "GO_REF:0000002"),
    ]
    base = by_protein(baseline)
    experimental = {
        p: {a.term for a in rows if a.experimental} for p, rows in base.items()
    }
    return Context(
        ontology=onto,
        baseline=base,
        current=by_protein(current),
        ic=InformationContent.from_terms(onto, experimental),
        subfamily={
            "UniProtKB:P1": "PTHR2:SF1",
            "UniProtKB:P6": "PTHR2:SF1",
            "UniProtKB:P3": "PTHR3:SF1",
            "UniProtKB:P4": "PTHR1:SF1",
            "UniProtKB:P5": "PTHR1:SF1",
        },
        cutoff="2025-06-01",
        excluded_terms=frozenset({"GO:0003674", "GO:0005575"}),
    )


@pytest.mark.parametrize(
    "protein,term,negated,status",
    [
        ("UniProtKB:P1", "GO:0106310", False, "PASS"),  # baseline only has the ancestor
        ("UniProtKB:P1", "GO:0004672", False, "FAIL"),  # exact term known
        ("UniProtKB:P2", "GO:0106310", False, "FAIL"),  # known through an obsolete id
        ("UniProtKB:P2", "GO:0004672", False, "FAIL"),  # descendant known
        ("UniProtKB:P3", "GO:0004713", False, "PASS"),  # only IBA at baseline
        ("UniProtKB:P6", "GO:0004672", True, "PASS"),  # NOT target, no baseline NOT
    ],
)
def test_novelty(
    ctx: Context, protein: str, term: str, negated: bool, status: str
) -> None:
    assert novelty(ctx, protein, term, negated)["status"] == status


def test_prior_prediction_homolog_and_difficulty(ctx: Context) -> None:
    assert prior_prediction(ctx, "UniProtKB:P3", "GO:0004713")["status"] == "WARN"
    assert homolog_leakage(ctx, "UniProtKB:P5", "GO:0106310")["status"] == "WARN"
    assert homolog_leakage(ctx, "UniProtKB:P1", "GO:0106310")["status"] == "PASS"
    target = {"term": {"id": "GO:0004713"}, "aspect": "F"}
    knowledge.measure_target(ctx, "UniProtKB:P3", target, SPEC)
    assert target["difficulty"] == "EASY"
    assert target["difficulty_basis"] == ["E1 predicted on the protein: IBA GO:0004713 (EXACT)"]


def test_near_duplicate_uses_lin(ctx: Context) -> None:
    ctx.near_duplicate_threshold = 0.5
    r = near_duplicate(ctx, "UniProtKB:P1", "GO:0106310")
    assert "GO:0004672" in r["message"]
    assert r["status"] == (
        "WARN" if ctx.ic.lin("GO:0004672", "GO:0106310") >= 0.5 else "PASS"
    )


@pytest.mark.parametrize(
    "protein,aspect,category",
    [
        ("UniProtKB:P5", "F", "NO_KNOWLEDGE"),
        ("UniProtKB:P6", "F", "LIMITED_KNOWLEDGE"),
        ("UniProtKB:P1", "F", "PARTIAL_KNOWLEDGE"),
    ],
)
def test_knowledge_category(
    ctx: Context, protein: str, aspect: str, category: str
) -> None:
    assert knowledge_category(ctx, protein, aspect) == category


SPEC = {
    "id": "toy",
    "title": "Toy",
    "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens", "gaf_code": "HUMAN"},
    "cutoff_date": "2025-06-01",
    "baseline_release": "2025-06-01",
    "current_release": "2026-08-05",
    "size": 4,
    "include_negated": True,
    "decoys_per_item": 1,
    "seed": 1,
    "conditions": [
        {"name": "blind", "context": "BLIND", "shuffle_control": True},
        {"name": "agent-review", "context": "AGENT_REVIEW"},
    ],
    "predictors": [
        {"name": "peptalk:m1", "model": "m1", "model_training_cutoff": "2025-01-01"},
        {"name": "ai-gene-review:m1"},
        {"name": "ai-gene-review"},
        {"name": "deepgo"},
    ],
}


def test_candidates_filter_evidence_novelty_and_negation(ctx: Context) -> None:
    candidates = goa_candidates(ctx, SPEC)
    assert sorted(candidates) == [
        "UniProtKB:P1",
        "UniProtKB:P3",
        "UniProtKB:P5",
        "UniProtKB:P6",
    ]
    no_not = goa_candidates(ctx, {**SPEC, "include_negated": False})
    assert "UniProtKB:P6" not in no_not
    dates = {"10": "2026-01-01", "11": "2025-07-01"}
    targets = collapse_rows(ctx, candidates["UniProtKB:P1"], dates)
    assert len(targets) == 1
    # earliest-published reference represents the target; all are kept
    assert targets[0]["reference"] == "PMID:11"
    assert targets[0]["supporting_references"] == ["PMID:10", "PMID:11"]


def build_items(ctx: Context, tmp_path: Path) -> list[dict]:
    """Items for every candidate, with decoys and a sequence, as the builder makes them."""
    rng = random.Random(1)
    items = []
    for protein, rows in sorted(goa_candidates(ctx, SPEC).items()):
        item = make_item(
            ctx,
            SPEC,
            protein,
            rows[0].symbol,
            rows[0].name,
            collapse_rows(ctx, rows, {}),
            [],
            rng,
            tmp_path,
        )
        item.update(
            {
                "entry_name": f"{rows[0].symbol}_HUMAN",
                "sequence": "MKVL",
                "sequence_version": 1,
            }
        )
        items.append(item)
    knowledge.measure_items(ctx, SPEC, items, literature=False, uniprot=False)
    add_decoys(ctx, SPEC, items, rng)
    return items


def toy_benchmark(ctx: Context, tmp_path: Path) -> dict:
    return {
        "id": "toy",
        "title": "Toy",
        "created": "2026-11-25",
        "spec": SPEC,
        "sources": [],
        "items": build_items(ctx, tmp_path),
    }


def test_decoys_are_unrelated_to_current_annotations(
    ctx: Context, tmp_path: Path
) -> None:
    items = build_items(ctx, tmp_path)
    for item in items:
        for decoy in item.get("decoys", []):
            term = decoy["term"]["id"]
            for a in ctx.current[item["protein"]]:
                assert term not in ctx.ontology.ancestors(ctx.ontology.resolve(a.term))
                assert ctx.ontology.resolve(a.term) not in ctx.ontology.ancestors(term)


def test_run_checks_report_validates(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    assert validate_schema(benchmark, "Benchmark") == []
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    assert validate_schema(report, "CheckReport") == []
    statuses = {(r["check"], r.get("item_id"), r["status"]) for r in report["results"]}
    assert ("novelty", "toy-P1", "PASS") in statuses
    assert ("prior_prediction", "toy-P3", "WARN") in statuses
    failed = sum(s["failed"] for s in report["summary"])
    assert failed == 0


def test_check_catches_hand_edited_old_target(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    item = next(i for i in benchmark["items"] if i["protein"] == "UniProtKB:P1")
    item["target_annotations"][0]["term"] = {
        "id": "GO:0004672",
        "label": "protein kinase activity",
    }
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    assert any(
        r["check"] == "novelty" and r["status"] == "FAIL" for r in report["results"]
    )


def test_export_writes_generic_claims(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    written, skipped = export(benchmark, ctx, tmp_path / "inputs")
    assert skipped == []
    assert (
        (tmp_path / "inputs" / "toy.fasta").read_text().startswith(">sp|P1|GP1_HUMAN")
    )
    assert (tmp_path / "inputs" / "baseline-goa" / "P1-goa.tsv") in written
    claimset = yaml.safe_load((tmp_path / "inputs" / "toy-claims.yaml").read_text())
    assert validate_schema(claimset, "ClaimSet") == []
    # a claim never reveals whether its term is a target, NOT target or decoy
    assert all("role" not in c and "negated" not in c for c in claimset["claims"])
    asked = {
        (i["id"], t["term"]["id"])
        for i in benchmark["items"]
        for t in i["target_annotations"] + i.get("decoys", [])
    }
    assert {(c["item_id"], c["term"]["id"]) for c in claimset["claims"]} == asked


PEPTALK_RECORDS: list[dict] = [
    {
        "uid": "u1",
        "id": "sp|P1|GP1_HUMAN",
        "task": "ask-function",
        "context": "blind",
        "model": "m1",
        "condition": "real",
        "params": {"term": "GO:0106310"},
        "answer": {"verdict": "yes", "reason": "kinase domain"},
        "cost_usd": 0.01,
    },
    {
        "uid": "u2",
        "id": "sp|P1|GP1_HUMAN",
        "task": "ask-function",
        "context": "blind",
        "model": "m1",
        "condition": "shuffled",
        "params": {"term": "GO:0106310"},
        "answer": "{'verdict': 'no'}",
    },
    {
        "uid": "u3",
        "id": "sp|P6|GP6_HUMAN",
        "task": "ask-function",
        "context": "blind",
        "model": "m1",
        "condition": "real",
        "params": {"term": "GO:0004672"},
        "answer": {"verdict": None},
    },
]


def test_peptalk_importer_and_score(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    records = [(tmp_path / "blind.jsonl", r) for r in PEPTALK_RECORDS]
    predictions = peptalk_importer.predictions(benchmark, records)
    assert (
        validate_schema(
            {"benchmark_id": "toy", "predictions": predictions}, "PredictionSet"
        )
        == []
    )
    assert {p["predictor"] for p in predictions} == {"peptalk:m1"}
    assert [p["sequence_control"] for p in predictions] == [
        "NATIVE",
        "SHUFFLED",
        "NATIVE",
    ]
    report = score(benchmark, verdicts(benchmark, predictions), ["stub"])
    assert validate_schema(report, "ScoreReport") == []
    rows = {(r["condition"], r["role"]): r for r in report["condition_scores"]}
    assert rows[("blind", "TARGET")]["n_yes"] == 1
    assert rows[("blind", "SHUFFLED_TARGET")]["n_no"] == 1
    assert rows[("blind", "NEGATED_TARGET")]["n_missing"] == 1
    assert {r["predictor"] for r in report["condition_scores"]} == {"peptalk:m1"}


def test_peptalk_claims_tsv_round_trip(ctx: Context, tmp_path: Path) -> None:
    from aigr_benchmark.predictions import claims

    benchmark = toy_benchmark(ctx, tmp_path)
    lines = peptalk_importer.claims_tsv(claims(benchmark["items"])).splitlines()
    assert lines[0].split("\t") == [
        "id",
        "task",
        "term",
        "label",
        "position",
        "residue",
    ]
    assert len(lines) - 1 == len(claims(benchmark["items"]))


def test_predictions_on_unknown_claims_are_rejected(
    ctx: Context, tmp_path: Path
) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    bad = {
        "item_id": "toy-P1",
        "term": "GO:0005634",
        "predictor": "x",
        "condition": "c",
    }
    with pytest.raises(ValueError, match="matches no claim"):
        verdicts(benchmark, [bad])


@pytest.mark.parametrize(
    "prediction,threshold,expected",
    [
        ({"verdict": "no", "score": 0.9}, 0.5, "no"),  # an explicit verdict wins
        ({"score": 0.9}, None, "missing"),  # a bare score needs a threshold
        ({"score": 0.9}, 0.5, "yes"),
        ({"score": 0.1}, 0.5, "no"),
    ],
)
def test_score_only_predictions(
    ctx: Context,
    tmp_path: Path,
    prediction: dict,
    threshold: float | None,
    expected: str,
) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    record = {
        "item_id": "toy-P1",
        "claim_id": "toy-P1/GO:0106310",
        "predictor": "deepgo",
        "condition": "blind",
        **prediction,
    }
    assert verdicts(benchmark, [record], threshold) == {
        ("blind", "deepgo", "toy-P1", "GO:0106310"): expected
    }


@pytest.mark.parametrize(
    "overrides, message",
    [
        ({"claim_id": "other/GO:0106310"}, "claim_id"),
        ({"claim_id": "toy-P1/GO:2"}, "claim_id"),
        ({"term": None, "claim_id": "missing-separator"}, "claim_id"),
        ({"term": None}, "claim_id or term"),
        ({"condition": "blnid"}, "unknown condition"),
        ({"context": "FULL"}, "disagrees with condition"),
    ],
)
def test_prediction_identifiers(ctx, tmp_path, overrides, message):
    benchmark = toy_benchmark(ctx, tmp_path)
    record = {
        "item_id": "toy-P1",
        "term": "GO:0106310",
        "condition": "blind",
        "predictor": "deepgo",
        **overrides,
    }
    with pytest.raises(ValueError, match=message):
        verdicts(benchmark, [record])


def test_prediction_needs_term_or_claim_in_schema():
    record = {
        "item_id": "x",
        "condition": "blind",
        "predictor": "test",
        "verdict": "yes",
    }
    assert validate_schema(record, "Prediction")
    assert validate_schema({"predictions": [record]}, "PredictionSet")


def test_undeclared_predictors_are_reported(ctx, tmp_path, caplog):
    benchmark = toy_benchmark(ctx, tmp_path)
    benchmark["spec"] = {
        k: v for k, v in benchmark["spec"].items() if k != "predictors"
    }
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    assert (
        next(r for r in report["summary"] if r["check"] == "reference_recency")["info"]
        == 1
    )
    record = {
        "item_id": "toy-P1",
        "term": "GO:0106310",
        "condition": "blind",
        "predictor": "new",
    }
    assert verdicts(benchmark, [record])
    benchmark["spec"] = SPEC
    assert verdicts(benchmark, [record])
    assert "Predictor 'new' is absent from the spec" in caplog.text


def test_peptalk_unknown_context(ctx, tmp_path):
    benchmark = toy_benchmark(ctx, tmp_path)
    with pytest.raises(ValueError, match="no declared condition"):
        peptalk_importer.predictions(
            benchmark,
            [(tmp_path / "run", {**PEPTALK_RECORDS[0], "context": "organism"})],
        )


def test_score_checks_each_yaml_input(ctx, tmp_path):
    benchmark = toy_benchmark(ctx, tmp_path)
    bench_file = tmp_path / "toy.yaml"
    bench_file.write_text(yaml.safe_dump(benchmark))
    path = tmp_path / "run.yaml"
    document = """benchmark_id: toy
predictions:
  - item_id: toy-P1
    term: GO:0106310
    prediction_date: 2026-11-26
    condition: blind
    predictor: deepgo
    verdict: "yes"
"""
    path.write_text(document)
    runner = CliRunner()
    args = ["score", str(bench_file), "-p", str(path)]
    assert runner.invoke(benchmark_app, args).exit_code == 0
    for args_, content, error in [
        (args + ["-p", str(path)], document, "duplicate prediction"),
        (args, document + document.split("predictions:\n")[1], "duplicate prediction"),
        (
            args,
            document.replace("benchmark_id: toy", "benchmark_id: other"),
            "benchmark_id",
        ),
        (args, bench_file.read_text(), "expected a PredictionSet"),
    ]:
        path.write_text(content)
        result = runner.invoke(benchmark_app, args_)
        assert result.exit_code != 0
        assert error in result.output


@pytest.mark.parametrize("suffix", [".jsonl", ".yaml"])
def test_import_and_score_cli(ctx: Context, tmp_path: Path, suffix: str) -> None:
    """End to end through the CLI: native peptalk output -> predictions -> scores."""
    benchmark = toy_benchmark(ctx, tmp_path)
    bench_file = tmp_path / "toy.yaml"
    bench_file.write_text(yaml.safe_dump(benchmark))
    native = tmp_path / "blind.jsonl"
    native.write_text("".join(json.dumps(r) + "\n" for r in PEPTALK_RECORDS))
    out = tmp_path / f"blind-peptalk-m1{suffix}"
    runner = CliRunner()
    result = runner.invoke(
        benchmark_app,
        ["import", str(bench_file), str(native), "--from", "peptalk", "-o", str(out)],
    )
    assert result.exit_code == 0, result.output
    assert len(read_prediction_set(out)["predictions"]) == 3
    result = runner.invoke(
        benchmark_app, ["validate", str(out), "--class", "PredictionSet"]
    )
    assert result.exit_code == 0, result.output
    result = runner.invoke(benchmark_app, ["score", str(bench_file), "-p", str(out)])
    assert result.exit_code == 0, result.output
    report = yaml.safe_load((tmp_path / "toy-scores.yaml").read_text())
    assert report["inputs"][0].startswith(str(out))


def write_review(genes: Path, acc: str, symbol: str, rows: list[dict]) -> Path:
    path = genes / "human" / symbol / f"{symbol}-ai-review.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(
        yaml.safe_dump({"id": acc, "gene_symbol": symbol, "existing_annotations": rows})
    )
    return path


def test_review_derived_targets_and_review_verdicts(
    ctx: Context, tmp_path: Path
) -> None:
    rows = [
        {
            "term": {"id": "GO:0106310"},
            "evidence_type": "IDA",
            "original_reference_id": "PMID:10",
            "review": {"action": "ACCEPT"},
        },
        {
            "term": {"id": "GO:0004672"},
            "evidence_type": "IDA",
            "original_reference_id": "PMID:1",
            "review": {"action": "ACCEPT"},
        },  # known at baseline: not new
        {
            "term": {"id": "GO:0004713"},
            "evidence_type": "IEA",
            "original_reference_id": "GO_REF:1",
            "review": {"action": "REMOVE"},
        },
    ]
    path = write_review(tmp_path, "P1", "GP1", rows)
    targets = review_targets(ctx, SPEC, yaml.safe_load(path.read_text()), path)
    assert [t["term"]["id"] for t in targets] == ["GO:0106310"]
    benchmark = toy_benchmark(ctx, tmp_path)
    predictions = reviews_importer.predictions(
        benchmark, ctx, tmp_path, "agent-review", "ai-gene-review:m1", "m1"
    )
    assert (
        validate_schema(
            {"benchmark_id": "toy", "predictions": predictions}, "PredictionSet"
        )
        == []
    )
    found = verdicts(benchmark, predictions)
    assert found[("agent-review", "ai-gene-review:m1", "toy-P1", "GO:0106310")] == "yes"
    decoys = {
        (item["id"], d["term"]["id"])
        for item in benchmark["items"]
        for d in item.get("decoys", [])
    }
    # a review is never asked about decoys, so it makes no prediction on them
    assert not {(p["item_id"], p["term"]) for p in predictions} & decoys


def test_review_verdicts_count_modify_replacements(
    ctx: Context, tmp_path: Path
) -> None:
    rows = [
        {
            "term": {"id": "GO:0004672"},
            "evidence_type": "IEA",
            "original_reference_id": "GO_REF:1",
            "review": {
                "action": "MODIFY",
                "proposed_replacement_terms": [{"id": "GO:0106310"}],
            },
        }
    ]
    write_review(tmp_path, "P1", "GP1", rows)
    benchmark = toy_benchmark(ctx, tmp_path)
    predictions = reviews_importer.predictions(
        benchmark, ctx, tmp_path, "agent-review", "ai-gene-review"
    )
    assert (
        verdicts(benchmark, predictions)[
            ("agent-review", "ai-gene-review", "toy-P1", "GO:0106310")
        ]
        == "yes"
    )


def test_date_filter_drops_targets_with_any_old_reference(
    ctx: Context, tmp_path: Path
) -> None:
    from aigr_benchmark.build import date_filtered

    (tmp_path / "pubmed-earliest-dates.json").write_text(
        json.dumps(
            {
                "10": "2026-01-01",
                "11": "2020-01-01",
                "12": "2026-02-01",
                "13": "2026-02-01",
                "14": "2026-02-01",
                "15": "2026-02-01",
            }
        )
    )
    kept = date_filtered(goa_candidates(ctx, SPEC), "2025-06-01", tmp_path)
    # P1's ser-kinase target has PMID:11 from 2020, so the whole target goes
    assert "UniProtKB:P1" not in kept
    assert "UniProtKB:P5" in kept


def test_uniprot_stream_cache_is_keyed_by_query(tmp_path: Path) -> None:
    from aigr_benchmark.sources import uniprot_stream

    folder = tmp_path / "uniprot"
    folder.mkdir()
    import hashlib

    for query, accession in (("q1", "P1"), ("q2", "P2")):
        key = hashlib.sha256(f"{query}\tf".encode()).hexdigest()[:12]
        (folder / f"feat-{key}.tsv").write_text(f"Entry\n{accession}\n")
        (folder / f"feat-{key}.release").write_text("2026_04")
    assert uniprot_stream("q1", "f", tmp_path, "feat")[0] == [{"Entry": "P1"}]
    assert uniprot_stream("q2", "f", tmp_path, "feat")[0] == [{"Entry": "P2"}]


def test_homolog_check_without_other_members_is_info(ctx: Context) -> None:
    # P3 is alone in its subfamily, P7 has none: nothing to check either way
    assert homolog_leakage(ctx, "UniProtKB:P3", "GO:0004713")["status"] == "INFO"
    assert homolog_leakage(ctx, "UniProtKB:P7", "GO:0004713")["status"] == "INFO"


def test_decoys_follow_target_aspects(ctx: Context) -> None:
    from aigr_benchmark.build import aspect_matched

    item = {"target_annotations": [{"aspect": "C"}]}
    eligible = [("GO:0004713", "a"), ("GO:0005634", "b")]
    assert aspect_matched(ctx, item, eligible, 1, random.Random(0)) == [
        ("GO:0005634", "b")
    ]


@pytest.mark.parametrize(
    "generator,committed",
    [
        ("gen-json-schema", PACKAGE / "schema" / "benchmark.schema.json"),
        ("gen-pydantic", PACKAGE / "datamodel" / "benchmark_model.py"),
    ],
)
def test_generated_benchmark_models_are_current(generator: str, committed: Path) -> None:
    """Regenerate with `just gen-benchmark-models` after editing schema/benchmark.yaml."""
    import shutil
    import subprocess

    pytest.importorskip("linkml", reason="LinkML is a dev dependency")
    exe = shutil.which(generator)
    assert exe, f"{generator} not installed"
    out = subprocess.run(
        [exe, str(SCHEMA.relative_to(PACKAGE.parent))],
        cwd=PACKAGE.parent,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert out == committed.read_text()


@pytest.mark.parametrize(
    "target_class,document",
    [
        ("CheckResult", {"check": "novelty", "status": "PASS", "message": "ok"}),
        ("CheckResult", {"check": "novelty", "status": "MAYBE", "message": "ok"}),
        ("CheckResult", {"check": "novelty", "status": "PASS"}),
        ("CheckResult", {"check": "novelty", "status": "PASS", "message": "ok", "extra": 1}),
        ("Prediction", {"item_id": "B-P1", "predictor": "p", "condition": "blind"}),
        ("PredictionSet", {"predictions": [{"item_id": "B-P1", "verdict": "maybe"}]}),
    ],
)
def test_validate_schema_matches_linkml(target_class: str, document: dict) -> None:
    """The bundled JSON Schema gives the errors LinkML's closed validator gives.

    Only their order may differ: the committed JSON Schema has sorted keys.
    """
    pytest.importorskip("linkml", reason="LinkML is a dev dependency")
    from linkml.validator import Validator
    from linkml.validator.plugins import JsonschemaValidationPlugin

    validator = Validator(
        str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)]
    )
    expected = [r.message for r in validator.validate(document, target_class).results]
    assert sorted(validate_schema(document, target_class)) == sorted(expected)


def test_validate_schema_rejects_unknown_class() -> None:
    with pytest.raises(ValueError, match="not a class"):
        validate_schema({}, "NoSuchClass")


def test_cli_entry_point_help() -> None:
    result = CliRunner().invoke(benchmark_app, ["--help"])
    assert result.exit_code == 0
    for command in ("build", "check", "export", "import", "score", "validate"):
        assert command in result.output


# --- prior-knowledge measures ------------------------------------------------


@pytest.mark.parametrize(
    "rows,target,group,relation",
    [
        ([("GO:0004713", "IBA")], "GO:0004713", "iba", "EXACT"),
        ([("GO:0106310", "IEA")], "GO:0004672", "iea", "DESCENDANT"),
        ([("GO:0004672", "ISO")], "GO:0106310", "iss", "ANCESTOR"),
        ([("GO:0003674", "IEA")], "GO:0106310", "iea", "NONE"),  # a root is not an ancestor match
        ([("GO:0000001", "IEA")], "GO:0004672", "iea", "DESCENDANT"),  # obsolete id resolved
    ],
)
def test_predicted_relations(
    ctx: Context, rows: list, target: str, group: str, relation: str
) -> None:
    ctx.baseline["UniProtKB:Q1"] = [gaf("UniProtKB:Q1", t, code) for t, code in rows]
    measure = knowledge.predicted(ctx, "UniProtKB:Q1", target)
    assert measure[group]["relation"] == relation
    assert measure["best"]["relation"] == relation
    others = {"iba", "iea", "iss"} - {group}
    assert all(measure[g] == {"relation": "NONE"} for g in others)


def test_experimental_measure_and_legacy_label(ctx: Context) -> None:
    measure = knowledge.experimental(ctx, "UniProtKB:P1", "GO:0106310", "F")
    assert measure["n_terms_same_aspect"] == 1
    assert measure["n_terms_other_aspects"] == 0
    assert measure["closest_term"]["id"] == "GO:0004672"
    assert measure["closest_relation"] == "ANCESTOR"
    assert knowledge.cafa_knowledge_category(measure) == "PARTIAL_KNOWLEDGE"
    # P6 knows only a CC term: LIMITED for an MF target
    p6 = knowledge.experimental(ctx, "UniProtKB:P6", "GO:0004672", "F")
    assert (p6["n_terms_same_aspect"], p6["n_terms_other_aspects"]) == (0, 1)
    assert "closest_term" not in p6


def cross_species_context(ctx: Context) -> Context:
    """P5 (human) with a mouse homolog in its subfamily and a fly one elsewhere in the family."""
    ctx.subfamily = {
        "UniProtKB:P5": "PTHR1:SF1",
        "UniProtKB:M1": "PTHR1:SF1",
        "UniProtKB:F1": "PTHR1:SF9",
    }
    ctx.taxa = {
        "UniProtKB:P5": "NCBITaxon:9606",
        "UniProtKB:M1": "NCBITaxon:10090",
        "UniProtKB:F1": "NCBITaxon:7227",
    }
    ctx.baseline["UniProtKB:F1"] = [gaf("UniProtKB:F1", "GO:0106310", "IMP")]
    ctx._families.clear()
    return ctx


def test_homolog_measure_reads_other_species_and_the_family(ctx: Context) -> None:
    ctx = cross_species_context(ctx)
    family = knowledge.homolog(ctx, "UniProtKB:P5", "GO:0106310")
    assert family["level"] == "FAMILY"
    assert family["closest_homolog"] == "UniProtKB:F1"
    assert family["closest_homolog_taxon"] == "NCBITaxon:7227"
    assert (family["n_subfamily_members"], family["n_family_members"]) == (1, 2)
    ctx.baseline["UniProtKB:M1"] = [gaf("UniProtKB:M1", "GO:0106310", "IDA")]
    sub = knowledge.homolog(ctx, "UniProtKB:P5", "GO:0106310")
    assert sub["level"] == "SUBFAMILY"
    assert sub["closest_homolog"] == "UniProtKB:M1"
    assert sub["n_family_homologs_with_term"] == 2
    assert homolog_leakage(ctx, "UniProtKB:P5", "GO:0106310")["status"] == "WARN"
    assert knowledge.homolog(ctx, "UniProtKB:P5", "GO:0004713")["level"] == "NONE"


def test_difficulty_rules_from_measures(ctx: Context) -> None:
    ctx = cross_species_context(ctx)
    target = {"term": {"id": "GO:0106310"}, "aspect": "F"}
    knowledge.measure_target(ctx, "UniProtKB:P5", target, SPEC)
    assert target["difficulty"] == "MEDIUM"
    assert target["difficulty_basis"] == ["M3 family homolog UniProtKB:F1"]
    assert target["cafa_knowledge_category"] == "NO_KNOWLEDGE"


def test_homolog_index_maps_model_organism_ids(tmp_path: Path) -> None:
    from aigr_benchmark.sources import HOMOLOG_SOURCES, HomologIndex, Member

    mouse = HOMOLOG_SOURCES["NCBITaxon:10090"]
    index = HomologIndex("2025-06-01", tmp_path, "NCBITaxon:9606", [mouse])
    row = gaf("UniProtKB:X", "GO:0106310", "IDA")
    mgi_row = Annotation(**{**row.__dict__, "protein": "MGI:MGI:87986"})
    index.loaded["NCBITaxon:10090"] = (mouse, tmp_path / "mgi.gaf.gz", "u", False)
    index._rows["NCBITaxon:10090"] = {"MGI:MGI:87986": [mgi_row]}
    member = Member("UniProtKB:P31750", "NCBITaxon:10090", "PTHR1:SF1", (("xref_mgi", "MGI:87986"),))
    assert index.rows(member) == [mgi_row]
    assert index.covered == {"NCBITaxon:9606", "NCBITaxon:10090"}
    other = Member("UniProtKB:Z", "NCBITaxon:7227", "PTHR1:SF1")
    index.families["PTHR1"] = [member, other]
    assert index.members("PTHR1") == [member]  # fly not read, so not counted


def test_text_measure_and_literature(ctx: Context) -> None:
    target = {"term": {"id": "GO:0004672", "label": "protein kinase activity"}, "reference_date": "2025-09-01"}
    entry = "CC   -!- FUNCTION: Has protein kinase\nCC       activity.\n"
    measure = knowledge.text(entry, target, "2025-06-01", "P1", None)
    assert measure == {"entry_available": True, "in_current_go_lines": False, "label_in_current_text": True}
    lit = knowledge.target_literature(target, SPEC)
    assert lit["before_baseline"] is False
    assert lit["cutoffs"] == [{"predictor": "peptalk:m1", "cutoff": "2025-01-01", "before_cutoff": False}]


def test_strata_filters_and_counts(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    dark: dict[str, Any] = {
        "name": "dark",
        "conditions": [
            {"measure": "target.prior_knowledge.experimental.n_terms_same_aspect", "operator": "EQUALS", "value": "0"},
            {"measure": "target.prior_knowledge.predicted.iba.relation", "operator": "EQUALS", "value": "NONE"},
        ],
    }
    benchmark["spec"] = {**SPEC, "strata": [dark], "stratify_by": ["target.difficulty", "target.cafa_knowledge_category"]}
    members = {
        i["protein"]
        for i in benchmark["items"]
        for t in i["target_annotations"]
        if knowledge.in_stratum(dark, t, i)
    }
    # P3 had an IBA and P1 experimental MF; P5 and P6 knew nothing themselves
    assert members == {"UniProtKB:P5", "UniProtKB:P6"}
    counts = {(r["dimension"], r["value"]): r["count"] for r in knowledge.stratum_counts(benchmark)}
    assert counts[("stratum:dark", "in")] == 2
    assert counts[("target.cafa_knowledge_category", "LIMITED_KNOWLEDGE")] == 1
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    assert validate_schema(report, "CheckReport") == []
    from aigr_benchmark.build import filter_items

    # ... but both have a same-subfamily homolog that did
    no_close_homolog = {"measure": "target.prior_knowledge.homolog.level", "operator": "NOT_IN", "values": ["SUBFAMILY"]}
    spec = {**SPEC, "target_filters": [*dark["conditions"], no_close_homolog]}
    assert filter_items(spec, benchmark["items"]) == []
    kept = filter_items({**SPEC, "target_filters": dark["conditions"]}, benchmark["items"])
    assert [i["protein"] for i in kept] == ["UniProtKB:P5", "UniProtKB:P6"]


def test_per_predictor_paths_need_a_predictor() -> None:
    target = {"prior_knowledge": {"literature": {"cutoffs": [{"predictor": "m", "before_cutoff": False}]}}}
    path = "target.prior_knowledge.literature.cutoffs.before_cutoff"
    with pytest.raises(ValueError, match="name a predictor"):
        knowledge.resolve(path, target, {})
    assert knowledge.resolve(path, target, {}, "other") is None
    cond = {"measure": path, "operator": "EQUALS", "value": "false", "predictor": "m"}
    assert knowledge.holds(cond, target, {})


def test_check_warns_on_stale_measures(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    assert {r["status"] for r in report["results"] if r["check"] == "prior_knowledge"} == {"PASS"}
    target = benchmark["items"][0]["target_annotations"][0]
    target["prior_knowledge"]["predicted"]["best"] = {"relation": "EXACT"}
    target["difficulty"] = "HARD" if target.get("difficulty") != "HARD" else "EASY"
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    flagged = {r["check"] for r in report["results"] if r["status"] == "WARN"}
    assert {"prior_knowledge", "difficulty"} <= flagged


def test_score_breaks_down_by_stratum(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    benchmark["spec"] = {**SPEC, "stratify_by": ["target.difficulty", "target.prior_knowledge.literature.cutoffs.before_cutoff"]}
    answers = {
        ("blind", "peptalk:m1", i["id"], t["term"]["id"]): "yes"
        for i in benchmark["items"]
        for t in i["target_annotations"]
    }
    report = score(benchmark, answers, [])
    assert validate_schema(report, "ScoreReport") == []
    rows = report["stratum_scores"]
    by_difficulty = {r["stratum_value"]: r["n_yes"] for r in rows if r["stratum"] == "target.difficulty" and r["role"] == "TARGET"}
    targets = [t for i in benchmark["items"] for t in i["target_annotations"] if not t.get("negated")]
    assert sum(by_difficulty.values()) == len(targets)
    # every toy target is undated, so its cutoff comparison is unknown for the scored predictor
    cutoff_rows = [r for r in rows if r["stratum"].endswith("before_cutoff")]
    assert {r["stratum_value"] for r in cutoff_rows} == {"unknown"}
    # overall scores are untouched by the breakdown
    assert sum(r["n"] for r in report["condition_scores"] if r["role"] == "TARGET") == len(targets)


def test_probe_import_and_exposure(ctx: Context, tmp_path: Path) -> None:
    from aigr_benchmark.importers.probes import peptalk_function_probes

    benchmark = toy_benchmark(ctx, tmp_path)
    item = benchmark["items"][0]
    item["protein_name"] = "Serine kinase P1"
    records = [
        (tmp_path / "f.jsonl", {"id": "probe-1", "task": "function", "condition": control, "model": "m1",
                                "context": "blind", "uid": control,
                                "answer": {"protein_name": name, "recognised": control == "real"}})
        for control, name in (("real", "Serine kinase P1"), ("shuffled", "Uncharacterized protein"))
    ]
    probes = peptalk_function_probes(benchmark, records, {"probe-1": item["id"]})
    assert validate_schema({"probes": probes}, "ProbeSet") == []
    assert [p["identity_recall"] for p in probes] == ["EXACT", "NONE"]
    knowledge.measure_items(ctx, SPEC, benchmark["items"], literature=False, uniprot=False, probes=probes)
    exposure = item["prior_knowledge"]["exposure"]
    assert exposure == [
        {"predictor": "peptalk:m1", "model": "m1", "condition": "blind", "identity_recall": "EXACT",
         "recognised": True, "answered_name": "Serine kinase P1", "shuffled_identity_recall": "NONE",
         "source": "f.jsonl uid real"}
    ]
    assert validate_schema(benchmark, "Benchmark") == []
    assert knowledge.resolve(
        "item.prior_knowledge.exposure.identity_recall", item["target_annotations"][0], item, "peptalk:m1"
    ) == "EXACT"


def test_import_peptalk_function_cli(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    bench_path = tmp_path / "toy.yaml"
    bench_path.write_text(yaml.safe_dump(benchmark, sort_keys=False))
    from aigr_benchmark.predictions import fasta_id

    item = benchmark["items"][0]
    record = {"id": fasta_id(item), "task": "function", "condition": "real", "model": "m1",
              "context": "blind", "answer": {"protein_name": "nothing like it"}}
    runs = tmp_path / "function.jsonl"
    runs.write_text(json.dumps(record) + "\n")
    out = tmp_path / "probes.jsonl"
    result = CliRunner().invoke(
        benchmark_app, ["import", str(bench_path), str(runs), "--from", "peptalk-function", "-o", str(out)]
    )
    assert result.exit_code == 0, result.output
    result = CliRunner().invoke(benchmark_app, ["validate", str(out), "--class", "ProbeSet"])
    assert result.exit_code == 0, result.output
    assert json.loads(out.read_text().splitlines()[0])["identity_recall"] == "NONE"


def test_build_with_target_filters(ctx: Context, tmp_path: Path, monkeypatch) -> None:
    import aigr_benchmark.build as build
    import aigr_benchmark.knowledge as knowledge_module

    monkeypatch.setattr(build, "uniprot_records", lambda accessions, cache: {})
    monkeypatch.setattr(build, "pubmed_dates", lambda pmids, cache: {})
    monkeypatch.setattr(knowledge_module, "papers", lambda items, cache: ({}, {}, {}))
    monkeypatch.setattr(knowledge_module, "uniprot_entry", lambda accession, cache: "")
    spec = {
        **SPEC,
        "decoys_per_item": 0,
        "target_filters": [
            {"measure": "target.prior_knowledge.predicted.best.relation", "operator": "EQUALS", "value": "NONE"},
            {"measure": "target.negated", "operator": "ABSENT"},
        ],
    }
    benchmark = build.build_goa(spec, ctx, [], tmp_path, tmp_path)
    proteins = sorted(i["protein"] for i in benchmark["items"])
    # P3's target was predicted by IBA and P6's is a NOT target: both filtered out
    assert proteins == ["UniProtKB:P1", "UniProtKB:P5"]
    assert all(i["prior_knowledge"]["n_targets"] == len(i["target_annotations"]) for i in benchmark["items"])
    assert validate_schema(benchmark, "Benchmark") == []


def test_remeasure_keeps_exposure_unless_probes_are_given(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    item = benchmark["items"][0]
    record = {"item_id": item["id"], "predictor": "p", "condition": "blind", "identity_recall": "EXACT"}
    knowledge.measure_items(ctx, SPEC, benchmark["items"], False, False, probes=[record])
    assert item["prior_knowledge"]["exposure"][0]["identity_recall"] == "EXACT"
    knowledge.measure_items(ctx, SPEC, benchmark["items"], False, False)
    assert item["prior_knowledge"]["exposure"][0]["identity_recall"] == "EXACT"
    knowledge.measure_items(ctx, SPEC, benchmark["items"], False, False, probes=[])
    assert "exposure" not in item["prior_knowledge"]


@pytest.mark.parametrize(
    "path,message",
    [
        ("target.prior_knowledge.homolog.levle", "has no slot 'levle'"),
        ("target.prior_knowledge.homolog", "ends at a HomologKnowledge"),
        ("target.difficulty.x", "below a scalar"),
        ("target.target_annotations", "has no slot"),
        ("item.target_annotations.difficulty", "not keyed by predictor"),
        ("protein.difficulty", "must start with"),
    ],
)
def test_measure_paths_are_checked_against_the_schema(path: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        knowledge.path_shape(path)
    with pytest.raises(ValueError, match=message):
        knowledge.check_spec_paths({**SPEC, "target_filters": [{"measure": path, "operator": "ABSENT"}]})


def test_default_stratify_by_paths_are_valid() -> None:
    knowledge.check_spec_paths(SPEC)
    assert knowledge.per_predictor("item.prior_knowledge.exposure.identity_recall")


def test_measures_share_no_nodes(ctx: Context, tmp_path: Path) -> None:
    """A measured benchmark dumps without YAML anchors (no dict is shared between blocks)."""
    assert "&id" not in yaml.safe_dump(toy_benchmark(ctx, tmp_path))


def test_filtered_build_scans_sources_for_derived_counts(
    ctx: Context, tmp_path: Path, monkeypatch
) -> None:
    """A filter on a count derived from text must fetch UniProt text while scanning."""
    import aigr_benchmark.build as build
    import aigr_benchmark.knowledge as knowledge_module

    monkeypatch.setattr(build, "uniprot_records", lambda accessions, cache: {})
    monkeypatch.setattr(build, "pubmed_dates", lambda pmids, cache: {})
    monkeypatch.setattr(knowledge_module, "papers", lambda items, cache: ({}, {}, {}))
    # every entry carries a DR GO line for every term, so every target is "in current GO lines"
    monkeypatch.setattr(
        knowledge_module,
        "uniprot_entry",
        lambda accession, cache: "".join(f"DR   GO; {t};\n" for t in ("GO:0106310", "GO:0004713", "GO:0004672")),
    )
    filters = [
        {"measure": "item.prior_knowledge.n_targets_in_current_go_lines", "operator": "EQUALS", "value": "0"}
    ]
    spec = {**SPEC, "decoys_per_item": 0, "target_filters": filters}
    assert knowledge.needs_block([f["measure"] for f in filters], "text")
    benchmark = build.build_goa(spec, ctx, [], tmp_path, tmp_path)
    assert benchmark["items"] == []


def test_partial_remeasure_keeps_literature_and_text(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    item = benchmark["items"][0]
    target = item["target_annotations"][0]
    item["prior_knowledge"]["literature"] = {"source": "s", "n_papers": 7}
    target["prior_knowledge"]["text"] = {"entry_available": True, "in_current_go_lines": True}
    knowledge.measure_items(ctx, SPEC, benchmark["items"], literature=False, uniprot=False)
    assert item["prior_knowledge"]["literature"] == {"source": "s", "n_papers": 7}
    assert target["prior_knowledge"]["text"]["in_current_go_lines"] is True
    assert item["prior_knowledge"]["n_targets_in_current_go_lines"] == 1


def test_filtered_build_raises_when_the_scan_skips_a_source(
    ctx: Context, tmp_path: Path, monkeypatch
) -> None:
    """The post-finish assertion catches a scan that skipped a source a filter reads."""
    import aigr_benchmark.build as build
    import aigr_benchmark.knowledge as knowledge_module

    monkeypatch.setattr(build, "uniprot_records", lambda accessions, cache: {})
    monkeypatch.setattr(build, "pubmed_dates", lambda pmids, cache: {})
    monkeypatch.setattr(build, "needs_block", lambda paths, block: False)  # a gating gap
    monkeypatch.setattr(knowledge_module, "papers", lambda items, cache: ({}, {}, {}))
    monkeypatch.setattr(
        knowledge_module,
        "uniprot_entry",
        lambda accession, cache: "".join(f"DR   GO; {t};\n" for t in ("GO:0106310", "GO:0004713", "GO:0004672")),
    )
    filters = [
        {"measure": "item.prior_knowledge.n_targets_in_current_go_lines", "operator": "EQUALS", "value": "0"}
    ]
    with pytest.raises(ValueError, match="fail them on the full measures"):
        build.build_goa({**SPEC, "decoys_per_item": 0, "target_filters": filters}, ctx, [], tmp_path, tmp_path)


def test_positive_controls_come_from_baseline_experimental_rows(
    ctx: Context, tmp_path: Path
) -> None:
    spec = {
        **SPEC,
        "positive_controls": [
            {"protein": "UniProtKB:P4", "term": "GO:0106310", "paired_with": "UniProtKB:P5"},
            {"protein": "UniProtKB:P1", "term": "GO:0004672"},
        ],
    }
    paired = make_item(ctx, SPEC, "UniProtKB:P5", "G5", "", [], [], random.Random(1), tmp_path)
    paired["split"] = "DEV"
    items = [i for i in control_items(ctx, spec, [paired], tmp_path) if i is not paired]
    by_protein = {i["protein"]: i for i in items}
    target = by_protein["UniProtKB:P4"]["target_annotations"][0]
    assert target["control"] is True
    assert target["paired_with"] == "UniProtKB:P5"
    assert target["source"] == "BASELINE_CONTROL"
    assert (target["evidence_code"], target["reference"]) == ("IDA", "PMID:1")
    # a control inherits the split of the item it is paired with
    assert by_protein["UniProtKB:P4"]["split"] == "DEV"
    # a control on a protein that already has an item is added to that item
    existing = make_item(ctx, SPEC, "UniProtKB:P1", "G", "", [], [], random.Random(1), tmp_path)
    merged = control_items(ctx, spec, [existing, paired], tmp_path)
    p1 = next(i for i in merged if i["protein"] == "UniProtKB:P1")
    assert [t["term"]["id"] for t in p1["target_annotations"]] == ["GO:0004672"]
    assert len(merged) == 3


def test_positive_control_descendant_row_and_duplicates(ctx: Context, tmp_path: Path) -> None:
    # P2 is known at baseline only through an obsolete id merged into a descendant of GO:0004672
    control = {"protein": "UniProtKB:P2", "term": "GO:0004672"}
    spec = {**SPEC, "positive_controls": [control, dict(control)]}
    items = control_items(ctx, spec, [], tmp_path)
    assert len(items) == 1
    assert [t["term"]["id"] for t in items[0]["target_annotations"]] == ["GO:0004672"]


def test_positive_control_paired_with_must_resolve(ctx: Context, tmp_path: Path) -> None:
    spec = {
        **SPEC,
        "positive_controls": [
            {"protein": "UniProtKB:P4", "term": "GO:0106310", "paired_with": "UniProtKB:P9"}
        ],
    }
    with pytest.raises(ValueError, match="paired_with UniProtKB:P9"):
        control_items(ctx, spec, [], tmp_path)


def test_positive_control_needs_baseline_experimental_evidence(
    ctx: Context, tmp_path: Path
) -> None:
    spec = {**SPEC, "positive_controls": [{"protein": "UniProtKB:P3", "term": "GO:0004713"}]}
    with pytest.raises(ValueError, match="no baseline experimental row"):
        control_items(ctx, spec, [], tmp_path)


def test_novelty_is_info_for_positive_controls(ctx: Context, tmp_path: Path) -> None:
    benchmark = toy_benchmark(ctx, tmp_path)
    spec = {**SPEC, "positive_controls": [{"protein": "UniProtKB:P4", "term": "GO:0106310"}]}
    benchmark["spec"] = spec
    controls = control_items(ctx, spec, [], tmp_path)
    for item in controls:
        item.update({"entry_name": "P4_HUMAN", "sequence": "MKVL", "sequence_version": 1})
    knowledge.measure_items(ctx, spec, controls, literature=False, uniprot=False)
    benchmark["items"] += controls
    assert validate_schema(benchmark, "Benchmark") == []
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    statuses = {(r["check"], r.get("item_id"), r["status"]) for r in report["results"]}
    assert ("novelty", "toy-P4", "INFO") in statuses
    assert ("date_window", "toy-P4", "WARN") not in statuses
    assert ("reference_recency", "toy-P4", "WARN") not in statuses
    assert sum(s["failed"] for s in report["summary"]) == 0
    # a hand-set control flag on a target that is new at baseline is a FAIL, not INFO
    p1 = next(i for i in benchmark["items"] if i["protein"] == "UniProtKB:P1")
    p1["target_annotations"][0]["control"] = True
    report = run_checks(benchmark, ctx, tmp_path, uniprot=False)
    statuses = {(r["check"], r.get("item_id"), r["status"]) for r in report["results"]}
    assert ("novelty", "toy-P1", "FAIL") in statuses


@pytest.mark.parametrize(
    "protein,term,negated,status",
    [
        ("UniProtKB:P1", "GO:0004672", True, "WARN"),  # current IDA/IMP on a descendant
        ("UniProtKB:P7", "GO:0004713", True, "INFO"),  # only an IEA positive
        ("UniProtKB:P6", "GO:0004672", True, None),  # only the NOT row itself
        ("UniProtKB:P1", "GO:0004672", False, None),  # positive targets are not checked
    ],
)
def test_opposite_polarity_current(
    ctx: Context, protein: str, term: str, negated: bool, status: str | None
) -> None:
    target = {"term": {"id": term}, "negated": negated}
    found = opposite_polarity_current(ctx, protein, target, "x")
    assert (found or {}).get("status") == status
    if status == "WARN":
        assert found is not None
        assert all(" IDA " in e or " IMP " in e for e in found["evidence"])


def test_control_prefers_direct_assay_over_author_statement(ctx: Context) -> None:
    import dataclasses

    rows = [
        gaf("UniProtKB:P4", "GO:0106310", "TAS", "PMID:1"),
        gaf("UniProtKB:P4", "GO:0106310", "IDA", "PMID:9"),
    ]
    stronger = dataclasses.replace(ctx, baseline={**ctx.baseline, "UniProtKB:P4": rows})
    target = control_target(stronger, {"protein": "UniProtKB:P4", "term": "GO:0106310"})
    assert (target["evidence_code"], target["reference"]) == ("IDA", "PMID:9")


def test_score_markdown_reports_not_target_strata() -> None:
    row = {
        "stratum": "trap",
        "stratum_value": "true",
        "condition": "blind",
        "predictor": "m",
        "n": 2,
        "n_yes": 1,
        "n_no": 1,
        "n_uncertain": 0,
        "n_missing": 0,
    }
    report = {
        "benchmark_id": "b",
        "condition_scores": [],
        "stratum_scores": [dict(row, role="NEGATED_TARGET")],
    }
    text = score_markdown(report)
    assert "## NOT targets by prior-knowledge stratum" in text
    assert "## Positive targets" not in text
    assert "| trap | true | blind | m | 2 | 1 | 1 | 0 | 0 | 0.50 |" in text
