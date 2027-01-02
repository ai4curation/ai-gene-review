"""Tests for the whole-proteome module check, run offline on a small invented proteome."""

from __future__ import annotations

import gzip
import json
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.etl.panther_families import PANTHER_RELEASE
from ai_gene_review.module_logic import iter_atoms
from ai_gene_review.proteome_check import absence, compare, evaluate, leads
from ai_gene_review.proteome_check.__main__ import app
from ai_gene_review.proteome_check.config import load_config

KINASE, HYDROLASE, CATALYTIC = "GO:0000010", "GO:0000020", "GO:0003824"
OBO = f"""format-version: 1.2

[Term]
id: GO:0003674
name: molecular_function
namespace: molecular_function

[Term]
id: {CATALYTIC}
name: catalytic activity
namespace: molecular_function
is_a: GO:0003674 ! molecular_function

[Term]
id: {KINASE}
name: toy kinase activity
namespace: molecular_function
is_a: {CATALYTIC} ! catalytic activity

[Term]
id: {HYDROLASE}
name: toy hydrolase activity
namespace: molecular_function
is_a: {CATALYTIC} ! catalytic activity
"""
HEADER = "Entry\tReviewed\tGene Names\tPANTHER\tInterPro\tPfam\tNCBIfam\n"
#: gene: accession, curated, names, PANTHER
PROTEINS = [
    ("P00001", "reviewed", "KIN1 Toy1g01", "PTHR10001;PTHR10001:SF1;"),
    ("P00002", "unreviewed", "Toy1g02", "PTHR10002;"),
    ("P00003", "reviewed", "HYD1 Toy1g03", ""),
    ("P00004", "unreviewed", "Toy1g04", ""),
]


def step(name: str, function: str, family: str | None = None, exemplar: str | None = None) -> dict:
    """One module annoton with a function and the selectors given."""
    participant: dict = {}
    if family:
        participant["family"] = {"preferred_term": name, "term": {"id": f"PANTHER:{family}"}}
    if exemplar:
        participant["gene"] = {"preferred_term": name, "term": {"id": f"UniProtKB:{exemplar}"}}
    return {"id": name, "participant": participant,
            "function": {"preferred_term": name, "term": {"id": function}}}


def gaf(accession: str, term: str, evidence: str, qualifier: str = "enables") -> str:
    """One GAF row."""
    return "\t".join(["UniProtKB", accession, accession, qualifier, term, "PMID:1", evidence, "", "F", *[""] * 8]) + "\n"


def write_config(folder: Path, **extra: object) -> None:
    """Write a toy config.yaml."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "config.yaml").write_text(yaml.safe_dump({
        "code": "TOYTH", "taxon": {"id": "NCBITaxon:99", "label": "Toy toy"},
        "components": [{"proteome": "UP000000001"}], "panther_slug": "toy",
        "gaf_url": "https://example.org/toy.gaf.gz", "locus_pattern": r"Toy\dg\d{2}", **extra}))


@pytest.fixture
def config(tmp_path: Path):
    """A config whose downloads are already in the cache, so nothing is fetched."""
    from dataclasses import replace

    write_config(tmp_path / "toy")
    cfg = replace(load_config(tmp_path / "toy"), cache=tmp_path / "cache", modules=tmp_path / "modules")
    own = cfg.organism_cache
    own.mkdir(parents=True)
    (cfg.cache / "go-basic.obo").write_text(OBO)
    (own / "lineage.json").write_text(json.dumps({"lineage": [{"taxonId": 2759}, {"taxonId": 98}]}))
    (own / "UP000000001.tsv").write_text(HEADER + "".join(
        f"{acc}\t{status}\t{names}\t{panther}\t\t\t\n" for acc, status, names, panther in PROTEINS))
    (own / "UP000000001.json").write_text(json.dumps({
        "proteomeType": "Reference", "modified": "2027-01-01",
        "proteomeCompletenessReport": {"buscoReport": {"score": 99}}}))
    (own / "organelles.json").write_text("{}")
    # PANTHER knows the fourth gene by an accession that UniProt has since retired.
    (own / f"PTHR{PANTHER_RELEASE}_toy").write_text("".join(
        f"TOYTH|Gene={gene}|UniProtKB={acc}\t{acc}\t{gene}\t{family}\tNAME\tNAME\n" for gene, acc, family in [
            ("Toy1g01", "P00001", "PTHR10001:SF1"), ("Toy1g04", "P0OLD4", "PTHR10004:SF1"),
            ("Toy9g99", "P0GONE", "PTHR10009:SF1")]))
    with gzip.open(own / f"RefGenomeOrthologs-{PANTHER_RELEASE}.tsv.gz", "wt") as fh:
        fh.write("Q00004\tP0OLD4\n")
    with gzip.open(own / "goa.gaf.gz", "wt") as fh:
        fh.write(gaf("P00001", KINASE, "IDA") + gaf("P00002", CATALYTIC, "IEA") + gaf("P00003", HYDROLASE, "IEA"))
    exemplars = {"Q00004": ("9606", ["PTHR10004"]), "Q00005": ("9606", ["PTHR10005"]), "P00001": ("99", []),
                 "Q00006": ("9606", ["PTHR10006"])}
    (cfg.cache / "exemplars.json").write_text(json.dumps(
        {a: {"taxon": t, "panther": p} for a, (t, p) in exemplars.items()}))
    modules = {
        "confirmed": [step("kin", KINASE, "PTHR10001")],
        "unconfirmed": [step("kin", KINASE, "PTHR10001"), step("fam2", HYDROLASE, "PTHR10002")],
        "function_only": [step("hyd", HYDROLASE, "PTHR10003")],
        "renamed": [step("orth", KINASE, exemplar="Q00004")],
        "failed": [step("gone", "GO:0000030", exemplar="Q00005")],
    }
    cfg.modules.mkdir()
    for stem, annotons in modules.items():
        (cfg.modules / f"{stem}.yaml").write_text(yaml.safe_dump({"module": {
            "id": stem, "label": stem, "annotons": annotons,
            "context": {"taxa": [{"preferred_term": "toys", "term": {"id": "NCBITaxon:98"}}]}}}))
    return cfg


def test_each_kind_of_support_gives_its_own_verdict(config):
    run = evaluate.run(config, jobs=1)
    assert {m["module"]: m["verdict"] for m in run.result["modules"]} == {
        "confirmed": "SATISFIED",
        "unconfirmed": "SATISFIED_UNCONFIRMED",
        "function_only": "SATISFIED_BY_FUNCTION",
        "renamed": "SATISFIED_UNCONFIRMED",
        "failed": "UNSATISFIED",
    }


def test_retired_panther_accession_is_found_again_by_gene_name(config):
    run = evaluate.run(config, jobs=1)
    assert run.proteome.families["PTHR10004:SF1"] == {"P00004"}
    assert run.proteome.orthologs == {"Q00004": {"P00004"}}
    assert (run.result["proteome"]["panther_genes_renamed"], run.result["proteome"]["panther_genes_unplaced"]) == (1, 1)


def test_leads_name_the_gene_and_say_which_side_is_in_doubt(config, tmp_path):
    (tmp_path / "genes" / "HYD1").mkdir(parents=True)
    (tmp_path / "genes" / "HYD1" / "HYD1-ai-review.yaml").write_text("id: P00003\n")
    found = leads.document(evaluate.run(config, jobs=1), tmp_path / "genes")
    rows = {row["steps"][0]["step"]: row for row in found["leads"]}
    assert set(rows) == {"fam2", "hyd", "orth"}
    assert rows["hyd"]["kind"] == "FUNCTION_OUTSIDE_FAMILY"
    assert rows["hyd"]["annotation_evidence"] == "INFERRED"
    assert rows["hyd"]["genes"][0]["review"] == "HYD1"
    assert rows["fam2"]["kind"] == "FUNCTION_NOT_ANNOTATED"
    assert rows["fam2"]["genes"][0]["nearest_annotation"] == [f"{CATALYTIC} catalytic activity"]
    assert found["summary"]["single_gene_leads_without_review"] == 2


@pytest.mark.parametrize("call,expected", [
    ("RECIPROCAL", [{"module": "failed", "verdict_then": "SATISFIED_UNCONFIRMED"}]),
    ("ONE_WAY", []),
])
def test_only_reciprocal_hits_close_a_failure(config, call, expected):
    run = evaluate.run(config, jobs=1)
    steps = absence.absent_steps(run.result)
    assert list(steps) == ["failed#gone"]
    assert absence.closed_by_hits(run, [{"step": "failed#gone", "modules": ["failed"], "call": call}]) == expected


def test_compare_keeps_shared_failures_apart_from_new_ones():
    def result(code: str, *modules: dict) -> dict:
        return {"proteome": {"code": code}, "modules": list(modules)}

    def fails(stem: str, *steps: str, **extra: str) -> dict:
        return {"module": stem, "verdict": "UNSATISFIED", **extra,
                "gaps": [{"absent": [{"step": s, "tier": "ABSENT"} for s in steps]}]}

    found = compare.compare(
        result("A", fails("both", "x", cause="PROCESS_ABSENT"), {"module": "one", "verdict": "SATISFIED"}, fails("gap", "x")),
        result("B", fails("both", "x"), fails("one", "y"), fails("gap", "z")),
        {}, {"steps": [{"step": "one#y", "call": "RECIPROCAL", "best_hit": {"gene": "LHY", "accession": "P9"}}],
             "closed_by_reciprocal_hits": [{"module": "one", "verdict_then": "SATISFIED_UNCONFIRMED"}]})
    assert found["same_gap"] == [{"module": "both", "cause": "PROCESS_ABSENT"}]
    assert found["verdict_differs"] == [{
        "module": "one", "A": "SATISFIED", "B": "UNSATISFIED", "B_absent": {"y": "RECIPROCAL LHY [P9]"},
        "B_verdict_with_reciprocal_hits": "SATISFIED_UNCONFIRMED"}]
    assert [g["module"] for g in found["same_verdict_other_gap"]] == ["gap"]


def test_an_unknown_ortholog_archive_is_refused(tmp_path):
    write_config(tmp_path, orthologs="SomeOrthologs")
    with pytest.raises(ValueError, match="SomeOrthologs"):
        load_config(tmp_path)


def test_command_line_writes_the_comparison(tmp_path):
    for name in ("one", "two"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "results.yaml").write_text(yaml.safe_dump({
            "proteome": {"code": name.upper()}, "modules": [{"module": "m", "verdict": "SATISFIED"}]}))
        (tmp_path / name / "absence_check.yaml").write_text("steps: []\n")
    done = CliRunner().invoke(app, ["compare", str(tmp_path / "one"), str(tmp_path / "two")])
    assert done.exit_code == 0, done.output
    assert yaml.safe_load((tmp_path / "two" / "comparison.yaml").read_text())["summary"]["shared_modules"] == 1


def test_every_atom_of_a_run_has_support(config):
    run = evaluate.run(config, jobs=1)
    for stem, circuit in run.circuits.items():
        assert set(iter_atoms(circuit)) == set(run.supports[stem])
