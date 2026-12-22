"""Offline tests for the AlphaFold structural-evidence helpers.

Everything here runs without network: the fetch paths are exercised through a
stubbed transport, and the parsing and placement logic against a synthetic PDB
built to the AFDB layout (pLDDT in the B-factor column, chain A, residues from 1).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from ai_gene_review.alphafold import afdb
from ai_gene_review.alphafold.features import (
    band_fractions,
    disordered_spans,
    mean_plddt,
    ordered_spans,
    parse_pdb_confidence,
)
from ai_gene_review.alphafold.models import (
    AlphafoldEntry,
    ConfidenceBand,
    RegionVerdict,
    StructureConfidence,
)
from ai_gene_review.alphafold.review import (
    build_report,
    classify_region,
    feature_confidence,
    report_to_dict,
)
from ai_gene_review.sequence_read.core import Feature, ProteinRecord

THREE_LETTER = {
    "M": "MET",
    "K": "LYS",
    "T": "THR",
    "A": "ALA",
    "C": "CYS",
    "G": "GLY",
}


def pdb_text(sequence: str, plddt: list[float], chain: str = "A") -> str:
    """A minimal AFDB-shaped PDB: one N and one CA atom per residue.

    Columns follow the PDB ATOM record exactly, since the parser reads by column:
    name 13-16, resName 18-20, chain 22, resSeq 23-26, B-factor 61-66.
    """
    lines = []
    serial = 1
    for index, (residue, score) in enumerate(zip(sequence, plddt), start=1):
        for name in ("N", "CA"):
            lines.append(
                f"ATOM  {serial:>5}  {name:<3}"  # cols 1-16
                f" {THREE_LETTER[residue]:>3} {chain}{index:>4} "  # cols 17-27
                f"   {float(index):>8.3f}{0.0:>8.3f}{0.0:>8.3f}"  # cols 28-54
                f"{1.0:>6.2f}{score:>6.2f}"  # cols 55-66
                f"          {name[0]:>2}"  # cols 67-78
            )
            serial += 1
    lines.append("TER")
    lines.append("END")
    return "\n".join(lines) + "\n"


def test_parse_pdb_confidence_reads_plddt_and_sequence():
    conf = parse_pdb_confidence(pdb_text("MKTA", [95.0, 93.5, 20.0, 18.25]), "P00001")
    assert conf.sequence == "MKTA"
    assert conf.plddt == (95.0, 93.5, 20.0, 18.25)
    assert conf.length == 4
    assert conf.at(2) == 93.5


def test_parse_pdb_confidence_ignores_other_chains():
    text = pdb_text("MK", [90.0, 90.0]) + pdb_text("TA", [10.0, 10.0], chain="B")
    conf = parse_pdb_confidence(text, "P00001")
    assert conf.sequence == "MK"


def test_parse_pdb_confidence_rejects_a_gap_in_numbering():
    text = pdb_text("MKTA", [90.0] * 4)
    # Drop residue 2 entirely, leaving 1, 3, 4.
    kept = [line for line in text.splitlines() if not line.startswith("ATOM") or line[22:26].strip() != "2"]
    with pytest.raises(ValueError, match="not contiguous"):
        parse_pdb_confidence("\n".join(kept), "P00001")


def test_parse_pdb_confidence_rejects_an_empty_chain():
    with pytest.raises(ValueError, match="no ATOM records"):
        parse_pdb_confidence("END\n", "P00001")


def test_parse_pdb_confidence_rejects_a_non_standard_residue():
    text = pdb_text("MK", [90.0, 90.0]).replace("MET", "UNK")
    with pytest.raises(ValueError, match="unexpected residue"):
        parse_pdb_confidence(text, "P00001")


def test_confidence_lengths_must_agree():
    with pytest.raises(ValueError, match="lengths differ"):
        StructureConfidence("P1", (90.0,), "MK")


def test_band_boundaries_follow_afdb():
    assert ConfidenceBand.of(90.0) is ConfidenceBand.VERY_HIGH
    assert ConfidenceBand.of(89.99) is ConfidenceBand.CONFIDENT
    assert ConfidenceBand.of(70.0) is ConfidenceBand.CONFIDENT
    assert ConfidenceBand.of(69.99) is ConfidenceBand.LOW
    assert ConfidenceBand.of(50.0) is ConfidenceBand.LOW
    assert ConfidenceBand.of(49.99) is ConfidenceBand.VERY_LOW


def test_band_fractions_and_mean():
    conf = StructureConfidence("P1", (95.0, 85.0, 60.0, 20.0), "MKTA")
    assert band_fractions(conf) == {
        "very_high": 0.25,
        "confident": 0.25,
        "low": 0.25,
        "very_low": 0.25,
    }
    assert mean_plddt(conf) == 65.0


def test_spans_respect_the_minimum_length():
    # A three-residue dip is a loop, not a disordered span.
    conf = StructureConfidence("P1", [95.0] * 5 + [30.0] * 3 + [95.0] * 5, "M" * 13)
    assert disordered_spans(conf) == []
    assert [(s.start, s.end) for s in disordered_spans(conf, min_length=3)] == [(6, 8)]
    assert [(s.start, s.end) for s in ordered_spans(conf)] == [(1, 5), (9, 13)]


def test_a_trailing_disordered_tail_is_reported():
    conf = StructureConfidence("P1", [95.0] * 5 + [25.0] * 6, "M" * 11)
    spans = disordered_spans(conf)
    assert [(s.start, s.end, s.length) for s in spans] == [(6, 11, 6)]
    assert spans[0].band is ConfidenceBand.VERY_LOW


def test_classify_region_verdicts():
    conf = StructureConfidence("P1", (95.0, 93.0, 60.0, 62.0, 20.0, 18.0), "MKTACG")
    assert classify_region(conf, 1, 2).verdict is RegionVerdict.WELL_ORDERED
    assert classify_region(conf, 3, 4).verdict is RegionVerdict.PARTLY_ORDERED
    assert classify_region(conf, 5, 6).verdict is RegionVerdict.LIKELY_DISORDERED
    out = classify_region(conf, 20, 30)
    assert out.verdict is RegionVerdict.OUT_OF_RANGE
    assert out.mean_plddt is None


def test_classify_region_clips_a_partly_overlapping_range():
    conf = StructureConfidence("P1", (90.0, 90.0), "MK")
    placed = classify_region(conf, 2, 9)
    assert (placed.verdict, placed.mean_plddt) == (RegionVerdict.WELL_ORDERED, 90.0)


def record(sequence: str, features: list[Feature]) -> ProteinRecord:
    """A ProteinRecord carrying only what the placement needs."""
    return ProteinRecord(
        accession="P00001",
        sequence=sequence,
        crc64="",
        sequence_version=1,
        features=features,
    )


def test_feature_confidence_places_each_curated_feature():
    conf = StructureConfidence("P00001", (95.0, 93.0, 20.0, 18.0, 22.0, 19.0), "MKTACG")
    rec = record(
        "MKTACG",
        [
            Feature("ACT_SITE", 1, 1, note="Nucleophile"),
            Feature("REGION", 3, 6, note="Disordered"),
            Feature("VARIANT", 2, 2),
        ],
    )
    rows = feature_confidence(rec, conf)
    assert [(r.feature_type, r.verdict.value) for r in rows] == [
        ("ACT_SITE", "well_ordered"),
        ("REGION", "likely_disordered"),
    ]
    assert rows[0].note == "Nucleophile"


def test_report_flags_a_sequence_mismatch_as_a_caveat():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("MKTAGG", []), conf, gene="X")
    assert report.sequence_matches_uniprot is False
    assert any("fragments long proteins" in caveat for caveat in report.caveats)


def test_report_flags_a_divergent_sequence_separately():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("AATK", []), conf, gene="X")
    assert any("another sequence version" in caveat for caveat in report.caveats)


def test_report_warns_about_cleaved_segments():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("MKTA", [Feature("SIGNAL", 1, 2)]), conf, gene="X")
    assert any("Cleaved N-terminal segments" in caveat for caveat in report.caveats)


def test_report_always_carries_the_standing_caveat():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("MKTA", []), conf)
    assert "pLDDT is the model's confidence" in report.caveats[0]


def test_report_to_dict_is_yaml_friendly():
    conf = StructureConfidence(
        "P00001", tuple([95.0] * 6 + [20.0] * 6), "M" * 12, model_version="4"
    )
    report = build_report(
        record("M" * 12, [Feature("DOMAIN", 1, 6, note="Phosphatase")]),
        conf,
        gene="X",
        organism="human",
    )
    data = report_to_dict(report)
    assert data["accession"] == "P00001"
    assert data["model_version"] == "4"
    assert data["disordered_spans"] == [
        {"start": 7, "end": 12, "length": 6, "band": "very_low", "mean_plddt": 20.0}
    ]
    assert data["feature_confidence"][0] == {
        "feature_type": "DOMAIN",
        "start": 1,
        "end": 6,
        "verdict": "well_ordered",
        "mean_plddt": 95.0,
        "min_plddt": 95.0,
        "note": "Phosphatase",
    }
    # json round-trips only plain data, so this fails on a stray dataclass or enum.
    json.dumps(data)


PAYLOAD = [
    {
        "entryId": "AF-P00001-F1",
        "latestVersion": 4,
        "pdbUrl": "https://example.invalid/AF-P00001-F1-model_v4.pdb",
        "cifUrl": "https://example.invalid/AF-P00001-F1-model_v4.cif",
        "organismScientificName": "Homo sapiens",
        "uniprotSequence": "MKTA",
        "modelCreatedDate": "2022-06-01",
    }
]


def test_entry_from_payload_takes_the_first_record():
    entry = afdb.entry_from_payload(PAYLOAD, "P00001")
    assert entry == AlphafoldEntry(
        accession="P00001",
        entry_id="AF-P00001-F1",
        model_version="4",
        model_url=PAYLOAD[0]["pdbUrl"],
        cif_url=PAYLOAD[0]["cifUrl"],
        organism_scientific_name="Homo sapiens",
        uniprot_sequence="MKTA",
        model_created_date="2022-06-01",
    )


def test_entry_from_payload_rejects_an_empty_answer():
    with pytest.raises(afdb.AlphafoldUnavailable, match="no prediction"):
        afdb.entry_from_payload([], "P00001")


def test_fetch_writes_the_cache_then_reads_it_offline(tmp_path, monkeypatch):
    model = pdb_text("MKTA", [95.0, 93.0, 20.0, 18.0])
    calls: list[str] = []

    def fake_get(url: str, *, binary: bool = False) -> str:
        calls.append(url)
        if url.startswith(afdb.PREDICTION_API.format(accession="")[:40]):
            return json.dumps(PAYLOAD)
        return model

    monkeypatch.setattr(afdb, "_get", fake_get)
    path = afdb.fetch_model("P00001", cache_dir=tmp_path)
    assert path == afdb.model_path("P00001", tmp_path)
    assert len(calls) == 2

    # A second call is served entirely from the cache.
    afdb.fetch_model("P00001", cache_dir=tmp_path)
    assert len(calls) == 2

    conf = afdb.load_confidence("P00001", tmp_path)
    assert conf.sequence == "MKTA"
    assert conf.model_version == "4"
    assert conf.source == path.as_posix()


def test_load_paths_do_not_reach_the_network(tmp_path, monkeypatch):
    def forbidden(url: str, *, binary: bool = False) -> str:
        raise AssertionError(f"load path fetched {url}")

    monkeypatch.setattr(afdb, "_get", forbidden)
    with pytest.raises(afdb.AlphafoldUnavailable, match="no cached AFDB prediction"):
        afdb.load_prediction("P00001", tmp_path)
    with pytest.raises(afdb.AlphafoldUnavailable, match="no cached AFDB model"):
        afdb.load_confidence("P00001", tmp_path)


def test_load_confidence_works_without_a_cached_prediction(tmp_path):
    target = afdb.model_path("P00001", tmp_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(pdb_text("MK", [90.0, 90.0]), encoding="utf-8")
    conf = afdb.load_confidence("P00001", tmp_path)
    assert conf.model_version is None


def test_cache_dir_is_git_ignored():
    # The models are large and versioned by AFDB, so they must never be committed.
    ignored = Path(".gitignore").read_text(encoding="utf-8").splitlines()
    assert ".cache" in ignored
    assert afdb.default_cache_dir() == Path(".cache/alphafold")
