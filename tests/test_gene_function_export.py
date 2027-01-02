"""Tests for the gemgo GeneFunctionSet exporter, on a small fixture."""

import gzip
import shutil
from pathlib import Path

import pytest
import yaml
from linkml.validator import validate
from typer.testing import CliRunner

from ai_gene_review import gene_function_export as gfe
from ai_gene_review.cli import app

DATA = Path(__file__).parent / "data" / "gene_function_export"
CFG = gfe.TaxonConfig(1, "Test organism", "TEST")
CACHE_NAMES = {
    "uniprot": "uniprot_1.json",
    "uniprot_locations": "uniprot_locations.tsv",
    "goa": "goa_1_mf_cc.tsv",
    "rhea_directions": "rhea-directions.tsv",
    "rhea2go": "rhea2go.tsv",
    "rhea2ec": "rhea2ec.tsv",
    "go": "go-basic.obo",
}


def fixture_inputs() -> gfe.InputFiles:
    return gfe.InputFiles(
        uniprot=DATA / "uniprot.json",
        uniprot_locations=DATA / "uniprot_locations.tsv",
        goa=DATA / "goa.tsv",
        rhea_directions=DATA / "rhea-directions.tsv",
        rhea2go=DATA / "rhea2go.tsv",
        rhea2ec=DATA / "rhea2ec.tsv",
        go=DATA / "go.obo",
    )


@pytest.fixture(scope="module")
def gfs() -> dict:
    return gfe.build_gene_function_set(
        CFG,
        fixture_inputs(),
        DATA / "genes" / "TEST",
        DATA / "gocams",
        repo_root=DATA,
    )


@pytest.fixture(scope="module")
def genes(gfs: dict) -> dict:
    return {g["id"]: g for g in gfs["genes"]}


def activity(gene: dict, mf: str | None, qualifier: str = "ENABLES") -> dict:
    hits = [
        a
        for a in gene.get("activities", [])
        if (a.get("molecular_function") or {}).get("id") == mf
        and a["qualifier"] == qualifier
    ]
    assert len(hits) == 1, hits
    return hits[0]


def sources(item: dict) -> list[str]:
    return sorted(s["source"] for s in item["support"])


def test_conforms_to_schema(gfs: dict) -> None:
    report = validate(gfs, str(gfe.SCHEMA_PATH), "GeneFunctionSet")
    assert not report.results, [r.message for r in report.results]


def test_gene_ids(genes: dict) -> None:
    assert genes["UniProtKB:P00001"]["gene_ids"] == [
        "OLN:b0001",
        "NCBIGene:100",
        "symbol:abc",
    ]
    assert genes["UniProtKB:Q00002"]["gene_ids"] == [
        "ORF:CG0002",
        "FlyBase:FBgn0000002",
        "ENSEMBL:ENSG01",
        "symbol:xyz",
    ]


def test_uniprot_and_goa_merge_on_same_reactions_and_term(genes: dict) -> None:
    act = activity(genes["UniProtKB:P00001"], "GO:0000001")
    assert act["reactions"] == ["RHEA:10000"]  # directional 10001 -> master
    assert act["ec_numbers"] == ["EC:1.1.1.1"]
    assert sources(act) == ["AIGR_REVIEW", "GOA", "GOA", "UNIPROT_CATALYTIC_ACTIVITY"]
    goa = {s["reference"]: s for s in act["support"] if s["source"] == "GOA"}
    assert goa["GO_REF:0000003"]["derived_from_uniprot"] is True
    assert goa["PMID:1"]["derived_from_uniprot"] is False
    assert goa["PMID:1"]["review_action"] == "ACCEPT"
    assert "review_action" not in goa["GO_REF:0000003"]
    assert act["status"] == "ASSERTED"


def test_rhea_compound_ids_are_not_reactions(gfs: dict) -> None:
    """Regression: RHEA-COMP ids listed under database Rhea are not reactions."""
    reactions = {
        r
        for g in gfs["genes"]
        for a in g.get("activities", [])
        for r in a.get("reactions", [])
    }
    assert reactions == {"RHEA:10000", "RHEA:20000"}


def test_flybase_table_adds_missing_flybase_ids(tmp_path: Path) -> None:
    """Entries without a FlyBase xref get one from FlyBase's UniProt table."""
    table = tmp_path / "fbgn_NAseq_Uniprot.tsv.gz"
    with gzip.open(table, "wt") as fh:
        fh.write((DATA / "fbgn_NAseq_Uniprot.tsv").read_text())
    assert gfe.load_flybase_uniprot(table) == {
        "P00001": ["FlyBase:FBgn0000001"],  # the Dsim row is ignored
        "Q00002": ["FlyBase:FBgn0000002", "FlyBase:FBgn0000003"],
    }
    inputs = fixture_inputs()
    inputs.flybase_uniprot = table
    stats = gfe.ExportStats()
    built = gfe.build_gene_function_set(
        CFG,
        inputs,
        DATA / "genes" / "TEST",
        DATA / "gocams",
        repo_root=DATA,
        stats=stats,
    )
    ids = {g["id"]: g["gene_ids"] for g in built["genes"]}
    assert ids["UniProtKB:P00001"] == [
        "OLN:b0001",
        "NCBIGene:100",
        "FlyBase:FBgn0000001",
        "symbol:abc",
    ]
    # FlyBase also maps Q00002 to a second gene: both kept, UniProt's first.
    assert ids["UniProtKB:Q00002"] == [
        "ORF:CG0002",
        "FlyBase:FBgn0000002",
        "ENSEMBL:ENSG01",
        "FlyBase:FBgn0000003",
        "symbol:xyz",
    ]
    assert stats.flybase_ids_added == 2
    assert stats.flybase_uniprot_disagreements == 1
    # The added FBgn joins the GO-CAM activity enabled by FB:FBgn0000001
    # (as for ArgRS-m, A0A0B4KFA0 / FBgn0037526, which UniProt does not link).
    gene = {g["id"]: g for g in built["genes"]}["UniProtKB:P00001"]
    gocam = [
        s for s in activity(gene, "GO:0000001")["support"] if s["source"] == "GOCAM"
    ]
    assert [s["record"] for s in gocam] == ["gomodel:m1|gomodel:m1/a3"]


def test_flybase_table_without_table_misses_gocam(genes: dict) -> None:
    """Without the table, P00001 has no FlyBase id and the a3 join is absent."""
    act = activity(genes["UniProtKB:P00001"], "GO:0000001")
    assert "GOCAM" not in sources(act)


def write_gz(path: Path, text: str) -> Path:
    with gzip.open(path, "wt") as fh:
        fh.write(text)
    return path


def test_flybase_table_columns_found_by_header(tmp_path: Path) -> None:
    header = (
        "## UniprotKB/Swiss-Prot/TrEMBL_accession\tprimary_FBgn#\torganism_abbreviation"
    )
    text = "## gene_symbol\t" + header[3:] + "\nabc\tP1\tFBgn1\tDmel\n"
    table = write_gz(tmp_path / "reordered.tsv.gz", text)
    assert gfe.load_flybase_uniprot(table) == {"P1": ["FlyBase:FBgn1"]}


@pytest.mark.parametrize(
    "text",
    [
        "## gene_symbol\torganism_abbreviation\tFBgn\tuniprot\nabc\tDmel\tFBgn1\tP1\n",
        "abc\tDmel\tFBgn1\tX\tY\tP1\n",
    ],
    ids=["renamed-columns", "no-header"],
)
def test_flybase_table_layout_change_fails(tmp_path: Path, text: str) -> None:
    table = write_gz(tmp_path / "bad.tsv.gz", text)
    with pytest.raises(ValueError):
        gfe.load_flybase_uniprot(table)


def test_flybase_table_wiring(tmp_path: Path) -> None:
    """Only the fly uses the table; fetch_inputs records its release."""
    assert [t for t, c in gfe.TAXA.items() if c.flybase_table] == [7227]
    for key, name in CACHE_NAMES.items():
        shutil.copy(getattr(fixture_inputs(), key), tmp_path / name)
    fname = f"fbgn_NAseq_Uniprot_fb_{gfe.FLYBASE_RELEASE}.tsv.gz"
    write_gz(tmp_path / fname, (DATA / "fbgn_NAseq_Uniprot.tsv").read_text())
    cfg = gfe.TaxonConfig(1, "Test organism", "TEST", flybase_table=True)
    inputs, srcs = gfe.fetch_inputs(cfg, tmp_path)
    assert inputs.flybase_uniprot == tmp_path / fname
    fb = next(s for s in srcs if s["name"] == "FlyBase fbgn_NAseq_Uniprot")
    assert fb["version"] == f"FB{gfe.FLYBASE_RELEASE}"
    side = yaml.safe_load(gfe.sidecar(tmp_path / fname).read_text())
    assert side["version"] == f"FB{gfe.FLYBASE_RELEASE}"


def test_protein_name_ec_without_catalytic_activity(genes: dict) -> None:
    act = activity(genes["UniProtKB:P00001"], None)
    assert act["ec_numbers"] == ["EC:3.3.3.3"]
    assert "reactions" not in act
    assert sources(act) == ["UNIPROT_CATALYTIC_ACTIVITY"]


def test_goa_qualifiers_not_rows_and_removed(genes: dict) -> None:
    gene = genes["UniProtKB:P00001"]
    terms = {(a.get("molecular_function") or {}).get("id") for a in gene["activities"]}
    assert "GO:0000002" not in terms  # NOT row dropped, negated review row skipped
    contrib = activity(gene, "GO:0000003", "CONTRIBUTES_TO")
    assert contrib["status"] == "UNREVIEWED"
    # A review judges a term under its own qualifier only.
    other_qualifier = activity(gene, "GO:0000001", "CONTRIBUTES_TO")
    assert other_qualifier["status"] == "UNREVIEWED"
    removed = activity(gene, "GO:0000004")
    assert removed["status"] == "REMOVED"
    assert removed["support"][0]["review_action"] == "REMOVE"


def test_core_function_maps_through_rhea2go(genes: dict) -> None:
    act = activity(genes["UniProtKB:P00001"], "GO:0000005")
    assert act["reactions"] == ["RHEA:20000"]
    assert act["ec_numbers"] == ["EC:2.2.2.2"]
    assert act["support"][0]["review_action"] == "CORE_FUNCTION"
    assert act["status"] == "ASSERTED"


def test_locations_and_modify(genes: dict) -> None:
    gene = genes["UniProtKB:P00001"]
    locs = {(loc["term"]["id"], loc["qualifier"]): loc for loc in gene["locations"]}
    assert set(locs) == {
        ("GO:0005737", "LOCATED_IN"),
        ("GO:0005829", "LOCATED_IN"),
        ("GO:0005829", "COLOCALIZES_WITH"),
    }
    cytoplasm = locs[("GO:0005737", "LOCATED_IN")]
    assert sources(cytoplasm) == ["GOA", "GOA", "UNIPROT_SUBCELLULAR_LOCATION"]
    # MODIFY: the original term is over-annotated, the replacement asserted.
    assert cytoplasm["status"] == "OVER_ANNOTATED"
    cytosol = locs[("GO:0005829", "LOCATED_IN")]
    assert sources(cytosol) == ["AIGR_REVIEW"]
    assert cytosol["status"] == "ASSERTED"
    # A colocalizes_with GOA row is kept, tagged, and not merged with located_in.
    coloc = locs[("GO:0005829", "COLOCALIZES_WITH")]
    assert sources(coloc) == ["GOA"]
    assert coloc["status"] == "UNREVIEWED"  # the review judged located_in only
    assert gene["review"] == "genes/TEST/abc/abc-ai-review.yaml"
    assert gene["reviewed"] is True


def test_gocam_activity(genes: dict) -> None:
    gene = genes["UniProtKB:Q00002"]
    act = activity(gene, "GO:0000005")
    assert act["participants"] == [
        {
            "chemical": "CHEBI:15377",
            "label": "water",
            "role": "INPUT",
            "record": "gomodel:m1|gomodel:m1/a1",
        }
    ]
    assert act["occurs_in"] == [{"id": "GO:0005829", "label": "cytosol"}]
    assert act["support"] == [
        {
            "source": "GOCAM",
            "evidence_code": "ECO:0000314",
            "reference": "PMID:3",
            "record": "gomodel:m1|gomodel:m1/a1",
        }
    ]
    assert act["status"] == "UNREVIEWED"
    assert "review" not in gene
    assert gene["reviewed"] is False


def test_gocam_isoform_folds_to_entry(genes: dict) -> None:
    """A GO-CAM activity enabled by an isoform (P00001-2) joins the entry."""
    act = activity(genes["UniProtKB:P00001"], "GO:0000005")
    gocam = [s for s in act["support"] if s["source"] == "GOCAM"]
    assert gocam == [
        {
            "source": "GOCAM",
            "evidence_code": "ECO:0000314",
            "reference": "PMID:6",
            "record": "gomodel:m1|gomodel:m1/a4",
        }
    ]


def test_subcell_go_ref_flagged_as_derived(genes: dict) -> None:
    """GO_REF:0000044 (UniProtKB SubCell mapping) rows restate UniProt."""
    loc = next(
        loc
        for loc in genes["UniProtKB:P00001"]["locations"]
        if loc["term"]["id"] == "GO:0005737"
    )
    flags = {
        s["reference"]: s["derived_from_uniprot"]
        for s in loc["support"]
        if s["source"] == "GOA"
    }
    assert flags == {"PMID:1": False, "GO_REF:0000044": True}
    assert "GO_REF:0000043" in gfe.DERIVED_GO_REFS


def test_generated_by_names_repository_version(gfs: dict) -> None:
    assert not gfs["generated_by"].endswith(" 0.0.0")


def test_summary(gfs: dict) -> None:
    summary = gfe.summarize(gfs)
    assert summary["genes"] == 2
    assert summary["genes_reviewed"] == 1
    assert summary["activity_supports"]["GOCAM"] == 2


def test_cli_uses_cached_inputs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cache = tmp_path / "cache"
    cache.mkdir()
    for key, name in CACHE_NAMES.items():
        shutil.copy(getattr(fixture_inputs(), key), cache / name)
    monkeypatch.setitem(gfe.TAXA, 1, CFG)
    out = tmp_path / "1.yaml"
    result = CliRunner().invoke(
        app,
        [
            "export-gene-functions",
            "--taxon",
            "1",
            "-o",
            str(out),
            "--cache-dir",
            str(cache),
            "--genes-root",
            str(DATA / "genes"),
            "--gocam-dir",
            str(DATA / "gocams"),
        ],
    )
    assert result.exit_code == 0, result.output
    written = yaml.safe_load(out.read_text())
    assert len(written["genes"]) == 2
    names = {s["name"] for s in written["sources"]}
    assert {"UniProtKB", "GOA (QuickGO)", "GO go-basic"} <= names
    go_source = next(s for s in written["sources"] if s["name"] == "GO go-basic")
    assert go_source["version"] == "releases/2026-01-01"
    assert len(go_source["sha256"]) == 64


def test_cli_rejects_unknown_taxon(tmp_path: Path) -> None:
    result = CliRunner().invoke(
        app,
        ["export-gene-functions", "--taxon", "424242", "-o", str(tmp_path / "x.yaml")],
    )
    assert result.exit_code == 1


@pytest.mark.parametrize(
    "reference,with_from,derived",
    [
        ("GO_REF:0000120", "RHEA:24902|EC:3.1.4.52", True),
        ("GO_REF:0000120", "UniProtKB-SubCell:SL-0086|UniProtKB-KW:KW-0963", True),
        ("GO_REF:0000120", "UniProtKB-SubCell:SL-0086|ensembl:ENSP01", False),
        ("GO_REF:0000120", "ARBA:ARBA00087628|RHEA:10840|EC:4.2.3.1", False),
        ("GO_REF:0000044", "", True),
        ("PMID:1", "", False),
    ],
)
def test_merged_rows_derived_from_uniprot(
    reference: str, with_from: str, derived: bool
) -> None:
    """A merged row (GO_REF:0000120) is derived when all its sources are UniProt's own."""
    assert gfe.derived_from_uniprot(reference, with_from) is derived


def test_merged_gocam_activities_keep_their_chemicals_apart() -> None:
    """Two GO-CAM activities on one GO term merge, but each participant names
    the activity it came from, so the reactions can be rebuilt (ndk1 is
    modelled once for UDP and once for CDP)."""
    entry = gfe.UniProtEntry("P1", True, "ndk1", [], {}, [], [], [])
    b = gfe.GeneBuilder(entry, {}, gfe.Rhea())

    def ndk(act: str, ndp: str, ntp: str) -> gfe.GoCamActivity:
        return gfe.GoCamActivity(
            gene_product="PomBase:SPAC806.07",
            qualifier="enables",
            record=f"gomodel:m|gomodel:m/{act}",
            term="GO:0004550",
            occurs_in=[],
            participants=[(ndp, None, "INPUT"), (ntp, None, "OUTPUT")],
            evidence=[],
        )

    b.add_gocam(ndk("a1", "CHEBI:58223", "CHEBI:46398"))  # UDP -> UTP
    b.add_gocam(ndk("a2", "CHEBI:58069", "CHEBI:37563"))  # CDP -> CTP
    (act,) = b.activities.values()
    by_record: dict[str, set[str]] = {}
    for p in act["participants"]:
        by_record.setdefault(p["record"], set()).add(p["chemical"])
    assert by_record == {
        "gomodel:m|gomodel:m/a1": {"CHEBI:58223", "CHEBI:46398"},
        "gomodel:m|gomodel:m/a2": {"CHEBI:58069", "CHEBI:37563"},
    }


def _core_location_builder(goa_qualifier: str | None) -> dict:
    """A gene whose review names cytosol as a core-function location, with an
    optional GOA cytosol row under ``goa_qualifier``."""
    entry = gfe.UniProtEntry("P1", True, "acly", [], {}, [], [], [])
    b = gfe.GeneBuilder(entry, {}, gfe.Rhea())
    if goa_qualifier:
        b.add_goa(
            gfe.GoaRow(
                "P1", goa_qualifier, "GO:0005829", "C", "IBA", "GO_REF:0000033", "", "GO_Central"
            ),
            None,
        )
    doc = {"core_functions": [{"locations": [{"id": "GO:0005829"}]}]}
    go = {"GO:0005829": ("cytosol", "cellular_component")}
    b.add_review("genes/TEST/acly/acly-ai-review.yaml", gfe.review_statements(doc, go))
    return {(loc["qualifier"]): loc for loc in b.build()["locations"]}


def test_core_location_covers_an_is_active_in_row() -> None:
    """A core-function location states no relation, so it judges the term under
    every qualifier and supports the location the gene already has, instead of
    inventing a located_in one (ACLY: core cytosol, GOA is_active_in cytosol)."""
    locs = _core_location_builder("is_active_in")
    assert set(locs) == {"IS_ACTIVE_IN"}
    assert locs["IS_ACTIVE_IN"]["status"] == "ASSERTED"
    assert sources(locs["IS_ACTIVE_IN"]) == ["AIGR_REVIEW", "GOA"]


def test_core_location_without_a_goa_row_is_located_in() -> None:
    locs = _core_location_builder(None)
    assert set(locs) == {"LOCATED_IN"}
    assert locs["LOCATED_IN"]["status"] == "ASSERTED"
    assert sources(locs["LOCATED_IN"]) == ["AIGR_REVIEW"]
