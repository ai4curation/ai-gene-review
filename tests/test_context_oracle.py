"""Tests for the proteome oracle behind MODULE_CONTEXT conditions."""

from __future__ import annotations

import pytest

from ai_gene_review.context_oracle import (
    Completeness,
    ProteomeInfo,
    check_detector,
    evaluate_cached,
    evaluate_module,
    load_cache,
    load_detector,
    summarise,
)
from ai_gene_review.module_logic import compile_module_file
from tests.frozen_repo import FROZEN_REPO

DETECTOR_PATH = FROZEN_REPO / "rules/curated/context/ubiquitin_transfer_relay.yaml"


@pytest.fixture(scope="module")
def detector():
    det = load_detector(DETECTOR_PATH)
    det.module_path = FROZEN_REPO / det.module_path
    return det


@pytest.fixture(scope="module")
def circuit(detector):
    return compile_module_file(detector.module_path)


def test_detector_covers_every_module_step(detector, circuit) -> None:
    assert check_detector(detector, circuit) == []


def presence(present: set[str], detector) -> dict[str, bool]:
    return {s: s in present for s in detector.signatures}


EUKARYOTE_LIKE = {"IPR045886", "IPR000608", "IPR001841", "IPR000626"}


@pytest.mark.parametrize(
    ("present", "complete", "expected"),
    [
        (EUKARYOTE_LIKE, True, True),
        (EUKARYOTE_LIKE, False, True),
        # SAMP-type archaeon: ThiF-fold E1 only, no UBC E2, no ubiquitin
        ({"IPR045886"}, True, False),
        ({"IPR045886"}, False, None),
        # every enzyme but no modifier (the detector's extra step)
        (EUKARYOTE_LIKE - {"IPR000626"}, True, False),
    ],
)
def test_evaluate_module(detector, circuit, present, complete, expected) -> None:
    assert evaluate_module(detector, presence(present, detector), complete, circuit) is expected


@pytest.mark.parametrize(
    ("ptype", "busco", "level", "complete"),
    [
        ("Reference proteome", 99, "full", True),
        ("Reference proteome", 89, "full", False),
        ("Reference proteome", 99, "partial", False),
        ("Other proteome", 99, "full", False),
        ("Reference proteome", None, "full", False),
    ],
)
def test_completeness(ptype, busco, level, complete) -> None:
    info = ProteomeInfo("UP1", "x", 1, ptype, busco, level)
    assert info.is_complete(Completeness()) is complete


CACHE = load_cache(DETECTOR_PATH)


@pytest.mark.parametrize(
    ("upid", "expected"),
    [
        ("UP000005640", True),   # Homo sapiens
        ("UP000002311", True),   # Saccharomyces cerevisiae
        ("UP000008243", False),  # Haloferax volcanii: SAMP system, no ubiquitin
        ("UP000000242", False),  # Metallosphaera sedula
    ],
)
def test_cached_proteomes_match_known_biology(detector, circuit, upid, expected) -> None:
    """Organisms with a textbook answer, using a frozen excerpt of the cache (no network)."""
    assert evaluate_cached(detector, CACHE[upid], circuit) is expected


@pytest.mark.parametrize("upid", sorted(CACHE))
def test_cached_verdicts_are_consistent(detector, circuit, upid) -> None:
    """False is only ever reported for a complete proteome."""
    entry = CACHE[upid]
    verdict = evaluate_cached(detector, entry, circuit)
    if verdict is False:
        assert ProteomeInfo(**entry["proteome"]).is_complete(detector.completeness)


ARCHAEA = [u for u in CACHE if CACHE[u]["proteome"]["taxon_id"] not in (9606, 559292)]


def test_summary_counts_proteomes_and_proteins_by_verdict(detector, circuit) -> None:
    """Each proteome's rule-matched proteins are added under its own verdict."""
    summary = summarise(detector, CACHE, ARCHAEA, "CR-0003", circuit)
    names = {True: "satisfiable", False: "unsatisfiable", None: "not_evaluated"}
    for verdict, name in names.items():
        upids = [u for u in ARCHAEA if evaluate_cached(detector, CACHE[u], circuit) is verdict]
        assert upids, name
        assert summary[name] == {
            "proteomes": len(upids),
            "proteins": sum(CACHE[u]["rule_matches"]["CR-0003"] for u in upids),
        }
