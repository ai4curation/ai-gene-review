"""Tests for PANTHER PAINT (PTN node-level) annotation ingest.

These tests exercise the pure parsing/joining logic with small in-memory
fixtures. The network download is covered by an integration test.
"""

import gzip
from pathlib import Path

import pytest

from ai_gene_review.etl.panther_paint import (
    IBD_GAF_URL,
    TREEGRAFTER_URL,
    parse_ptn_nodes,
    parse_ibd_gaf,
    family_member_ids,
    family_member_subfamilies,
    iter_leaf_rows,
    iter_losses,
    write_family_paint,
    load_all_family_members,
    fetch_all_family_paint,
    fetch_family_paint,
    assemble_loss_input,
)


# A trimmed IBD.gaf: two annotations on one node, plus an IRD (loss) on a
# different node, plus a header line to be ignored.
IBD_FIXTURE = "\n".join(
    [
        "!gaf-version: 2.1",
        "!PANTHER version: v.19.0.",
        # node\tobjid\tqual\tGO\tref\tevidence\twithfrom\taspect ...
        "PANTHER\tPTN000019791\tPTN000019791\t\tGO:0016538\tGO_REF:0000033\tIBD\t"
        "UniProtKB:P20248|UniProtKB:P14635\tF\t\t\tprotein\ttaxon:\t20250902\tGO_Central\t\t",
        "PANTHER\tPTN000019791\tPTN000019791\t\tGO:0000307\tGO_REF:0000033\tIBD\t"
        "UniProtKB:P24864\tC\t\t\tprotein\ttaxon:\t20260528\tGO_Central\t\t",
        "PANTHER\tPTN002681965\tPTN002681965\tNOT\tGO:0008823\tGO_REF:0000033\tIRD\t"
        "PANTHER:PTN001800605\tF\t\t\tprotein\ttaxon:117571\t20250903\tGO_Central\t\t",
    ]
)


# A trimmed leaf gaf (UniProt-centric IBA). col2 = UniProt, col8 (idx 7) = with/from
# containing the ancestral PTN node + experimental seeds.
LEAF_FIXTURE = "\n".join(
    [
        "!gaf-version: 2.1",
        "UniProtKB\tP14635\tCCNB1\tinvolved_in\tGO:0016538\tGO_REF:0000033\tIBA\t"
        "PANTHER:PTN000019791|UniProtKB:P20248\tF\t\t\tprotein\ttaxon:9606\t20250101\tGO_Central\t\t",
        "UniProtKB\tP14635\tCCNB1\tpart_of\tGO:0000307\tGO_REF:0000033\tIBA\t"
        "PANTHER:PTN000019791\tC\t\t\tprotein\ttaxon:9606\t20250101\tGO_Central\t\t",
        # an unrelated leaf in a different family/node
        "UniProtKB\tQ99999\tOTHER\tinvolved_in\tGO:0000001\tGO_REF:0000033\tIBA\t"
        "PANTHER:PTN999999999\tP\t\t\tprotein\ttaxon:9606\t20250101\tGO_Central\t\t",
    ]
)


def test_parse_ptn_nodes_handles_prefixed_and_bare():
    field = "PANTHER:PTN000019791|UniProtKB:P20248|PTN000000001"
    assert parse_ptn_nodes(field) == ["PTN000019791", "PTN000000001"]


def test_parse_ptn_nodes_empty():
    assert parse_ptn_nodes("") == []
    assert parse_ptn_nodes("UniProtKB:P20248") == []


def test_parse_ibd_gaf_indexes_by_node():
    index = parse_ibd_gaf(IBD_FIXTURE.splitlines())
    assert set(index) == {"PTN000019791", "PTN002681965"}
    recs = index["PTN000019791"]
    assert len(recs) == 2
    by_go = {r.go_id: r for r in recs}
    assert by_go["GO:0016538"].evidence == "IBD"
    assert by_go["GO:0016538"].aspect == "F"
    assert by_go["GO:0016538"].seeds == ["UniProtKB:P20248", "UniProtKB:P14635"]
    assert by_go["GO:0016538"].negated is False


def test_parse_ibd_gaf_marks_loss_annotations():
    index = parse_ibd_gaf(IBD_FIXTURE.splitlines())
    loss = index["PTN002681965"][0]
    assert loss.evidence == "IRD"
    assert loss.negated is True
    assert loss.go_id == "GO:0008823"


def test_family_member_ids(tmp_path: Path):
    csv_path = tmp_path / "PTHR1-entries.csv"
    csv_path.write_text(
        "id,name,subfamily\n"
        "P14635,cyclin B1,PTHR1:SF1\n"
        "P24864,cyclin E1,PTHR1:SF2\n"
        ",missing id row,PTHR1:SF3\n"
    )
    assert family_member_ids(csv_path) == {"P14635", "P24864"}


def test_family_member_subfamilies(tmp_path: Path):
    csv_path = tmp_path / "PTHR1-entries.csv"
    csv_path.write_text(
        "id,name,subfamily\n"
        "P14635,cyclin B1,PTHR1:SF1\n"
        "P24864,cyclin E1,\n"  # no subfamily
        ",missing id,PTHR1:SF3\n"
    )
    assert family_member_subfamilies(csv_path) == {"P14635": "PTHR1:SF1", "P24864": ""}


def test_assemble_loss_input_splits_clades_and_seeds():
    inp = assemble_loss_input(
        family="PTHR1",
        go_id="GO:0016538",
        aspect="F",
        evidence="IKR",
        ancestral_node="PTNa",
        loss_node="PTNb",
        seed_proteins=["UniProtKB:P14635", "MGI:MGI:88313"],
        loss_members={"Q9", "Q8"},
        retaining_members={"P14635", "Q9"},  # Q9 overlaps -> loss-only
        member_subfamily={"Q9": "PTHR1:SF2", "Q8": "", "P14635": "PTHR1:SF1"},
    )
    assert inp.seed_uniprot == ["P14635"]
    # Q9 is in both inputs but resolved to the loss clade only.
    assert inp.loss_clade == [("Q8", ""), ("Q9", "PTHR1:SF2")]
    assert inp.retaining_clade == [("P14635", "PTHR1:SF1")]

    d = inp.to_dict()
    assert d["seed_uniprot"] == ["P14635"]
    assert d["loss_clade"][1] == {"accession": "Q9", "subfamily": "PTHR1:SF2"}


def test_iter_losses_returns_only_losses_with_ancestor():
    losses = list(iter_losses(parse_ibd_gaf(IBD_FIXTURE.splitlines())))
    assert len(losses) == 1
    rec, ancestors = losses[0]
    assert rec.node == "PTN002681965"
    assert rec.evidence == "IRD"
    assert rec.negated is True
    assert ancestors == ["PTN001800605"]


def test_iter_leaf_rows_yields_object_go_and_nodes():
    rows = list(iter_leaf_rows(LEAF_FIXTURE.splitlines()))
    # header skipped; 3 data rows in the fixture
    assert ("P14635", "GO:0016538", ["PTN000019791"]) in rows
    assert ("Q99999", "GO:0000001", ["PTN999999999"]) in rows
    assert len(rows) == 3


def test_write_family_paint_writes_tsv_only(tmp_path: Path):
    index = parse_ibd_gaf(IBD_FIXTURE.splitlines())
    nodes = {"PTN000019791"}
    out_dir = tmp_path / "PTHR000"
    out_dir.mkdir()
    tsv_path = write_family_paint("PTHR000", nodes, index, out_dir)

    assert tsv_path == out_dir / "PTHR000-paint.tsv"
    assert tsv_path is not None
    # No GAF is written any more.
    assert not (out_dir / "PTHR000-paint.gaf").exists()

    tsv_lines = tsv_path.read_text().strip().splitlines()
    assert tsv_lines[0].split("\t")[:5] == [
        "family",
        "node",
        "go_id",
        "aspect",
        "evidence",
    ]
    # two data rows for the single node; unrelated node excluded
    assert len(tsv_lines) == 3
    assert all(line.startswith("PTHR000\tPTN000019791") for line in tsv_lines[1:])
    assert "PTN002681965" not in tsv_path.read_text()
    assert b"\r\n" not in tsv_path.read_bytes()
    assert "UniProtKB:P14635|UniProtKB:P20248" in tsv_path.read_text()


def test_write_family_paint_empty_nodes(tmp_path: Path):
    index = parse_ibd_gaf(IBD_FIXTURE.splitlines())
    out_dir = tmp_path / "PTHRX"
    out_dir.mkdir()
    stale_slice = out_dir / "PTHRX-paint.tsv"
    stale_slice.write_text("obsolete\n")
    tsv_path = write_family_paint("PTHRX", set(), index, out_dir)
    assert tsv_path is None
    assert not stale_slice.exists()


def test_load_all_family_members_inverts_membership(tmp_path: Path):
    panther = tmp_path / "panther"
    (panther / "PTHR1").mkdir(parents=True)
    (panther / "PTHR2").mkdir(parents=True)
    (panther / "PTHR1" / "PTHR1-entries.csv").write_text("id,name\nP14635,a\nP1,b\n")
    (panther / "PTHR2" / "PTHR2-entries.csv").write_text("id,name\nP14635,a\n")

    member_to_families, family_dirs = load_all_family_members(panther)
    assert member_to_families["P14635"] == {"PTHR1", "PTHR2"}
    assert member_to_families["P1"] == {"PTHR1"}
    assert set(family_dirs) == {"PTHR1", "PTHR2"}


# PANTHER's node table for the nodes of IBD_FIXTURE, plus one node nobody annotated.
NODE_TABLE = (
    "PTHR1:AN0\tPTHR1:SF1\tPTN000019791\n"
    "PTHR1:AN1\tPTHR1:SF1\tPTN000019792\n"
    "PTHR2:AN0\tPTHR2:SF1\tPTN002681965\n"
    "PTHR3:AN0\tPTHR3:SF1\tPTN000000003\n"
)


@pytest.fixture
def cache_dir(tmp_path: Path) -> Path:
    """A cache holding IBD_FIXTURE and NODE_TABLE, so nothing is downloaded."""
    cache = tmp_path / ".cache"
    _seed_cache(cache)
    return cache


def _seed_cache(cache: Path, ibd: str = IBD_FIXTURE, node_table: str = NODE_TABLE) -> None:
    cache.mkdir(parents=True, exist_ok=True)
    (cache / IBD_GAF_URL.rsplit("/", 1)[1]).write_text(ibd)
    with gzip.open(cache / TREEGRAFTER_URL.rsplit("/", 1)[1], "wt") as fh:
        fh.write(node_table)


def _slice_nodes(tsv_path: Path) -> list[str]:
    return [line.split("\t")[1] for line in tsv_path.read_text().splitlines()[1:]]


def test_fetch_family_paint_takes_nodes_from_panther(tmp_path: Path, cache_dir: Path):
    """A family with no local files at all gets its slice from PANTHER's node table."""
    out_dir = tmp_path / "PTHR1"
    tsv_path, nodes = fetch_family_paint("PTHR1", out_dir=out_dir, cache_dir=cache_dir)
    assert nodes == {"PTN000019791", "PTN000019792"}
    assert tsv_path == out_dir / "PTHR1-paint.tsv"
    assert _slice_nodes(tsv_path) == ["PTN000019791", "PTN000019791"]


def test_fetch_family_paint_ignores_interpro_membership(tmp_path: Path, cache_dir: Path):
    """Regression for #11413: a member InterPro files here must not bring its own tree's nodes.

    P14635's IBAs come from PTHR1's node. InterPro listing it under PTHR2 used to put
    PTHR1's rows in PTHR2's slice.
    """
    out_dir = tmp_path / "PTHR2"
    out_dir.mkdir()
    (out_dir / "PTHR2-entries.csv").write_text("id,name\nP14635,cyclin B1\n")
    tsv_path, _ = fetch_family_paint("PTHR2", out_dir=out_dir, cache_dir=cache_dir)
    assert tsv_path is not None
    assert _slice_nodes(tsv_path) == ["PTN002681965"]


def test_fetch_family_paint_includes_losses(tmp_path: Path, cache_dir: Path):
    """An IRD produces no leaf IBA anywhere, so only the node table can place it."""
    tsv_path, _ = fetch_family_paint("PTHR2", out_dir=tmp_path / "PTHR2", cache_dir=cache_dir)
    assert tsv_path is not None
    assert "\tIRD\ttrue\t" in tsv_path.read_text()


def test_fetch_family_paint_without_annotations_writes_nothing(tmp_path: Path, cache_dir: Path):
    out_dir = tmp_path / "PTHR3"
    tsv_path, nodes = fetch_family_paint("PTHR3", out_dir=out_dir, cache_dir=cache_dir)
    assert (tsv_path, nodes) == (None, {"PTN000000003"})
    assert not out_dir.exists()


def test_fetch_family_paint_rejects_unknown_family(tmp_path: Path, cache_dir: Path):
    """A mistyped id is an error, and must not delete or create anything."""
    out_dir = tmp_path / "PTHR9"
    with pytest.raises(ValueError, match="PTHR9 is not a family"):
        fetch_family_paint("PTHR9", out_dir=out_dir, cache_dir=cache_dir)
    assert not out_dir.exists()


def test_annotated_node_missing_from_node_table_is_an_error(tmp_path: Path):
    """No family means the rows would vanish from every slice, so stop before writing."""
    cache = tmp_path / ".cache"
    _seed_cache(cache, node_table="PTHR1:AN0\tPTHR1:SF1\tPTN000019791\n")
    panther = tmp_path / "panther"
    existing = panther / "PTHR2" / "PTHR2-paint.tsv"
    existing.parent.mkdir(parents=True)
    existing.write_text("keep\n")
    with pytest.raises(ValueError, match="PTN002681965"):
        fetch_all_family_paint(panther, cache_dir=cache)
    assert existing.read_text() == "keep\n"


def test_fetch_all_family_paint_bulk(tmp_path: Path, cache_dir: Path):
    panther = tmp_path / "panther"
    for family in ("PTHR1", "PTHR3"):  # neither needs an entries.csv
        (panther / family).mkdir(parents=True)
    # A slice PANTHER no longer backs is removed.
    stale_slice = panther / "PTHR3" / "PTHR3-paint.tsv"
    stale_slice.write_text("obsolete\n")

    counts, removed, unlisted = fetch_all_family_paint(panther, cache_dir=cache_dir)
    assert counts == {"PTHR1": 2}
    assert removed == ["PTHR3"]
    assert unlisted == []
    assert _slice_nodes(panther / "PTHR1" / "PTHR1-paint.tsv") == ["PTN000019791"] * 2
    assert not stale_slice.exists()
    assert not (panther / "PTHR2").exists()


def test_family_absent_from_node_table_is_not_a_stale_slice(
    tmp_path: Path, cache_dir: Path
):
    """A cached family PANTHER does not list is reported, not silently emptied.

    ``fetch_family_paint`` raises ``ValueError`` for this condition, so the bulk
    path must not read it as "a family with no annotated node" and delete the
    committed slice — the usual cause is a retired or renamed family id.
    """
    panther = tmp_path / "panther"
    (panther / "PTHR1").mkdir(parents=True)
    retired = panther / "PTHR404" / "PTHR404-paint.tsv"
    retired.parent.mkdir(parents=True)
    retired.write_text("node-level rows nothing in the node table backs\n")

    counts, removed, unlisted = fetch_all_family_paint(panther, cache_dir=cache_dir)
    assert unlisted == ["PTHR404"]
    assert removed == []
    assert counts == {"PTHR1": 2}
    assert retired.read_text() == "node-level rows nothing in the node table backs\n"


def test_node_in_two_families_is_an_error(tmp_path: Path):
    """Every PTN belongs to exactly one family; a duplicate misfiles it silently."""
    cache = tmp_path / ".cache"
    _seed_cache(
        cache,
        node_table=NODE_TABLE + "PTHR9:AN0\tPTHR9:SF1\tPTN000019791\n",
    )
    panther = tmp_path / "panther"
    (panther / "PTHR1").mkdir(parents=True)
    with pytest.raises(ValueError, match="PTN000019791"):
        fetch_all_family_paint(panther, cache_dir=cache)
    assert not (panther / "PTHR1" / "PTHR1-paint.tsv").exists()
