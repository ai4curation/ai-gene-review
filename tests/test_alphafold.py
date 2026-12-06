"""Tests for the AlphaFold Database lookup and confidence-feature extraction."""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.etl.alphafold import (
    AlphaFoldEntry,
    AlphaFoldLookupError,
    ConfidenceBand,
    ConfidenceProfile,
    ConfidenceSpan,
    banded_spans,
    fetch_confidence_profile,
    load_entry,
    load_plddt,
    plddt_band,
    spans_at_or_above,
    spans_below,
)

FIXTURES = Path(__file__).parent / "input" / "alphafold"
PREDICTION_FIXTURE = FIXTURES / "P38113-prediction.json"
CONFIDENCE_FIXTURE = FIXTURES / "P38113-confidence.json"


@pytest.fixture
def entry() -> AlphaFoldEntry:
    return load_entry(PREDICTION_FIXTURE)


@pytest.fixture
def profile(entry: AlphaFoldEntry) -> ConfidenceProfile:
    return ConfidenceProfile(entry=entry, plddt=load_plddt(CONFIDENCE_FIXTURE))


@pytest.mark.parametrize(
    "score,expected",
    [
        (100.0, ConfidenceBand.VERY_HIGH),
        (90.0, ConfidenceBand.VERY_HIGH),
        (89.99, ConfidenceBand.CONFIDENT),
        (70.0, ConfidenceBand.CONFIDENT),
        (69.99, ConfidenceBand.LOW),
        (50.0, ConfidenceBand.LOW),
        (49.99, ConfidenceBand.VERY_LOW),
        (0.0, ConfidenceBand.VERY_LOW),
    ],
)
def test_plddt_band_boundaries(score: float, expected: ConfidenceBand) -> None:
    """Band edges follow AFDB's 50/70/90 cut points, inclusive at the floor."""
    assert plddt_band(score) is expected


def test_banded_spans_partition_the_whole_track() -> None:
    track = [30.0, 35.0, 55.0, 95.0, 96.0, 97.0, 75.0]
    spans = banded_spans(track)
    assert [(span.start, span.end, span.band) for span in spans] == [
        (1, 2, ConfidenceBand.VERY_LOW),
        (3, 3, ConfidenceBand.LOW),
        (4, 6, ConfidenceBand.VERY_HIGH),
        (7, 7, ConfidenceBand.CONFIDENT),
    ]
    # A partition covers every residue exactly once.
    assert sum(span.length for span in spans) == len(track)


def test_banded_spans_min_length_filters_short_runs() -> None:
    track = [30.0, 35.0, 55.0, 95.0, 96.0, 97.0, 75.0]
    assert [(span.start, span.end) for span in banded_spans(track, min_length=2)] == [
        (1, 2),
        (4, 6),
    ]


def test_banded_spans_empty_track() -> None:
    assert banded_spans([]) == []


@pytest.mark.parametrize(
    "offset,expected",
    [(1, (1, 3)), (12, (12, 14))],
)
def test_spans_use_the_models_own_residue_numbering(
    offset: int, expected: tuple[int, int]
) -> None:
    """``offset`` is the residue number of the first score, not an index."""
    spans = spans_below([40.0, 41.0, 42.0, 95.0], offset=offset)
    assert (spans[0].start, spans[0].end) == expected


def test_spans_below_and_above_are_complementary() -> None:
    track = [30.0, 35.0, 95.0, 96.0, 97.0, 45.0, 44.0, 43.0]
    below = spans_below(track)
    above = spans_at_or_above(track)
    assert [(span.start, span.end) for span in below] == [(1, 2), (6, 8)]
    assert [(span.start, span.end) for span in above] == [(3, 5)]
    assert sum(span.length for span in below + above) == len(track)


def test_spans_below_min_length() -> None:
    track = [30.0, 35.0, 95.0, 96.0, 97.0, 45.0, 44.0, 43.0]
    assert [(span.start, span.end) for span in spans_below(track, min_length=3)] == [
        (6, 8)
    ]


def test_filtered_span_lists_are_not_a_partition() -> None:
    """``min_length`` drops short spans but does not bridge short gaps.

    A track that oscillates across the threshold every few residues leaves those
    residues out of both filtered lists, so "absent from the disordered spans"
    never means "confidently folded". This is real behaviour, not an artefact:
    RETREG1 residues 120-135 do exactly this.
    """
    track = [40.0] * 10 + [75.0, 65.0, 75.0, 65.0, 75.0, 65.0] + [95.0] * 10
    below = spans_below(track, min_length=5)
    above = spans_at_or_above(track, min_length=5)
    assert [(span.start, span.end) for span in below] == [(1, 10)]
    assert [(span.start, span.end) for span in above] == [(17, 26)]
    assert sum(span.length for span in below + above) < len(track)
    # The unfiltered band partition still accounts for every residue.
    assert sum(span.length for span in banded_spans(track)) == len(track)


def test_span_statistics() -> None:
    span = spans_below([40.0, 50.0, 60.0, 95.0])[0]
    assert span.length == 3
    assert span.mean_plddt == 50.0
    assert span.min_plddt == 40.0
    assert span.band is None
    assert "band" not in span.to_dict()


def test_banded_span_to_dict_carries_the_band() -> None:
    span = banded_spans([95.0, 96.0])[0]
    assert span.to_dict() == {
        "start": 1,
        "end": 2,
        "length": 2,
        "band": "VERY_HIGH",
        "mean_plddt": 95.5,
        "min_plddt": 95.0,
    }


def test_entry_fields_come_from_the_api_payload(entry: AlphaFoldEntry) -> None:
    assert entry.accession == "P38113"
    assert entry.entry_id == "AF-P38113-F1"
    assert entry.uniprot_id == "ADH5_YEAST"
    assert entry.gene == "ADH5"
    assert entry.organism.startswith("Saccharomyces cerevisiae")
    assert entry.tax_id == 559292
    assert entry.sequence_length == 351
    assert entry.sequence_start == 1
    assert entry.sequence_end == 351
    assert entry.is_complex is False
    assert entry.global_plddt == pytest.approx(96.0)
    assert entry.plddt_doc_url.endswith(f"-confidence_v{entry.model_version}.json")


def test_entry_from_api_rejects_an_incomplete_payload() -> None:
    with pytest.raises(AlphaFoldLookupError, match="missing required fields"):
        AlphaFoldEntry.from_api({"uniprotAccession": "P38113"})


def test_load_entry_rejects_an_empty_prediction_list(tmp_path: Path) -> None:
    empty = tmp_path / "empty.json"
    empty.write_text("[]")
    with pytest.raises(AlphaFoldLookupError, match="no predictions"):
        load_entry(empty)


def test_load_plddt_rejects_a_document_without_scores(tmp_path: Path) -> None:
    broken = tmp_path / "broken.json"
    broken.write_text('{"residueNumber": 3}')
    with pytest.raises(AlphaFoldLookupError, match="confidenceScore"):
        load_plddt(broken)


def test_plddt_track_matches_the_modelled_sequence(entry: AlphaFoldEntry) -> None:
    assert len(load_plddt(CONFIDENCE_FIXTURE)) == entry.sequence_length


def test_profile_rejects_a_track_of_the_wrong_length(entry: AlphaFoldEntry) -> None:
    with pytest.raises(AlphaFoldLookupError, match="pLDDT track has 3 residues"):
        ConfidenceProfile(entry=entry, plddt=(90.0, 91.0, 92.0))


def test_profile_rejects_an_empty_track(entry: AlphaFoldEntry) -> None:
    with pytest.raises(AlphaFoldLookupError, match="empty pLDDT track"):
        ConfidenceProfile(entry=entry, plddt=())


def test_profile_summary_statistics(profile: ConfidenceProfile) -> None:
    """ADH5 is a well-predicted globular enzyme with a frayed N-terminus."""
    # AFDB's own global metric for this model is 95.98, which is the track mean.
    assert profile.mean_plddt == pytest.approx(95.98, abs=0.005)
    assert profile.confident_fraction > 0.97
    assert profile.n_terminal_disorder == 4
    assert profile.c_terminal_disorder == 0


def test_profile_spans(profile: ConfidenceProfile) -> None:
    """A single sub-threshold residue (Gly342, pLDDT 68.6) splits the fold span.

    ``min_span_length`` drops short spans; it does not bridge short gaps, so the
    one-residue dip is too short to be reported as disorder yet still breaks the
    confident run in two. ``banded_spans`` is where the whole track is visible.
    """
    assert [(span.start, span.end) for span in profile.confident_spans] == [
        (5, 341),
        (343, 351),
    ]
    assert [(span.start, span.end) for span in profile.disordered_spans] == []
    assert (
        sum(span.length for span in profile.banded_spans)
        == profile.entry.sequence_length
    )


def test_profile_min_span_length_controls_what_is_reported(
    entry: AlphaFoldEntry,
) -> None:
    """The frayed four-residue N-terminus is reported only below the cut-off."""
    plddt = load_plddt(CONFIDENCE_FIXTURE)
    strict = ConfidenceProfile(entry=entry, plddt=plddt, min_span_length=5)
    loose = ConfidenceProfile(entry=entry, plddt=plddt, min_span_length=4)
    assert strict.disordered_spans == []
    assert [(span.start, span.end) for span in loose.disordered_spans] == [(1, 4)]


def test_profile_disorder_threshold_is_configurable(entry: AlphaFoldEntry) -> None:
    plddt = load_plddt(CONFIDENCE_FIXTURE)
    strict = ConfidenceProfile(
        entry=entry, plddt=plddt, disorder_threshold=99.0, min_span_length=1
    )
    assert strict.confident_fraction < 0.5
    assert strict.disordered_spans != []


def test_profile_to_dict_is_yaml_serializable(profile: ConfidenceProfile) -> None:
    data = profile.to_dict()
    round_tripped = yaml.safe_load(yaml.safe_dump(data, sort_keys=False))
    assert round_tripped == data
    assert round_tripped["entry"]["accession"] == "P38113"
    assert round_tripped["features"]["confident_spans"][0]["start"] == 5
    assert round_tripped["features"]["banded_spans"][0]["band"] == "VERY_LOW"


def test_span_is_hashable_and_comparable() -> None:
    first = ConfidenceSpan(start=1, end=4, band=None, mean_plddt=50.0, min_plddt=40.0)
    second = ConfidenceSpan(start=1, end=4, band=None, mean_plddt=50.0, min_plddt=40.0)
    assert first == second
    assert len({first, second}) == 1


@pytest.mark.integration
def test_fetch_confidence_profile_live(tmp_path: Path) -> None:
    """End-to-end AFDB lookup; replayed from a VCR cassette in CI."""
    fetched = fetch_confidence_profile("P38113", cache_dir=tmp_path)
    expected = ConfidenceProfile(
        entry=load_entry(PREDICTION_FIXTURE),
        plddt=load_plddt(CONFIDENCE_FIXTURE),
    )
    assert fetched.entry.entry_id == expected.entry.entry_id
    assert fetched.entry.sequence == expected.entry.sequence
    assert fetched.plddt == expected.plddt
    # Both documents were cached, so a second call needs no network.
    assert len(list(tmp_path.glob("*.json"))) == 2


@pytest.mark.integration
def test_fetch_rejects_a_malformed_accession(tmp_path: Path) -> None:
    with pytest.raises(AlphaFoldLookupError):
        fetch_confidence_profile("not-an-accession", cache_dir=tmp_path)
