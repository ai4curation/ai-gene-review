"""Tests for the AlphaFold structural-evidence helpers.

Almost everything here runs without network: the fetch paths are exercised through
a stubbed transport, and the parsing and placement logic against a synthetic PDB
built to the AFDB layout (pLDDT in the B-factor column, chain A, residues from 1).
The network contract itself -- the prediction API's ``pdbUrl``/``latestVersion``
and the real model's B-factor column -- is covered by the ``integration`` test at
the end, which fetches human PTEN (replayed from a VCR cassette by default).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import requests
import yaml
from typer.testing import CliRunner

from ai_gene_review.alphafold import afdb
from ai_gene_review.alphafold.cli import alphafold_app
from ai_gene_review.alphafold.features import (
    band_fractions,
    low_confidence_spans,
    mean_plddt,
    ordered_spans,
    parse_pdb_confidence,
    parse_pdb_geometry,
)
from ai_gene_review.alphafold.models import (
    AlphafoldEntry,
    ConfidenceBand,
    DisulfideVerdict,
    MembraneContext,
    RegionVerdict,
    StructureConfidence,
)
from ai_gene_review.alphafold.review import (
    REVIEW_FEATURE_TYPES,
    _membrane_dict,
    build_report,
    classify_region,
    disulfide_placement,
    feature_confidence,
    membrane_placement,
    report_for_accession,
    report_for_gene,
    report_to_dict,
)
from ai_gene_review.alphafold.targets import (
    ReviewTarget,
    is_accession,
    resolve_target,
)
from ai_gene_review import uniprot_http
from ai_gene_review.sequence_read.core import Feature, ProteinRecord, read_uniprot
from tests.frozen_repo import FROZEN_REPO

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


Coordinate = tuple[float, float, float]


def pdb_coords(
    residues: list[tuple[str, float, Coordinate, Coordinate | None]],
    chain: str = "A",
) -> str:
    """An AFDB-shaped PDB with explicit coordinates: one Cα, plus Sγ for a cysteine.

    `pdb_text` puts every Cα on a line 1 Å apart and writes no side chains, which
    is what the confidence checks need and the disulfide checks cannot use.
    """
    lines = []
    serial = 1
    for index, (residue, score, ca, sg) in enumerate(residues, start=1):
        atoms = [("CA", ca)] + ([("SG", sg)] if sg is not None else [])
        for name, (x, y, z) in atoms:
            lines.append(
                f"ATOM  {serial:>5}  {name:<3}"
                f" {THREE_LETTER[residue]:>3} {chain}{index:>4} "
                f"   {x:>8.3f}{y:>8.3f}{z:>8.3f}"
                f"{1.0:>6.2f}{score:>6.2f}"
                f"          {name[0]:>2}"
            )
            serial += 1
    return "\n".join(lines) + "\nTER\nEND\n"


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
    kept = [
        line
        for line in text.splitlines()
        if not line.startswith("ATOM") or line[22:26].strip() != "2"
    ]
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
    # A three-residue dip is a loop, not a low-confidence span.
    conf = StructureConfidence("P1", [95.0] * 5 + [30.0] * 3 + [95.0] * 5, "M" * 13)
    assert low_confidence_spans(conf) == []
    assert [(s.start, s.end) for s in low_confidence_spans(conf, min_length=3)] == [
        (6, 8)
    ]
    assert [(s.start, s.end) for s in ordered_spans(conf)] == [(1, 5), (9, 13)]


def test_a_trailing_low_confidence_tail_is_reported():
    conf = StructureConfidence("P1", [95.0] * 5 + [25.0] * 6, "M" * 11)
    spans = low_confidence_spans(conf)
    assert [(s.start, s.end, s.length) for s in spans] == [(6, 11, 6)]
    assert spans[0].band is ConfidenceBand.VERY_LOW


def test_the_low_band_is_not_called_disorder():
    """A 50-70 run is low confidence; only the very-low band is AFDB's disorder proxy."""
    conf = StructureConfidence("P1", [60.0] * 6 + [95.0] * 5, "M" * 11)
    spans = low_confidence_spans(conf)
    assert [(s.start, s.end) for s in spans] == [(1, 6)]
    assert spans[0].band is ConfidenceBand.LOW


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
    # The pLDDT describes residue 2 only, so the row must say so.
    assert placed.clipped
    assert (placed.assessed_start, placed.assessed_end) == (2, 2)


def test_classify_region_does_not_mark_a_fully_covered_range_clipped():
    conf = StructureConfidence("P1", (90.0, 90.0), "MK")
    placed = classify_region(conf, 1, 2)
    assert not placed.clipped
    assert (placed.assessed_start, placed.assessed_end) == (1, 2)
    assert not classify_region(conf, 20, 30).clipped


def test_a_clipped_feature_declares_the_part_the_model_covers():
    conf = StructureConfidence("P00001", (90.0, 90.0), "MK")
    rows = feature_confidence(record("MKTACG", [Feature("DOMAIN", 2, 6)]), conf)
    assert rows[0].clipped
    emitted = report_to_dict(
        build_report(record("MKTACG", [Feature("DOMAIN", 2, 6)]), conf)
    )["feature_confidence"][0]
    assert emitted["start"] == 2 and emitted["end"] == 6
    assert emitted["assessed_start"] == 2 and emitted["assessed_end"] == 2
    assert emitted["clipped"] is True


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


def test_report_flags_a_leading_fragment_as_a_caveat():
    # An AFDB F1 fragment starts at residue 1, so it is a prefix of the record.
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("MKTAGG", []), conf, gene="X")
    assert report.sequence_matches_uniprot is False
    assert any("fragments long proteins" in caveat for caveat in report.caveats)


def test_report_flags_a_divergent_sequence_separately():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("AATK", []), conf, gene="X")
    assert any("another version or isoform" in caveat for caveat in report.caveats)


def test_a_shorter_record_that_is_not_a_prefix_is_a_version_mismatch():
    """A UniProt update, not an AFDB fragment, even though the model is longer."""
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("KTA", []), conf, gene="X")
    assert any("another version or isoform" in caveat for caveat in report.caveats)
    assert not any("fragments long proteins" in caveat for caveat in report.caveats)


def test_a_longer_record_that_is_not_a_prefix_is_a_version_mismatch():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("GGMKTACG", []), conf, gene="X")
    assert any("another version or isoform" in caveat for caveat in report.caveats)
    assert not any("fragments long proteins" in caveat for caveat in report.caveats)


@pytest.mark.parametrize("feature_type", ["SIGNAL", "TRANSIT", "PROPEP"])
def test_report_warns_about_cleaved_segments(feature_type):
    """Including a C-terminal propeptide: ART3's GPI-anchor signal is one."""
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("MKTA", [Feature(feature_type, 3, 4)]), conf, gene="X")
    assert any("Cleaved segments" in caveat for caveat in report.caveats)


def test_report_always_carries_the_standing_caveat():
    conf = StructureConfidence("P00001", (90.0,) * 4, "MKTA")
    report = build_report(record("MKTA", []), conf)
    assert "pLDDT is the model's confidence" in report.caveats[0]


def test_a_feature_spanning_the_whole_model_is_not_placed():
    """Its mean pLDDT is the report's own, so the row would only repeat it.

    UniProt annotates whole-protein features freely -- `CHAIN 1..N` on every
    single-chain entry, and interaction `REGION`s that cover most of a scaffold --
    and averaging pLDDT over all of them says nothing about any part.
    """
    conf = StructureConfidence("P00001", (95.0, 93.0, 20.0, 18.0), "MKTA")
    rec = record(
        "MKTA",
        [
            Feature("CHAIN", 1, 4, note="Whole product"),
            Feature("REGION", 1, 2, note="Interaction with X"),
        ],
    )
    rows = feature_confidence(rec, conf)
    assert [(r.feature_type, r.start, r.end) for r in rows] == [("REGION", 1, 2)]


def test_a_propeptide_and_its_mature_chain_are_placed_separately():
    """A cleaved pro-region models poorly while the mature chain need not.

    Reporting only the model-wide mean for a secreted pro-protein hides that
    split, which is why both feature types are placed.
    """
    conf = StructureConfidence("P00001", (20.0, 18.0, 95.0, 93.0), "MKTA")
    rec = record("MKTA", [Feature("PROPEP", 1, 2), Feature("CHAIN", 3, 4)])
    rows = feature_confidence(rec, conf)
    assert [(r.feature_type, r.verdict.value) for r in rows] == [
        ("PROPEP", "likely_disordered"),
        ("CHAIN", "well_ordered"),
    ]


def test_report_warns_when_the_entry_is_not_evidence_at_protein_level():
    """AFDB models conceptual ORFs too, and a confident one is not a protein.

    The case this came from is ATP6AP1L, a transcribed unitary pseudogene whose
    224-residue conceptual sequence carries a pLDDT-95 transmembrane helix.
    """
    conf = StructureConfidence("P00001", (95.0,) * 4, "MKTA")
    rec = record("MKTA", [])
    rec.protein_existence = 2
    report = build_report(rec, conf, gene="X")
    assert any("evidence at transcript level" in caveat for caveat in report.caveats)


def test_report_does_not_warn_about_existence_for_a_protein_level_entry():
    conf = StructureConfidence("P00001", (95.0,) * 4, "MKTA")
    rec = record("MKTA", [])
    rec.protein_existence = 1
    report = build_report(rec, conf, gene="X")
    marker = "records this entry as PE"
    assert not any(marker in caveat for caveat in report.caveats)
    # The negative above is only meaningful if the marker is the wording a
    # non-protein-level entry actually emits.
    rec.protein_existence = 3
    assert any(marker in caveat for caveat in build_report(rec, conf, gene="X").caveats)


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
    assert data["low_confidence_spans"] == [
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


# -- Disulfide pairings: the one check read from coordinates, not confidence -----


def cys_pair_model(
    sg_gap: float | None, plddt: float = 95.0, ca_gap: float = 5.5
) -> str:
    """A five-residue model with cysteines at 2 and 5, their Sγ `sg_gap` Å apart.

    Sγ is left off both cysteines when `sg_gap` is None, which is the model file
    the Cα-Cα fallback has to cope with.
    """
    return pdb_coords(
        [
            ("M", plddt, (0.0, 0.0, 0.0), None),
            (
                "C",
                plddt,
                (10.0, 0.0, 0.0),
                None if sg_gap is None else (11.0, 0.0, 0.0),
            ),
            ("K", plddt, (0.0, 10.0, 0.0), None),
            ("K", plddt, (0.0, 20.0, 0.0), None),
            (
                "C",
                plddt,
                (10.0 + ca_gap, 0.0, 0.0),
                None if sg_gap is None else (11.0 + sg_gap, 0.0, 0.0),
            ),
        ]
    )


def placed(
    sg_gap: float | None,
    *,
    plddt: float = 95.0,
    ca_gap: float = 5.5,
    features: list[Feature] | None = None,
    sequence: str = "MCKKC",
    model: str | None = None,
):
    """Every DISULFID row for a model built to order."""
    text = model if model is not None else cys_pair_model(sg_gap, plddt, ca_gap)
    return disulfide_placement(
        record(
            sequence, features if features is not None else [Feature("DISULFID", 2, 5)]
        ),
        parse_pdb_geometry(text, "P00001"),
        parse_pdb_confidence(text, "P00001"),
    )


def test_parse_pdb_geometry_keeps_ca_for_all_and_sg_for_cysteines():
    geometry = parse_pdb_geometry(cys_pair_model(2.04), "P00001")
    assert geometry.length == 5
    assert geometry.cysteines() == [2, 5]
    assert geometry.at(1).sg is None
    assert geometry.at(3).residue == "K"
    assert geometry.at(99) is None


def test_parse_pdb_geometry_rejects_a_residue_with_no_ca():
    text = cys_pair_model(2.04)
    kept = [
        line
        for line in text.splitlines()
        if not (line.startswith("ATOM") and line[22:26].strip() == "3")
    ]
    with pytest.raises(ValueError, match="not contiguous"):
        parse_pdb_geometry("\n".join(kept), "P00001")


def test_a_pairing_the_model_forms_is_bonded():
    row = placed(2.04)[0]
    assert (row.first, row.second) == (2, 5)
    assert row.verdict is DisulfideVerdict.BONDED
    assert row.sg_distance == 2.04
    assert row.ca_distance == 5.5
    assert row.min_plddt == 95.0
    assert "forms this bond" in row.comment


def test_sulfurs_short_of_bonding_distance_are_adjacent():
    """A reduced pair: facing each other, bond not drawn."""
    row = placed(3.6)[0]
    assert row.verdict is DisulfideVerdict.ADJACENT
    assert "not at bonding distance" in row.comment


def test_a_pairing_the_model_does_not_form_is_separated():
    row = placed(12.0, ca_gap=14.0)[0]
    assert row.verdict is DisulfideVerdict.SEPARATED
    assert row.sg_distance == 12.0
    assert "confidently modelled" in row.comment


def test_a_separated_pairing_in_a_low_confidence_region_is_not_pressed():
    """The same geometry says nothing where the model is unsure of it."""
    row = placed(12.0, plddt=30.0, ca_gap=14.0)[0]
    assert row.verdict is DisulfideVerdict.SEPARATED
    assert "says little" in row.comment


def test_an_alternate_connectivity_is_not_pressed_when_the_model_picks_another():
    """UniProt's `/note="Alternate"` rows are mutually exclusive by construction.

    ENDOU is the case: six of its fourteen pairings are alternates, and all six
    read `separated` against whichever connectivity the model actually formed.
    """
    row = placed(
        12.0, ca_gap=14.0, features=[Feature("DISULFID", 2, 5, note="Alternate")]
    )[0]
    assert row.verdict is DisulfideVerdict.SEPARATED
    assert row.alternate is True
    assert "is not a discrepancy" in row.comment
    assert "worth reading" not in row.comment


def test_an_alternate_pairing_is_left_out_of_the_unformed_caveat():
    text = cys_pair_model(12.0, ca_gap=14.0)
    report = build_report(
        record("MCKKC", [Feature("DISULFID", 2, 5, note="Alternate")]),
        parse_pdb_confidence(text, "P00001"),
        geometry=parse_pdb_geometry(text, "P00001"),
        gene="X",
    )
    assert report.disulfide_placement[0].verdict is DisulfideVerdict.SEPARATED
    assert not any("does not form" in c for c in report.caveats)


def test_an_interchain_annotation_reports_whether_the_model_leaves_it_free():
    """UniProt writes an interchain bond as one position; a monomer has no partner."""
    row = placed(2.04, features=[Feature("DISULFID", 2, 2, note="Interchain")])[0]
    assert row.verdict is DisulfideVerdict.UNPAIRED
    assert row.interchain and row.second is None
    assert (row.nearest_cysteine, row.nearest_sg_distance) == (5, 2.04)
    assert row.note == "Interchain"
    # Here the nearest cysteine is at bonding distance, so the monomer pairs it.
    assert "bonds it to Cys5" in row.comment


def test_an_interchain_cysteine_the_model_leaves_free_says_so():
    row = placed(9.0, ca_gap=11.0, features=[Feature("DISULFID", 2, 2)])[0]
    assert row.nearest_sg_distance == 9.0
    assert "leaves this one free" in row.comment


def test_a_pairing_outside_the_model_is_out_of_range():
    row = placed(2.04, features=[Feature("DISULFID", 2, 99)])[0]
    assert row.verdict is DisulfideVerdict.OUT_OF_RANGE
    assert row.sg_distance is None and row.ca_distance is None


def test_a_pairing_whose_positions_are_not_cysteines_is_not_placed():
    """The model is built on another sequence version, so nothing lines up."""
    model = pdb_coords(
        [
            (residue, 95.0, (float(i), 0.0, 0.0), None)
            for i, residue in enumerate("MKKKA", start=1)
        ]
    )
    row = placed(None, model=model, sequence="MCKKC")[0]
    assert row.verdict is DisulfideVerdict.NOT_A_CYSTEINE
    assert "K2" in row.comment and "A5" in row.comment


@pytest.mark.parametrize(
    "ca_gap,verdict",
    [(5.5, DisulfideVerdict.ADJACENT), (14.0, DisulfideVerdict.SEPARATED)],
)
def test_without_sg_atoms_the_call_falls_back_to_ca_distance(ca_gap, verdict):
    """And never claims a bond: the bond itself is not in the file."""
    row = placed(None, ca_gap=ca_gap)[0]
    assert row.verdict is verdict
    assert row.sg_distance is None
    assert row.ca_distance == ca_gap
    assert "no Sγ atom" in row.comment


def test_disulfid_is_not_placed_as_a_confidence_feature():
    """Its span is the loop between the cysteines, whose mean pLDDT says nothing."""
    assert "DISULFID" not in REVIEW_FEATURE_TYPES
    text = cys_pair_model(2.04)
    rows = feature_confidence(
        record("MCKKC", [Feature("DISULFID", 2, 5)]),
        parse_pdb_confidence(text, "P00001"),
    )
    assert rows == []


def test_build_report_carries_the_pairings_and_the_disulfide_caveat():
    text = cys_pair_model(2.04)
    report = build_report(
        record("MCKKC", [Feature("DISULFID", 2, 5)]),
        parse_pdb_confidence(text, "P00001"),
        geometry=parse_pdb_geometry(text, "P00001"),
        gene="X",
    )
    assert [row.verdict for row in report.disulfide_placement] == [
        DisulfideVerdict.BONDED
    ]
    assert any("weakest kind of corroboration" in c for c in report.caveats)
    assert not any("does not form" in c for c in report.caveats)


def test_build_report_without_geometry_reports_no_pairings():
    """Confidence alone cannot judge a pairing, so the section stays empty."""
    text = cys_pair_model(2.04)
    report = build_report(
        record("MCKKC", [Feature("DISULFID", 2, 5)]),
        parse_pdb_confidence(text, "P00001"),
        gene="X",
    )
    assert report.disulfide_placement == []
    assert not any("weakest kind of corroboration" in c for c in report.caveats)


def test_build_report_caveats_an_unformed_pairing_the_model_is_sure_of():
    text = cys_pair_model(12.0, ca_gap=14.0)
    report = build_report(
        record("MCKKC", [Feature("DISULFID", 2, 5)]),
        parse_pdb_confidence(text, "P00001"),
        geometry=parse_pdb_geometry(text, "P00001"),
        gene="X",
    )
    caveat = [c for c in report.caveats if "does not form" in c]
    assert len(caveat) == 1
    assert "2..5" in caveat[0]


def test_report_to_dict_emits_the_pairings():
    text = cys_pair_model(2.04)
    data = report_to_dict(
        build_report(
            record(
                "MCKKC",
                [
                    Feature("DISULFID", 2, 5, evidence="ECO:0000269|PubMed:1"),
                    Feature("DISULFID", 5, 5, note="Interchain"),
                ],
            ),
            parse_pdb_confidence(text, "P00001"),
            geometry=parse_pdb_geometry(text, "P00001"),
        )
    )
    bonded, interchain = data["disulfide_placement"]
    assert bonded["first"] == 2 and bonded["second"] == 5
    assert bonded["verdict"] == "bonded"
    assert bonded["sg_distance"] == 2.04
    assert bonded["evidence"] == "ECO:0000269|PubMed:1"
    assert "interchain" not in bonded
    # The one-sided row carries no pair distance, and says what it has instead.
    assert interchain["interchain"] is True and "second" not in interchain
    assert interchain["verdict"] == "unpaired"
    assert interchain["nearest_cysteine"] == 2
    assert "sg_distance" not in interchain
    json.dumps(data)


# -- Membrane segments: where the confidence decomposition puts them ------------


def membrane_model(
    length: int,
    ordered: list[tuple[int, int]],
    *,
    high: float = 95.0,
    low: float = 40.0,
) -> StructureConfidence:
    """A model of `length` residues confident only over the given 1-based blocks."""
    plddt = [low] * length
    for start, end in ordered:
        for position in range(start, end + 1):
            plddt[position - 1] = high
    return StructureConfidence("P00001", tuple(plddt), "M" * length)


def test_a_segment_in_its_own_terminal_block_is_read_as_separate():
    """The Mtr anchored case: a C-terminal helix behind a low-confidence linker.

    O27227 is the worked example -- `TRANSMEM` 219-237 of 238, in an ordered block
    204-238 that a 43.8-pLDDT linker separates from the folded body.
    """
    conf = membrane_model(238, [(1, 168), (184, 238)])
    rec = record("M" * 238, [Feature("TRANSMEM", 219, 237, note="Helical")])
    (row,) = membrane_placement(rec, conf)
    assert row.context is MembraneContext.OWN_ORDERED_BLOCK
    assert (row.block_start, row.block_end) == (184, 238)
    assert (row.ordered_before, row.ordered_after) == (35, 1)
    assert row.segments_in_block == 1
    assert row.linker_before is True and row.linker_after is False


def test_a_segment_inside_a_folded_block_is_read_as_inside_it():
    """The Mtr soluble case: the rule's own prediction, inside the cobamide domain.

    O27134 carries `TRANSMEM` 102-118 inside the single ordered block 4-170, and
    scores *higher* there (97.1) than the real anchor does -- which is why
    confidence alone cannot separate the two and the block decomposition must.
    """
    conf = membrane_model(183, [(4, 170)])
    rec = record("M" * 183, [Feature("TRANSMEM", 102, 118, note="Helical")])
    (row,) = membrane_placement(rec, conf)
    assert row.context is MembraneContext.WITHIN_LARGER_BLOCK
    assert (row.ordered_before, row.ordered_after) == (98, 52)
    assert "inside" in row.comment


def test_the_longer_ordered_flank_decides_not_the_shorter():
    """D9PXT1's helix sits 17 residues in, and is still inside the folded block.

    A 17-residue N-terminal flank is too short to fold on its own, so a rule keyed
    on the near side would call this an N-terminal anchor; the 133 ordered residues
    on the far side are what say the model packed the helix into a domain.
    """
    conf = membrane_model(185, [(5, 171)])
    rec = record("M" * 185, [Feature("TRANSMEM", 22, 38, note="Helical")])
    (row,) = membrane_placement(rec, conf)
    assert (row.ordered_before, row.ordered_after) == (17, 133)
    assert row.context is MembraneContext.WITHIN_LARGER_BLOCK


def test_several_segments_in_one_block_read_as_one_membrane_domain():
    """A polytopic transporter: the helices share a block, so neither is 'inside' it."""
    conf = membrane_model(200, [(10, 190)])
    rec = record(
        "M" * 200,
        [
            Feature("TRANSMEM", 20, 40, note="Helical"),
            Feature("TRANSMEM", 60, 80, note="Helical"),
            Feature("INTRAMEM", 100, 115, note="Helical"),
        ],
    )
    rows = membrane_placement(rec, conf)
    assert [row.context for row in rows] == [MembraneContext.SHARED_ORDERED_BLOCK] * 3
    assert {row.segments_in_block for row in rows} == {3}


def test_a_segment_that_only_edges_into_the_block_does_not_share_it():
    """`segments_in_block` is what the block holds, not what touches it.

    A helix whose own block is the next one along can overlap this one by a
    residue or two, and counting that would read a single anchor as polytopic.
    """
    conf = membrane_model(200, [(1, 100), (104, 200)])
    rec = record(
        "M" * 200,
        [Feature("TRANSMEM", 95, 105), Feature("TRANSMEM", 150, 170)],
    )
    first, second = membrane_placement(rec, conf)
    assert (first.block_start, first.block_end) == (1, 100)
    assert (second.block_start, second.block_end) == (104, 200)
    assert (first.segments_in_block, second.segments_in_block) == (1, 1)
    assert first.segments_in_entry == 2
    assert second.context is MembraneContext.WITHIN_LARGER_BLOCK


def test_a_clipped_segment_declares_the_part_the_model_covers():
    """As `feature_confidence` does: AFDB fragments, and records drift."""
    conf = membrane_model(60, [(1, 60)])
    rec = record("M" * 80, [Feature("TRANSMEM", 50, 75)])
    (row,) = membrane_placement(rec, conf)
    assert row.clipped is True
    assert (row.assessed_start, row.assessed_end) == (50, 60)
    assert row.ordered_after == 0
    emitted = _membrane_dict(row)
    assert emitted["clipped"] is True
    assert (emitted["assessed_start"], emitted["assessed_end"]) == (50, 60)
    # The comment is the field a reviewer quotes, so it says so too: the flanks it
    # reports are measured over the covered part alone.
    assert "covers only 50..60 of the segment" in row.comment
    # A segment the model covers entirely says nothing about clipping.
    (whole,) = membrane_placement(record("M" * 60, [Feature("TRANSMEM", 50, 60)]), conf)
    assert whole.clipped is False
    assert "clipped" not in _membrane_dict(whole)
    assert "covers only" not in whole.comment


def test_a_segment_the_model_is_unsure_of_has_no_block():
    conf = membrane_model(60, [(1, 20)])
    rec = record("M" * 60, [Feature("TRANSMEM", 30, 50)])
    (row,) = membrane_placement(rec, conf)
    assert row.context is MembraneContext.NOT_IN_ORDERED_BLOCK
    assert row.block_start is None and row.ordered_before is None


def test_a_segment_beyond_the_model_is_out_of_range():
    conf = membrane_model(40, [(1, 40)])
    rec = record("M" * 40, [Feature("TRANSMEM", 60, 80)])
    (row,) = membrane_placement(rec, conf)
    assert row.context is MembraneContext.OUT_OF_RANGE
    assert row.block_start is None


def test_only_membrane_features_are_placed_this_way():
    conf = membrane_model(120, [(1, 120)])
    rec = record(
        "M" * 120,
        [
            Feature("TRANSMEM", 50, 70),
            Feature("DOMAIN", 1, 40),
            Feature("SIGNAL", 1, 20),
        ],
    )
    assert [row.feature_type for row in membrane_placement(rec, conf)] == ["TRANSMEM"]


def test_build_report_carries_the_rows_and_caveats_an_interior_segment():
    conf = membrane_model(183, [(4, 170)])
    report = build_report(
        record("M" * 183, [Feature("TRANSMEM", 102, 118, note="Helical")]),
        conf,
        gene="X",
    )
    assert [row.context.value for row in report.membrane_placement] == [
        "within_larger_block"
    ]
    caveat = [c for c in report.caveats if "102..118" in c]
    assert len(caveat) == 1
    assert "membrane anchor" in caveat[0]


def test_build_report_does_not_caveat_a_segment_in_its_own_block():
    conf = membrane_model(238, [(1, 168), (184, 238)])
    report = build_report(
        record("M" * 238, [Feature("TRANSMEM", 219, 237)]), conf, gene="X"
    )
    marker = "membrane anchor"
    assert not any(marker in caveat for caveat in report.caveats)
    # The negative only means something if an interior segment does emit it.
    interior = build_report(
        record("M" * 238, [Feature("TRANSMEM", 80, 100)]), conf, gene="X"
    )
    assert any(marker in caveat for caveat in interior.caveats)


def test_report_to_dict_emits_the_membrane_rows():
    conf = membrane_model(238, [(1, 168), (184, 238)])
    data = report_to_dict(
        build_report(
            record(
                "M" * 238,
                [
                    Feature(
                        "TRANSMEM",
                        219,
                        237,
                        note="Helical",
                        evidence="ECO:0000255|HAMAP-Rule:MF_01093",
                    )
                ],
            ),
            conf,
            gene="X",
        )
    )
    (row,) = data["membrane_placement"]
    assert row["feature_type"] == "TRANSMEM"
    assert (row["start"], row["end"]) == (219, 237)
    assert row["context"] == "own_ordered_block"
    assert (row["block_start"], row["block_end"]) == (184, 238)
    assert row["linker_before"] is True
    assert row["evidence"] == "ECO:0000255|HAMAP-Rule:MF_01093"
    yaml.safe_dump(data)
    json.dumps(data)


def test_a_report_with_no_membrane_feature_emits_an_empty_list():
    conf = membrane_model(40, [(1, 40)])
    data = report_to_dict(build_report(record("M" * 40, []), conf))
    assert data["membrane_placement"] == []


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

    def fake_get(url: str) -> str:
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


def test_fetch_model_reuses_a_prediction_it_is_given(tmp_path, monkeypatch):
    """`--refresh` must not download the prediction record twice for its pdbUrl."""
    calls: list[str] = []

    def fake_get(url: str) -> str:
        calls.append(url)
        if url.startswith(afdb.PREDICTION_API.format(accession="")[:40]):
            return json.dumps(PAYLOAD)
        return pdb_text("MKTA", [95.0, 93.0, 20.0, 18.0])

    monkeypatch.setattr(afdb, "_get", fake_get)
    entry = afdb.fetch_prediction("P00001", cache_dir=tmp_path, refresh=True)
    afdb.fetch_model("P00001", cache_dir=tmp_path, refresh=True, entry=entry)
    assert calls == [
        afdb.PREDICTION_API.format(accession="P00001"),
        PAYLOAD[0]["pdbUrl"],
    ]


def test_load_paths_do_not_reach_the_network(tmp_path, monkeypatch):
    def forbidden(url: str) -> str:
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


UNIPROT_RECORD = """ID   TEST_HUMAN              Reviewed;           6 AA.
AC   P00001;
DT   01-JAN-2000, integrated into UniProtKB/Swiss-Prot.
DT   01-JAN-2000, sequence version 1.
DT   01-JAN-2000, entry version 1.
DE   RecName: Full=Test protein;
GN   Name=TEST;
OS   Homo sapiens (Human).
OC   Eukaryota; Metazoa; Chordata.
OX   NCBI_TaxID=9606;
FT   ACT_SITE        1
FT                   /note="Nucleophile"
FT   DOMAIN          1..4
FT                   /note="Test domain"
SQ   SEQUENCE   6 AA;  600 MW;  0000000000000000 CRC64;
     MKTACG
//
"""


def fake_uniprot_response(text: str, calls: list[str] | None = None, status: int = 200):
    """A stand-in for ``uniprot_http.requests_get`` returning fixed flat-file text."""

    class _Response:
        status_code = status

        def __init__(self, body: str) -> None:
            self.text = body

        def raise_for_status(self) -> None:
            if status >= 400:
                raise AssertionError(f"unexpected raise_for_status on {status}")

    def _get(url: str, **_: object) -> _Response:
        if calls is not None:
            calls.append(url)
        return _Response(text)

    return _get


@pytest.fixture
def gene_folder(tmp_path) -> tuple[Path, Path]:
    """A genes root holding one gene's UniProt record, plus a warm AFDB cache."""
    genes_root = tmp_path / "genes"
    folder = genes_root / "human" / "TEST"
    folder.mkdir(parents=True)
    (folder / "TEST-uniprot.txt").write_text(UNIPROT_RECORD, encoding="utf-8")

    cache_dir = tmp_path / "afdb"
    model = afdb.model_path("P00001", cache_dir)
    model.parent.mkdir(parents=True, exist_ok=True)
    model.write_text(
        pdb_text("MKTACG", [95.0, 93.0, 92.0, 91.0, 20.0, 18.0]), encoding="utf-8"
    )
    afdb.prediction_path("P00001", cache_dir).write_text(
        json.dumps(PAYLOAD), encoding="utf-8"
    )
    return genes_root, cache_dir


def test_report_for_gene_reads_the_gene_folder(gene_folder):
    genes_root, cache_dir = gene_folder
    report = report_for_gene(
        "human", "TEST", genes_root=genes_root, cache_dir=cache_dir
    )
    assert (report.accession, report.gene, report.organism) == (
        "P00001",
        "TEST",
        "human",
    )
    assert report.modelled_length == 6
    assert [
        (row.feature_type, row.verdict.value) for row in report.feature_confidence
    ] == [
        ("ACT_SITE", "well_ordered"),
        ("DOMAIN", "well_ordered"),
    ]


def test_report_for_gene_names_the_fetch_recipe_when_uniprot_is_missing(tmp_path):
    with pytest.raises(FileNotFoundError, match="just fetch-gene human NOPE"):
        report_for_gene("human", "NOPE", genes_root=tmp_path, cache_dir=tmp_path)


def test_report_command_writes_yaml(gene_folder, tmp_path):
    genes_root, cache_dir = gene_folder
    out = tmp_path / "out" / "TEST-afdb.yaml"
    result = CliRunner().invoke(
        alphafold_app,
        [
            "report",
            "human",
            "TEST",
            "--genes-root",
            str(genes_root),
            "--cache-dir",
            str(cache_dir),
            "--output",
            str(out),
        ],
    )
    assert result.exit_code == 0, result.output
    data = yaml.safe_load(out.read_text(encoding="utf-8"))
    assert data["accession"] == "P00001"
    assert data["feature_confidence"][0]["feature_type"] == "ACT_SITE"
    assert any("pLDDT is the model's confidence" in c for c in data["caveats"])


def test_report_command_exits_cleanly_without_a_cached_model(gene_folder, tmp_path):
    genes_root, _ = gene_folder
    result = CliRunner().invoke(
        alphafold_app,
        [
            "report",
            "human",
            "TEST",
            "--genes-root",
            str(genes_root),
            "--cache-dir",
            str(tmp_path / "empty"),
        ],
    )
    assert result.exit_code == 1
    assert "no cached AFDB model" in result.output


def test_cache_status_command_reports_both_states(gene_folder, tmp_path):
    genes_root, cache_dir = gene_folder
    args = ["cache-status", "human", "TEST", "--genes-root", str(genes_root)]
    warm = CliRunner().invoke(alphafold_app, [*args, "--cache-dir", str(cache_dir)])
    assert warm.exit_code == 0
    assert "cached" in warm.output and "not cached" not in warm.output
    cold = CliRunner().invoke(
        alphafold_app, [*args, "--cache-dir", str(tmp_path / "empty")]
    )
    assert cold.exit_code == 0
    assert "not cached" in cold.output


def test_fetch_command_caches_the_model(gene_folder, tmp_path, monkeypatch):
    genes_root, _ = gene_folder
    cache_dir = tmp_path / "fresh"

    def fake_get(url: str) -> str:
        if url.startswith(afdb.PREDICTION_API.format(accession="")[:40]):
            return json.dumps(PAYLOAD)
        return pdb_text("MKTACG", [95.0] * 6)

    monkeypatch.setattr(afdb, "_get", fake_get)
    result = CliRunner().invoke(
        alphafold_app,
        [
            "fetch",
            "human",
            "TEST",
            "--genes-root",
            str(genes_root),
            "--cache-dir",
            str(cache_dir),
        ],
    )
    assert result.exit_code == 0, result.output
    assert "AFDB model v4" in result.output
    assert afdb.model_path("P00001", cache_dir).is_file()


# -- A bare accession: the rule-review form, with no folder under `genes/` -------


@pytest.mark.parametrize(
    "value,expected",
    [
        ("P60484", True),  # the classic [OPQ] form
        ("Q09666", True),
        ("A0A0B4J2F0", True),  # the 10-character form
        ("A2BC19", True),
        ("PTEN", False),  # a gene symbol
        ("human", False),  # an organism folder
        ("P60484-2", False),  # an isoform
        ("p60484", False),  # UniProt accessions are upper case
        ("", False),
    ],
)
def test_is_accession_follows_the_uniprot_pattern(value, expected):
    assert is_accession(value) is expected


def test_resolve_target_reads_a_gene_folder_or_a_bare_accession(gene_folder):
    genes_root, _ = gene_folder
    assert resolve_target("P00001") == ReviewTarget(accession="P00001")
    assert resolve_target("human", "TEST", genes_root) == ReviewTarget(
        accession="P00001", gene="TEST", organism="human"
    )


def test_resolve_target_rejects_one_argument_that_is_not_an_accession():
    with pytest.raises(ValueError, match="neither a UniProt accession"):
        resolve_target("human")


def test_resolve_target_names_the_canonical_accession_for_an_isoform():
    # AFDB keys on the canonical accession; an isoform suffix is a different
    # mistake from forgetting the gene, so it gets its own message.
    with pytest.raises(ValueError, match="pass 'P60484' rather than the isoform"):
        resolve_target("P60484-2")


def test_resolve_target_names_the_fetch_recipe_for_a_missing_folder(tmp_path):
    with pytest.raises(FileNotFoundError, match="just fetch-gene human NOPE"):
        resolve_target("human", "NOPE", tmp_path)


@pytest.fixture
def accession_cache(tmp_path) -> Path:
    """An AFDB cache warm for P00001 with no gene folder anywhere."""
    cache_dir = tmp_path / "afdb"
    model = afdb.model_path("P00001", cache_dir)
    model.parent.mkdir(parents=True, exist_ok=True)
    model.write_text(
        pdb_text("MKTACG", [95.0, 93.0, 92.0, 91.0, 20.0, 18.0]), encoding="utf-8"
    )
    afdb.prediction_path("P00001", cache_dir).write_text(
        json.dumps(PAYLOAD), encoding="utf-8"
    )
    afdb.cached_uniprot_path("P00001", cache_dir).write_text(
        UNIPROT_RECORD, encoding="utf-8"
    )
    return cache_dir


def test_report_for_accession_places_features_without_a_gene_folder(accession_cache):
    report = report_for_accession("P00001", cache_dir=accession_cache)
    assert (report.accession, report.gene, report.organism) == ("P00001", None, None)
    assert report.modelled_length == 6
    assert [
        (row.feature_type, row.verdict.value) for row in report.feature_confidence
    ] == [("ACT_SITE", "well_ordered"), ("DOMAIN", "well_ordered")]
    assert any("pLDDT is the model's confidence" in c for c in report.caveats)


def test_report_for_accession_needs_the_cached_uniprot_record(accession_cache):
    afdb.cached_uniprot_path("P00001", accession_cache).unlink()
    with pytest.raises(afdb.AlphafoldUnavailable, match="no cached UniProt record"):
        report_for_accession("P00001", cache_dir=accession_cache)


def test_report_for_accession_names_the_primary_accession_of_a_secondary_one(tmp_path):
    # An older rule's member list can name an accession UniProt has since made
    # secondary: the record caches under the name asked for, while the model is
    # keyed on the entry's primary accession. Say which to use rather than
    # reporting the model as uncached.
    cache_dir = tmp_path / "afdb"
    record = afdb.cached_uniprot_path("P99999", cache_dir)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(UNIPROT_RECORD, encoding="utf-8")
    with pytest.raises(afdb.AlphafoldUnavailable, match="P99999 is a secondary"):
        report_for_accession("P99999", cache_dir=cache_dir)


def test_report_command_accepts_a_bare_accession(accession_cache, tmp_path):
    out = tmp_path / "P00001-afdb.yaml"
    result = CliRunner().invoke(
        alphafold_app,
        [
            "report",
            "P00001",
            "--cache-dir",
            str(accession_cache),
            "--output",
            str(out),
        ],
    )
    assert result.exit_code == 0, result.output
    data = yaml.safe_load(out.read_text(encoding="utf-8"))
    assert data["accession"] == "P00001"
    assert data["gene"] is None
    assert data["feature_confidence"][0]["feature_type"] == "ACT_SITE"


def test_report_command_rejects_a_single_non_accession_argument(tmp_path):
    result = CliRunner().invoke(
        alphafold_app, ["report", "PTEN", "--cache-dir", str(tmp_path)]
    )
    assert result.exit_code != 0
    assert "neither a UniProt accession" in result.output


def test_fetch_command_caches_the_uniprot_record_for_an_accession(
    tmp_path, monkeypatch
):
    cache_dir = tmp_path / "fresh"

    def fake_get(url: str) -> str:
        if url.startswith(afdb.PREDICTION_API.format(accession="")[:40]):
            return json.dumps(PAYLOAD)
        return pdb_text("MKTACG", [95.0] * 6)

    monkeypatch.setattr(afdb, "_get", fake_get)
    monkeypatch.setattr(
        uniprot_http, "requests_get", fake_uniprot_response(UNIPROT_RECORD)
    )
    result = CliRunner().invoke(
        alphafold_app, ["fetch", "P00001", "--cache-dir", str(cache_dir)]
    )
    assert result.exit_code == 0, result.output
    assert afdb.model_path("P00001", cache_dir).is_file()
    # Without the record there is nothing to place the features against, so the
    # accession form has to cache it where the gene form reads the gene folder.
    assert afdb.cached_uniprot_path("P00001", cache_dir).is_file()
    report = report_for_accession("P00001", cache_dir=cache_dir)
    assert report.accession == "P00001"


def test_fetch_uniprot_record_reads_the_cache_on_the_second_call(tmp_path, monkeypatch):
    calls: list[str] = []
    monkeypatch.setattr(
        uniprot_http, "requests_get", fake_uniprot_response(UNIPROT_RECORD, calls)
    )
    first = afdb.fetch_uniprot_record("P00001", cache_dir=tmp_path)
    second = afdb.fetch_uniprot_record("P00001", cache_dir=tmp_path)
    assert first == second
    assert len(calls) == 1
    assert read_uniprot(first).accession == "P00001"


def test_fetch_uniprot_record_reports_an_unknown_accession(tmp_path, monkeypatch):
    monkeypatch.setattr(
        uniprot_http, "requests_get", fake_uniprot_response("", status=404)
    )
    with pytest.raises(afdb.AlphafoldUnavailable, match="no entry for P00001"):
        afdb.fetch_uniprot_record("P00001", cache_dir=tmp_path)


def test_fetch_command_reports_a_failed_request_as_a_one_liner(tmp_path, monkeypatch):
    # Not a 404 but an exhausted retry: the accession form is looped over a
    # rule's members, so this has to read as a message rather than a traceback.
    def boom(url: str, **_: object):
        raise requests.ConnectionError("connection reset")

    monkeypatch.setattr(uniprot_http, "requests_get", boom)
    result = CliRunner().invoke(
        alphafold_app, ["fetch", "P00001", "--cache-dir", str(tmp_path / "cold")]
    )
    assert result.exit_code == 1
    assert "P00001: request failed: connection reset" in result.output
    assert "Traceback" not in result.output


def test_cache_status_command_reports_the_record_for_an_accession(
    accession_cache, tmp_path
):
    warm = CliRunner().invoke(
        alphafold_app, ["cache-status", "P00001", "--cache-dir", str(accession_cache)]
    )
    assert warm.exit_code == 0
    assert "model cached" in warm.output
    assert "UniProt record cached" in warm.output

    cold = CliRunner().invoke(
        alphafold_app, ["cache-status", "P00001", "--cache-dir", str(tmp_path / "cold")]
    )
    assert cold.exit_code == 0
    assert "model not cached" in cold.output
    assert "UniProt record not cached" in cold.output


@pytest.mark.integration
def test_afdb_round_trip_for_pten(tmp_path):
    """The real AFDB contract: prediction payload, PDB columns, documented numbers.

    Asserts the values quoted in `docs/alphafold.md`, so an AFDB schema change or a
    column shift fails here instead of passing silently against a synthetic file.
    """
    accession = "P60484"  # human PTEN
    entry = afdb.fetch_prediction(accession, cache_dir=tmp_path)
    assert entry.model_url and entry.model_url.endswith(".pdb")
    assert entry.model_version is not None

    afdb.fetch_model(accession, cache_dir=tmp_path, entry=entry)
    record = read_uniprot(FROZEN_REPO / "genes/human/PTEN/PTEN-uniprot.txt")
    confidence = afdb.load_confidence(accession, tmp_path)
    assert confidence.length == 403
    assert confidence.sequence == record.sequence

    report = build_report(record, confidence, entry=entry, gene="PTEN")
    assert report.sequence_matches_uniprot is True
    assert report.mean_plddt == pytest.approx(83.0, abs=1.0)

    placed = {
        (row.feature_type, row.start, row.end): row for row in report.feature_confidence
    }
    act_site = placed[("ACT_SITE", 124, 124)]
    assert act_site.verdict is RegionVerdict.WELL_ORDERED
    domain = placed[("DOMAIN", 14, 185)]
    assert domain.verdict is RegionVerdict.WELL_ORDERED
    assert domain.mean_plddt == pytest.approx(95.2, abs=1.0)
    assert not domain.clipped

    # The known disordered C-terminal tail must come out low-confidence.
    assert any(
        span.start >= 340 and span.end == 403 and span.band is ConfidenceBand.VERY_LOW
        for span in report.low_confidence_spans
    )


@pytest.mark.integration
def test_disulfide_pairings_of_the_artn_cystine_knot(tmp_path):
    """The real pairing case: a cystine knot plus an interchain bond.

    ARTN (artemin) is the gene the pLDDT pilot named as the one a confidence-only
    report could say nothing about. Asserts the numbers quoted in
    `docs/alphafold.md`, so a change in how Sγ is read fails here rather than
    against a synthetic file.
    """
    accession = "Q5T4W7"
    entry = afdb.fetch_prediction(accession, cache_dir=tmp_path)
    afdb.fetch_model(accession, cache_dir=tmp_path, entry=entry)
    record = read_uniprot(FROZEN_REPO / "genes/human/ARTN/ARTN-uniprot.txt")
    report = build_report(
        record,
        afdb.load_confidence(accession, tmp_path),
        geometry=afdb.load_geometry(accession, tmp_path),
        entry=entry,
        gene="ARTN",
    )

    rows = {(row.first, row.second): row for row in report.disulfide_placement}
    # The three intrachain knot bonds, all formed at canonical geometry in a
    # very-high-confidence region.
    for pair in [(123, 188), (150, 216), (154, 218)]:
        row = rows[pair]
        assert row.verdict is DisulfideVerdict.BONDED
        assert row.sg_distance == pytest.approx(2.04, abs=0.1)
        assert row.ca_distance == pytest.approx(5.6, abs=0.5)
        assert row.min_plddt > 90.0

    # Cys187 is annotated as interchain, so a monomer model cannot form it; what
    # it can show is that no intrachain partner takes its place.
    interchain = rows[(187, None)]
    assert interchain.verdict is DisulfideVerdict.UNPAIRED
    assert interchain.nearest_sg_distance > 4.5
    assert "leaves this one free" in interchain.comment

    assert any("weakest kind of corroboration" in c for c in report.caveats)
    assert not any("does not form" in c for c in report.caveats)


@pytest.mark.integration
def test_a_model_of_another_isoform_is_not_called_a_fragment(tmp_path):
    """AFDB serves Q09666 (AHNAK) as isoform 2, 149 aa against a 5,890 aa record.

    The real case the length-only check misdiagnosed: shorter than the record, but
    not a leading fragment of it, so every feature position would have been placed
    against the wrong sequence under a caveat that said otherwise.
    """
    accession = "Q09666"
    entry = afdb.fetch_prediction(accession, cache_dir=tmp_path)
    afdb.fetch_model(accession, cache_dir=tmp_path, entry=entry)
    record = read_uniprot(FROZEN_REPO / "genes/human/AHNAK/AHNAK-uniprot.txt")
    confidence = afdb.load_confidence(accession, tmp_path)
    assert confidence.length < len(record.sequence)
    assert not record.sequence.startswith(confidence.sequence)

    report = build_report(record, confidence, entry=entry, gene="AHNAK")
    assert any("another version or isoform" in caveat for caveat in report.caveats)
    assert not any("fragments long proteins" in caveat for caveat in report.caveats)
