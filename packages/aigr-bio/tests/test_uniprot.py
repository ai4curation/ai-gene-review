"""The UniProt reader on small made-up records, and the fetcher on a stand-in for UniProt."""

from __future__ import annotations

import io
import json
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest
import requests
from Bio.SeqUtils.CheckSum import crc64

from aigr_bio import uniprot
from aigr_bio.http import PoliteClient
from aigr_bio.uniprot import CrossReference, Feature, MissingEntries, NoEntry

SEQUENCE = "MKTAYIAKQRQISFVKSHFSRQ"
FEATURES = """\
FT   INIT_MET        P12345-2:1
FT                   /note="Removed"
FT   TRANSIT         1..?
FT                   /note="Mitochondrion"
FT   CHAIN           ?..22
FT                   /id="PRO_0000000001"
FT   REGION          ?3..>20
FT   MOD_RES         4
FT                   /note="Phosphoserine"
FT                   /evidence="ECO:0000269|PubMed:1"
FT   MOD_RES         P12345-2:2
FT                   /note="N-acetylalanine"
FT   ACT_SITE        10..12
"""


def flat(accession: str = "P12345", sequence: str = SEQUENCE, features: str = FEATURES) -> str:
    """A complete UniProt flat-file record."""
    checksum = crc64(sequence).removeprefix("CRC-")
    return (
        f"ID   TEST_HUMAN              Reviewed;{len(sequence):>12} AA.\n"
        f"AC   {accession}; Q00001;\n"
        "DT   01-JAN-2000, integrated into UniProtKB/Swiss-Prot.\n"
        "DT   01-JAN-2001, sequence version 3.\n"
        "DT   01-JAN-2026, entry version 77.\n"
        "DE   RecName: Full=Test protein {ECO:0000303|PubMed:1};\n"
        "DE            EC=1.2.3.4 {ECO:0000269|PubMed:1};\n"
        "DE   Contains:\n"
        "DE     RecName: Full=Second domain;\n"
        "DE              EC=2.7.11.-;\n"
        "GN   Name=TST1;2 {ECO:0000303|PubMed:1};\n"
        "GN   Synonyms=TA {ECO:0000303|PubMed:1,\n"
        "GN   ECO:0000303|PubMed:2}, TB;\n"
        "OS   Homo sapiens (Human).\n"
        "OC   Eukaryota; Metazoa.\n"
        "OX   NCBI_TaxID=9606 {ECO:0000312|Proteomes:UP000005640};\n"
        "DR   RefSeq; NP_1.1; NM_1.1. [P12345-2]\n"
        "DR   PANTHER; PTHR1; TEST FAMILY; 1.\n"
        "DR   PANTHER; PTHR1:SF2; TEST SUBFAMILY; 1.\n"
        "PE   1: Evidence at protein level;\n"
        f"{features}"
        f"SQ   SEQUENCE   {len(sequence)} AA;  2500 MW;  {checksum} CRC64;\n"
        f"     {sequence}\n"
        "//\n"
    )


def test_what_a_record_holds() -> None:
    (record,) = uniprot.parse(flat())
    assert (record.accession, record.secondary_accessions) == ("P12345", ("Q00001",))
    assert (record.entry_name, record.reviewed) == ("TEST_HUMAN", True)
    assert (record.organism, record.taxon_id) == ("Homo sapiens (Human)", 9606)
    assert (record.sequence, record.sequence_version) == (SEQUENCE, 3)
    assert (record.entry_version, record.protein_existence, record.release) == (77, 1, None)
    assert record.ec_numbers == ("1.2.3.4", "2.7.11.-"), "of every domain"
    assert record.gene_names == ("TST1;2", "TA", "TB"), "without evidence, however it is wrapped"
    assert record.xrefs("RefSeq") == [CrossReference("RefSeq", "NP_1.1", ("NM_1.1",), "P12345-2")]
    assert [ref.id for ref in record.xrefs("PANTHER")] == ["PTHR1", "PTHR1:SF2"]


def test_features_of_another_isoform_are_given_only_when_asked_for() -> None:
    (record,) = uniprot.parse(flat())
    (own,) = record.features("MOD_RES")
    assert own == Feature(
        type="MOD_RES",
        start=4,
        end=4,
        exact=True,
        isoform=None,
        id=None,
        qualifiers={"note": "Phosphoserine", "evidence": "ECO:0000269|PubMed:1"},
    )
    (other,) = record.features("MOD_RES", isoform="P12345-2")
    assert (other.start, other.note) == (2, "N-acetylalanine")
    assert [f.type for f in record.features()] == [
        "TRANSIT",
        "CHAIN",
        "REGION",
        "MOD_RES",
        "ACT_SITE",
    ]
    assert len(record.all_features) == 7


def test_positions_uniprot_is_not_sure_of() -> None:
    (record,) = uniprot.parse(flat())
    placed = {f.type: (f.start, f.end, f.exact) for f in record.features()}
    assert placed["TRANSIT"] == (1, None, False)
    assert placed["CHAIN"] == (None, 22, False)
    assert placed["REGION"] == (3, 20, False)
    assert placed["ACT_SITE"] == (10, 12, True)
    assert record.features("CHAIN")[0].id == "PRO_0000000001"


def test_residues() -> None:
    (record,) = uniprot.parse(flat())
    assert record.residues(record.features("MOD_RES")[0]) == "A"
    assert record.residues(record.features("ACT_SITE")[0]) == "RQI"
    with pytest.raises(ValueError, match="unknown position"):
        record.residues(record.features("TRANSIT")[0])
    with pytest.raises(ValueError, match="isoform P12345-2"):
        record.residues(record.features("MOD_RES", isoform="P12345-2")[0])


@pytest.mark.parametrize("extra", ["", "\n", "\n\n"])
def test_read(tmp_path: Path, extra: str) -> None:
    path = tmp_path / "a.txt"
    path.write_text(flat() + extra)
    assert uniprot.read(path) == uniprot.read(str(path)) == uniprot.parse(flat())[0]


@pytest.mark.parametrize(
    ("text", "problem"),
    [
        ("", "found 0"),
        (flat() + flat("P99999"), "found 2"),
        (flat()[:600], "stops in the middle"),
        (flat().replace(SEQUENCE, SEQUENCE[:-1]), "length and checksum"),
        (flat().replace(SEQUENCE, SEQUENCE[::-1]), "length and checksum"),
        ("".join(line for line in flat().splitlines(True) if line[:2] != "SQ"), "a.txt: "),
        ("".join(line for line in flat().splitlines(True) if line[:2] != "PE"), "no PE line"),
        ("<html>Service unavailable</html>\n//\n", "a.txt: "),
    ],
)
def test_a_bad_file_raises_and_names_it(tmp_path: Path, text: str, problem: str) -> None:
    path = tmp_path / "a.txt"
    path.write_text(text)
    with pytest.raises(ValueError, match=problem) as caught:
        uniprot.read(path)
    assert str(path) in str(caught.value)


#: A0A0B4J2F0 lists no isoforms, so UniProt answers for A0A0B4J2F0-1 with the entry itself.
LIVE = {"P12345", "P12345-2", "Q9ZSD4", "A0A0B4J2F0"}
ANSWERED_AS = {"A0A0B4J2F0-1": "A0A0B4J2F0", "P29358-1": "P29358", "C0H4F3-1": "C0H4F3"}
INACTIVE: dict[str, dict[str, Any]] = {
    "P29358": {"inactiveReasonType": "DEMERGED", "mergeDemergeTo": ["P68250", "P68251"]},
    "C0H4F3": {"inactiveReasonType": "DELETED", "deletedReason": "Deleted from source"},
}
MERGED = {"Q15086": "P04637"}


class FakeUniProt:
    """Answers as rest.uniprot.org does, two records to a page."""

    def __init__(self) -> None:
        self.urls: list[str] = []

    def get(self, url: str, **kwargs: Any) -> requests.Response:
        self.urls.append(url)
        response = requests.Response()
        response.url, response.status_code = url, 200
        response.headers["X-UniProt-Release"] = "2026_04"
        parts = urlsplit(url)
        if parts.path.endswith("/accessions"):
            query = parse_qs(parts.query)
            start = int(query.get("cursor", ["0"])[0])
            asked = [ANSWERED_AS.get(a, a) for a in query["accessions"][0].split(",")]
            body = "".join(flat(a) for a in asked[start : start + 2] if a in LIVE)
            if start + 2 < len(asked):
                more = url.split("&cursor=")[0] + f"&cursor={start + 2}"
                response.headers["Link"] = f'<{more}>; rel="next"'
        else:
            accession = parts.path.rpartition("/")[2].removesuffix(".json")
            accession = ANSWERED_AS.get(accession, accession)
            entry: dict[str, Any] = {"primaryAccession": MERGED.get(accession, accession)}
            if accession in INACTIVE:
                entry |= {"entryType": "Inactive", "inactiveReason": INACTIVE[accession]}
            elif accession not in MERGED and accession not in LIVE:
                response.status_code = 404
            body = json.dumps(entry)
        response.raw = io.BytesIO(body.encode())
        return response


@pytest.fixture
def site() -> FakeUniProt:
    return FakeUniProt()


@pytest.fixture
def client(site: FakeUniProt) -> PoliteClient:
    return PoliteClient(session=site, sleep=lambda seconds: None)  # type: ignore[arg-type]


def test_fetch(client: PoliteClient) -> None:
    record = uniprot.fetch("P12345", client)
    assert (record.accession, record.sequence, record.release) == ("P12345", SEQUENCE, "2026_04")
    assert uniprot.fetch("P12345-2", client).accession == "P12345-2"


def test_fetch_many_follows_pages_and_keeps_the_order(
    site: FakeUniProt, client: PoliteClient
) -> None:
    wanted = ["Q9ZSD4", "P12345-2", "P12345", "A0A0B4J2F0", "Q9ZSD4"]
    assert list(uniprot.fetch_many(iter(wanted), client)) == wanted[:4]
    assert len(site.urls) == 2


def test_fetch_many_splits_long_lists(
    site: FakeUniProt, client: PoliteClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(uniprot, "BATCH_SIZE", 1)
    assert set(uniprot.fetch_many(sorted(LIVE), client)) == LIVE
    assert len(site.urls) == 4
    assert uniprot.fetch_many([], client) == {}


@pytest.mark.parametrize(
    ("accession", "reason", "replaced_by"),
    [
        ("Q15086", "MERGED", ("P04637",)),
        ("P29358", "DEMERGED", ("P68250", "P68251")),
        ("C0H4F3", "DELETED", ()),
        ("Q00000", "NOT_FOUND", ()),
        ("A0A0B4J2F0-1", "NO_ISOFORMS", ("A0A0B4J2F0",)),
        ("P29358-1", "DEMERGED", ("P68250", "P68251")),
        ("C0H4F3-1", "DELETED", ()),
        ("P12345-9", "NOT_FOUND", ()),
    ],
)
def test_an_accession_without_a_live_entry_raises(
    client: PoliteClient, accession: str, reason: str, replaced_by: tuple[str, ...]
) -> None:
    with pytest.raises(NoEntry, match=accession) as caught:
        uniprot.fetch(accession, client)
    assert (caught.value.reason, caught.value.replaced_by) == (reason, replaced_by)


def test_fetch_many_reports_what_is_missing_and_what_was_found(client: PoliteClient) -> None:
    with pytest.raises(MissingEntries, match="2 of 3 .* Q15086 .* C0H4F3") as caught:
        uniprot.fetch_many(["Q15086", "P12345", "C0H4F3"], client)
    assert list(caught.value.found) == ["P12345"]
    assert list(caught.value.missing) == ["Q15086", "C0H4F3"]


@pytest.mark.parametrize("accession", ["P12345", "P12345-2"])
def test_a_live_entry_that_uniprot_leaves_out_is_not_called_missing(
    client: PoliteClient, monkeypatch: pytest.MonkeyPatch, accession: str
) -> None:
    monkeypatch.setattr(uniprot, "parse", lambda text: [])
    with pytest.raises(ValueError, match=f"no record for {accession}, but says it is live"):
        uniprot.fetch(accession, client)


def test_a_malformed_accession_raises_before_any_request(
    site: FakeUniProt, client: PoliteClient
) -> None:
    with pytest.raises(ValueError, match="'TP53', 'P12345 '"):
        uniprot.fetch_many(["P12345", "TP53", "P12345 "], client)
    assert site.urls == []


def test_pages_that_loop_raise(client: PoliteClient, monkeypatch: pytest.MonkeyPatch) -> None:
    loop = {"next": {"url": f"{uniprot.BASE_URL}/accessions?accessions=P12345"}}
    monkeypatch.setattr(requests.Response, "links", loop)
    with pytest.raises(ValueError, match="loops"):
        uniprot.fetch("P12345", client)
