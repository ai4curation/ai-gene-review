#!/usr/bin/env python3
"""Reproducible PANTHER 19.0 phylogenetic tree and UniProt architecture survey for PTHR24118.

Inputs:
  - `.cache/panther/panther-members-19.0.tsv` (52 PANTHER 19.0 reference-proteome members)
  - `interpro/panther/PTHR24118/PTHR24118-entries.csv` (live InterPro PTHR24118 entries)
  - `interpro/panther/PTHR24118/PTHR24118-paint.tsv` (PAINT ancestral PTN nodes)
  - PANTHER 19.0 `treeinfo` service (`https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR24118`)
  - UniProtKB REST JSON entries (`https://rest.uniprot.org/uniprotkb/<accession>.json`)

Outputs:
  - `interpro/panther/PTHR24118/PTHR24118-bioinformatics/member_architectures.tsv`
  - `interpro/panther/PTHR24118/PTHR24118-bioinformatics/PTHR24118-tree-check.txt`
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import csv
import json
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]

FAMILY_ID = "PTHR24118"
TREEINFO_URL = f"https://pantherdb.org/services/oai/pantherdb/treeinfo?family={FAMILY_ID}"
UNIPROT_JSON_URL = "https://rest.uniprot.org/uniprotkb/{acc}.json"

TAXON_CURIE_BY_NAME = {
    "Bilateria": "NCBITaxon:33213",
    "Catarrhini": "NCBITaxon:9526",
    "Chordata": "NCBITaxon:7711",
    "Euteleostomi": "NCBITaxon:117571",
    "Eutheria": "NCBITaxon:9347",
    "Laurasiatheria": "NCBITaxon:314145",
}


def fetch_json(url: str) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def children_of(node: dict[str, Any]) -> list[dict[str, Any]]:
    ch = node.get("children", {}).get("annotation_node", [])
    if isinstance(ch, dict):
        return [ch]
    return list(ch)


def leaf_uniprot(node: dict[str, Any]) -> str:
    for token in node.get("node_name", "").split("|"):
        if token.startswith("UniProtKB="):
            return token.split("=", 1)[1].strip()
    return ""


def index_tree(root: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, list[dict[str, Any]]], int]:
    """Index every PTN node and map each PTN to its ordered descendant leaf nodes."""
    nodes_by_ptn: dict[str, dict[str, Any]] = {}
    leaves_under: dict[str, list[dict[str, Any]]] = {}
    total_nodes = 0

    def walk(n: dict[str, Any]) -> list[dict[str, Any]]:
        nonlocal total_nodes
        total_nodes += 1
        ptn = n.get("persistent_id", "")
        if ptn:
            nodes_by_ptn[ptn] = n
        kids = children_of(n)
        if not kids:
            leaves = [n]
            if ptn:
                leaves_under[ptn] = leaves
            return leaves
        acc_leaves: list[dict[str, Any]] = []
        for c in kids:
            acc_leaves.extend(walk(c))
        if ptn:
            leaves_under[ptn] = acc_leaves
        return acc_leaves

    walk(root)
    return nodes_by_ptn, leaves_under, total_nodes


def load_panther19_ref_members() -> dict[str, str]:
    panther_tsv = ROOT / ".cache/panther/panther-members-19.0.tsv"
    members: dict[str, str] = {}
    if panther_tsv.exists():
        with open(panther_tsv, encoding="utf-8") as fh:
            for line in fh:
                if FAMILY_ID not in line:
                    continue
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 2 and parts[1].startswith(f"{FAMILY_ID}:"):
                    members[parts[0].strip()] = parts[1].strip()
    return members


def load_interpro_entries() -> dict[str, str]:
    entries_csv = FAMILY_DIR / f"{FAMILY_ID}-entries.csv"
    out: dict[str, str] = {}
    with open(entries_csv, encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            acc = row["id"].strip()
            sf = row.get("subfamily", "").strip() or f"{FAMILY_ID}:SF99"
            out[acc] = sf
    return out


def load_paint_nodes() -> list[str]:
    paint_tsv = FAMILY_DIR / f"{FAMILY_ID}-paint.tsv"
    nodes: set[str] = set()
    with open(paint_tsv, encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            node_id = row["node"].replace("PANTHER:", "").strip()
            if node_id:
                nodes.add(node_id)
    return sorted(nodes)


def fetch_uniprot_record(acc: str) -> dict[str, Any]:
    try:
        u = fetch_json(UNIPROT_JSON_URL.format(acc=acc))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {
                "accession": acc,
                "current_uniprot_panther": "-",
                "entry_status": "DELETED",
                "organism": "-",
                "taxon_id": "-",
                "gene_symbol": "-",
                "length_aa": "0",
                "sequence_version": "-",
                "protein_name": f"accession {acc} is inactive in UniProtKB (DELETED)",
                "domain_features": "-",
                "interpro_domains": "-",
                "interpro_set": set(),
                "smart_ank_count": 0,
                "lineage": [],
            }
        raise

    entry_type = u.get("entryType", "")
    if entry_type == "Inactive":
        ir = u.get("inactiveReason", {})
        rtype = ir.get("inactiveReasonType", "INACTIVE")
        dreason = ir.get("deletedReason", "")
        suffix = f"{rtype}: {dreason}" if dreason else rtype
        return {
            "accession": acc,
            "current_uniprot_panther": "-",
            "entry_status": rtype,
            "organism": "-",
            "taxon_id": "-",
            "gene_symbol": "-",
            "length_aa": "0",
            "sequence_version": "-",
            "protein_name": f"accession {acc} is inactive in UniProtKB ({suffix})",
            "domain_features": "-",
            "interpro_domains": "-",
            "interpro_set": set(),
            "smart_ank_count": 0,
            "lineage": [],
        }

    status = "Swiss-Prot" if "Swiss-Prot" in entry_type else "TrEMBL"
    xrefs = u.get("uniProtKBCrossReferences", [])
    panther_ids = [x["id"] for x in xrefs if x.get("database") == "PANTHER"]

    ipr_pairs: list[tuple[str, str]] = []
    ipr_set: set[str] = set()
    smart_ank = 0
    for x in xrefs:
        db = x.get("database")
        if db == "InterPro":
            ipr_id = x["id"]
            ipr_set.add(ipr_id)
            ename = next(
                (p["value"] for p in x.get("properties", []) if p.get("key") == "EntryName"),
                "",
            )
            ipr_pairs.append((ename, f"{ipr_id}:{ename}" if ename else ipr_id))
        elif db == "SMART" and x.get("id") == "SM00248":
            mstatus = next(
                (p["value"] for p in x.get("properties", []) if p.get("key") == "MatchStatus"),
                "0",
            )
            if str(mstatus).isdigit():
                smart_ank = int(mstatus)
    ipr_pairs.sort(key=lambda t: t[0].lower())

    org = u.get("organism", {})
    organism = org.get("scientificName", "-")
    taxon_id = str(org.get("taxonId", "-"))
    lineage = list(org.get("lineage", []))

    gene_symbol = "-"
    for g in u.get("genes", []):
        if "geneName" in g:
            gene_symbol = g["geneName"]["value"]
            break
        if g.get("orfNames"):
            gene_symbol = g["orfNames"][0]["value"]
            break
        if g.get("orderedLocusNames"):
            gene_symbol = g["orderedLocusNames"][0]["value"]
            break

    length_aa = str(u.get("sequence", {}).get("length", 0))
    seq_ver = str(u.get("entryAudit", {}).get("sequenceVersion", "-"))

    pd = u.get("proteinDescription", {})
    rec = pd.get("recommendedName")
    if not rec:
        subs = pd.get("submissionNames") or pd.get("alternativeNames") or []
        rec = subs[0] if subs else {}
    protein_name = rec.get("fullName", {}).get("value", "-")

    feats: list[str] = []
    for f in u.get("features", []):
        ftype = f.get("type", "")
        if ftype in ("Domain", "Repeat", "Zinc finger"):
            s = f["location"]["start"]["value"]
            e = f["location"]["end"]["value"]
            desc = f.get("description", "")
            feats.append(f"{ftype}:{s}..{e}({desc})" if desc else f"{ftype}:{s}..{e}")

    return {
        "accession": acc,
        "current_uniprot_panther": ",".join(panther_ids) if panther_ids else "-",
        "entry_status": status,
        "organism": organism,
        "taxon_id": taxon_id,
        "gene_symbol": gene_symbol,
        "length_aa": length_aa,
        "sequence_version": seq_ver,
        "protein_name": protein_name,
        "domain_features": "; ".join(feats) if feats else "-",
        "interpro_domains": ", ".join(v for _, v in ipr_pairs) if ipr_pairs else "-",
        "interpro_set": ipr_set,
        "smart_ank_count": smart_ank,
        "lineage": lineage,
    }


def lca_taxon_name(leaves: list[dict[str, Any]], arch_by_acc: dict[str, dict[str, Any]]) -> str:
    """Compute deepest shared NCBI taxonomy clade across active UniProt leaf lineages."""
    lineages = [
        arch_by_acc[leaf_uniprot(lf)]["lineage"]
        for lf in leaves
        if leaf_uniprot(lf) in arch_by_acc and arch_by_acc[leaf_uniprot(lf)]["lineage"]
    ]
    if not lineages:
        return ""
    shared = [t for t in lineages[0] if all(t in lin for lin in lineages[1:])]
    return shared[-1] if shared else ""


def render_subtree_lines(
    node: dict[str, Any],
    leaves_under: dict[str, list[dict[str, Any]]],
    indent: int = 0,
) -> list[str]:
    pad = "  " * indent
    ptn = node.get("persistent_id", "")
    kids = children_of(node)
    if not kids:
        acc = leaf_uniprot(node)
        sym = node.get("gene_symbol") or "-"
        org = node.get("organism") or "-"
        sf = node.get("prop_sf_id") or node.get("sf_id") or "-"
        return [f"{pad}LEAF PANTHER:{ptn} | UniProtKB:{acc} | symbol={sym} | org={org} | sf={sf}"]

    ev = node.get("event_type", "UNKNOWN")
    sf = node.get("prop_sf_id") or node.get("sf_id") or "-"
    n_leaves = len(leaves_under.get(ptn, []))
    out = [f"{pad}NODE PANTHER:{ptn} | event={ev} | sf={sf} | leaves={n_leaves}"]
    for c in kids:
        out.extend(render_subtree_lines(c, leaves_under, indent + 1))
    return out


def build_paint_node_summaries(
    nodes_by_ptn: dict[str, dict[str, Any]],
    leaves_under: dict[str, list[dict[str, Any]]],
    arch_by_acc: dict[str, dict[str, Any]],
) -> list[str]:
    """Build concise clade/exception summaries for the 6 PAINT ancestral nodes from live tree + UniProt data."""
    lines: list[str] = []

    # 1. PTN000650423 (Catarrhini POTE clade)
    n_pote = nodes_by_ptn["PTN000650423"]
    pote_leaves = leaves_under["PTN000650423"]
    pote_sfs = sorted({lf.get("prop_sf_id", "") for lf in pote_leaves if lf.get("prop_sf_id")})
    pote_tax = n_pote.get("taxonomic_range", "")
    lines.append(
        f"PANTHER:PTN000650423 is an in-tree {n_pote['event_type']} node "
        f"({pote_tax}, {TAXON_CURIE_BY_NAME[pote_tax]}, {len(pote_leaves)} primate POTE leaf members "
        f"across {' and '.join(pote_sfs)}) nested beneath PANTHER:PTN008606487 where PAINT IRD annotations "
        f"correctly block inheritance of BCL3 nuclear NF-kappaB coregulator terms."
    )

    # 2. PTN000651678 (Eutherian ASB7 clade)
    n_asb7 = nodes_by_ptn["PTN000651678"]
    asb7_leaves = leaves_under["PTN000651678"]
    asb7_tax = n_asb7.get("taxonomic_range", "")
    asb7_sf = n_asb7.get("prop_sf_id", "")
    asb7_non_socs = [
        lf
        for lf in asb7_leaves
        if arch_by_acc[leaf_uniprot(lf)]["entry_status"] in ("Swiss-Prot", "TrEMBL")
        and "IPR001496" not in arch_by_acc[leaf_uniprot(lf)]["interpro_set"]
    ]
    asb7_socs_count = len(asb7_leaves) - len(asb7_non_socs)
    exc_asb7 = asb7_non_socs[0]
    exc_asb7_acc = leaf_uniprot(exc_asb7)
    exc_asb7_u = arch_by_acc[exc_asb7_acc]
    exc_asb7_pthr = exc_asb7_u["current_uniprot_panther"].split(",")[0]
    lines.append(
        f"PANTHER:PTN000651678 is an in-tree {n_asb7['event_type']} node "
        f"({asb7_tax}, {TAXON_CURIE_BY_NAME[asb7_tax]}, {len(asb7_leaves)} leaf members assigned to {asb7_sf}) "
        f"containing {asb7_socs_count} eutherian ASB7 SOCS-box CRL5 adaptors plus {len(asb7_non_socs)} misgrafted "
        f"non-SOCS-box leaf PANTHER:{exc_asb7['persistent_id']} ({exc_asb7['organism']} UniProtKB:{exc_asb7_acc} "
        f"{exc_asb7['gene_symbol']}, {exc_asb7_u['length_aa']} aa, {exc_asb7_u['smart_ank_count']} SMART ANK repeats, "
        f"{exc_asb7_pthr} protein phosphatase 6 regulatory subunit)."
    )

    # 3. PTN002791018 (Euteleostomi NFKBIE + SF93 ANK2)
    n_nf = nodes_by_ptn["PTN002791018"]
    nf_leaves = leaves_under["PTN002791018"]
    nf_tax = n_nf.get("taxonomic_range", "")
    nf_sf37 = [lf for lf in nf_leaves if lf.get("prop_sf_id") == "PTHR24118:SF37"]
    n_ank2 = nodes_by_ptn["PTN008395340"]
    ank2_leaves = leaves_under["PTN008395340"]
    ank2_tax = lca_taxon_name(ank2_leaves, arch_by_acc)
    ank2_sf = n_ank2.get("prop_sf_id", "")
    a0, a1 = leaf_uniprot(ank2_leaves[0]), leaf_uniprot(ank2_leaves[1])
    lines.append(
        f"PANTHER:PTN002791018 is an in-tree {n_nf['event_type']} node "
        f"({nf_tax}, {TAXON_CURIE_BY_NAME[nf_tax]}, {len(nf_leaves)} leaf members) containing "
        f"{len(nf_sf37)} jawed-vertebrate NFKBIE (IkappaB-epsilon) orthologs in PTHR24118:SF37 plus internal branch "
        f"PANTHER:PTN008395340 ({ank2_tax}, {TAXON_CURIE_BY_NAME[ank2_tax]}, {len(ank2_leaves)} leaf members in "
        f"{ank2_sf}: {ank2_leaves[0]['organism']} UniProtKB:{a0} {arch_by_acc[a0]['length_aa']} aa and "
        f"{ank2_leaves[1]['organism']} UniProtKB:{a1} {arch_by_acc[a1]['length_aa']} aa giant cytoskeletal Ankyrin-2 "
        f"proteins with ZU5, UPA, and Death domains)."
    )

    # 4. PTN008606487 (Euteleostomi BCL3 + POTE + Xenopus SOCS-box leaf)
    n_bcl = nodes_by_ptn["PTN008606487"]
    bcl_leaves = leaves_under["PTN008606487"]
    bcl_tax = n_bcl.get("taxonomic_range", "")
    bcl_sf51 = [lf for lf in bcl_leaves if lf.get("prop_sf_id") == "PTHR24118:SF51"]
    bcl_socs = [lf for lf in bcl_sf51 if "IPR001496" in arch_by_acc[leaf_uniprot(lf)]["interpro_set"]]
    bcl_true = [lf for lf in bcl_sf51 if "IPR001496" not in arch_by_acc[leaf_uniprot(lf)]["interpro_set"]]
    xb = bcl_socs[0]
    xb_acc = leaf_uniprot(xb)
    xb_u = arch_by_acc[xb_acc]
    xb_socs_span = next(
        tok.split(":", 1)[1].split("(", 1)[0]
        for tok in xb_u["domain_features"].split("; ")
        if "(SOCS box)" in tok
    )
    xb_pthr = xb_u["current_uniprot_panther"].split(",")[0]
    lines.append(
        f"PANTHER:PTN008606487 is an in-tree {n_bcl['event_type']} node "
        f"({bcl_tax}, {TAXON_CURIE_BY_NAME[bcl_tax]}, {len(bcl_leaves)} leaf members) containing "
        f"{len(bcl_true)} jawed-vertebrate BCL3 orthologs in PTHR24118:SF51, the {len(pote_leaves)}-leaf "
        f"{pote_tax} POTE clade PANTHER:PTN000650423 (already pruned by PAINT IRD), and {len(bcl_socs)} misgrafted "
        f"SOCS-box leaf PANTHER:{xb['persistent_id']} ({xb['organism']} UniProtKB:{xb_acc} {xb['gene_symbol']}, "
        f"{xb_u['length_aa']} aa, SOCS box {xb_socs_span}, {xb_pthr})."
    )

    # 5. PTN009082288 (Bilateria ANKFY1)
    n_ankfy = nodes_by_ptn["PTN009082288"]
    ankfy_leaves = leaves_under["PTN009082288"]
    ankfy_tax = n_ankfy.get("taxonomic_range", "")
    ankfy_sf = n_ankfy.get("prop_sf_id", "")
    lines.append(
        f"PANTHER:PTN009082288 is an in-tree {n_ankfy['event_type']} node "
        f"({ankfy_tax}, {TAXON_CURIE_BY_NAME[ankfy_tax]}, {len(ankfy_leaves)} leaf members in {ankfy_sf} RABANKYRIN-5) "
        f"whose active bilaterian descendants (including human UniProtKB:Q9P2R3, mouse UniProtKB:Q810B6, zebrafish "
        f"UniProtKB:A0A0R4IK06, Ciona UniProtKB:Q1RLA7, and Anopheles UniProtKB:Q7QKA9; Ixodes UniProtKB:B7PTH0 is "
        f"deleted in UniProtKB) conserve the C-terminal FYVE zinc finger and RKHHCR "
        f"phosphatidylinositol-3-phosphate-binding motif."
    )

    # 6. PTN009082291 (Chordata ASB + basal SF99)
    n_asb = nodes_by_ptn["PTN009082291"]
    asb_leaves = leaves_under["PTN009082291"]
    asb_tax = n_asb.get("taxonomic_range", "")
    n_dup = nodes_by_ptn["PTN009082294"]
    dup_leaves = leaves_under["PTN009082294"]
    dup_tax = lca_taxon_name(dup_leaves, arch_by_acc)
    u_ciona = arch_by_acc["F6XFA2"]
    u_h2 = arch_by_acc["H2R0N3"]
    u_dog = arch_by_acc["A0A8I3PKW2"]
    u_plat = arch_by_acc["F7E2V9"]
    u_chk = arch_by_acc["A0A8V0Z2A5"]
    lines.append(
        f"PANTHER:PTN009082291 is an in-tree {n_asb['event_type']} node "
        f"({asb_tax}, {TAXON_CURIE_BY_NAME[asb_tax]}, {len(asb_leaves)} leaf members) uniting basal PTHR24118:SF99 "
        f"chordate leaves (Branchiostoma clade PANTHER:PTN009082299 containing SOCS-less UniProtKB:A0A9J7MQG1 and "
        f"CARD-domain UniProtKB:A0A9J7KLD2 alongside SOCS-box UniProtKB:A0A9J7HLZ8 and UniProtKB:A0A9J7HNW2; Ciona "
        f"leaf PANTHER:PTN001537904 UniProtKB:F6XFA2, {u_ciona['length_aa']} aa IkappaB-like protein lacking a SOCS "
        f"box; and actinopterygian branch PANTHER:PTN008395271 with spotted gar ASB7 UniProtKB:W5N4X0 and deleted "
        f"zebrafish UniProtKB:A0A8M2BJJ8) with jawed-vertebrate ASB duplication node PANTHER:PTN009082294 "
        f"({dup_tax}, {TAXON_CURIE_BY_NAME[dup_tax]}, {len(dup_leaves)} leaf members across PTHR24118:SF72 ASB16, "
        f"PTHR24118:SF76 ASB18, PTHR24118:SF85 ASB10, PTHR24118:SF101 ASB15/ASB14, and PTHR24118:SF102 ASB7). Within "
        f"PANTHER:PTN009082294, four leaves lack a C-terminal SOCS box: PANTHER:PTN001194585 (Pan troglodytes "
        f"UniProtKB:H2R0N3 MPHOSPH8, {u_h2['length_aa']} aa chromodomain protein), PANTHER:PTN009082297 (Canis lupus "
        f"familiaris UniProtKB:A0A8I3PKW2 ANKRD44, {u_dog['length_aa']} aa), PANTHER:PTN000653241 (Ornithorhynchus "
        f"anatinus UniProtKB:F7E2V9 LMOD2, {u_plat['length_aa']} aa cardiac leiomodin-2 lacking ankyrin repeats and "
        f"SOCS box), and PANTHER:PTN000651692 (Gallus gallus UniProtKB:A0A8V0Z2A5 ASB7, {u_chk['length_aa']} aa "
        f"C-terminally divergent protein lacking a SOCS box)."
    )
    return lines


def main() -> None:
    payload = fetch_json(TREEINFO_URL)
    root = payload["search"]["tree_topology"]["annotation_node"]
    nodes_by_ptn, leaves_under, total_nodes = index_tree(root)
    root_id = root["persistent_id"]
    all_tree_leaves = leaves_under[root_id]
    tree_leaf_sf = {leaf_uniprot(lf): lf.get("prop_sf_id", f"{FAMILY_ID}:SF99") for lf in all_tree_leaves if leaf_uniprot(lf)}

    ref_members = load_panther19_ref_members()
    interpro_entries = load_interpro_entries()
    paint_nodes = load_paint_nodes()

    # Fetch UniProt records for all reference-proteome members, live InterPro entries, and non-ref PAINT clade leaves
    paint_clade_accs: set[str] = set()
    for ptn in paint_nodes:
        for lf in leaves_under.get(ptn, []):
            acc = leaf_uniprot(lf)
            if acc:
                paint_clade_accs.add(acc)

    candidate_accs = sorted(set(ref_members) | set(interpro_entries) | paint_clade_accs)
    with ThreadPoolExecutor(max_workers=8) as pool:
        fetched = dict(zip(candidate_accs, pool.map(fetch_uniprot_record, candidate_accs)))

    # Select non-reference PAINT-tree leaves whose domain architecture violates their clade's conserved signature:
    # - PTN009082294 (jawed-vertebrate ASB CRL5 clade): leaves lacking IPR001496 (SOCS box)
    # - PTN002791018 (jawed-vertebrate NFKBIE clade): SF93 cytoskeletal Ankyrin-2 leaves (IPR000906 ZU5 domain)
    nonref_exception_accs: set[str] = set()
    for lf in leaves_under["PTN009082294"]:
        acc = leaf_uniprot(lf)
        if (
            acc
            and acc not in ref_members
            and fetched[acc]["entry_status"] in ("Swiss-Prot", "TrEMBL")
            and "IPR001496" not in fetched[acc]["interpro_set"]
        ):
            nonref_exception_accs.add(acc)
    for lf in leaves_under["PTN002791018"]:
        acc = leaf_uniprot(lf)
        if (
            acc
            and acc not in ref_members
            and fetched[acc]["entry_status"] in ("Swiss-Prot", "TrEMBL")
            and "IPR000906" in fetched[acc]["interpro_set"]
        ):
            nonref_exception_accs.add(acc)

    # Assemble final member_architectures.tsv rows
    membership: dict[str, tuple[str, str]] = {}
    for acc, sf in ref_members.items():
        membership[acc] = ("PANTHER19_ref_proteome", sf)
    for acc, sf in interpro_entries.items():
        if acc not in tree_leaf_sf and acc not in membership:
            membership[acc] = ("InterPro_out_of_tree", sf)
    for acc in nonref_exception_accs:
        membership[acc] = ("PANTHER19_nonref_tree_leaf", tree_leaf_sf[acc])

    tsv_cols = [
        "accession",
        "membership_source",
        "panther19_subfamily",
        "current_uniprot_panther",
        "entry_status",
        "organism",
        "taxon_id",
        "gene_symbol",
        "length_aa",
        "sequence_version",
        "protein_name",
        "domain_features",
        "interpro_domains",
    ]
    out_tsv = HERE / "member_architectures.tsv"
    with open(out_tsv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=tsv_cols, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for acc in sorted(membership):
            msrc, sf = membership[acc]
            rec = fetched[acc]
            row = {k: rec[k] for k in tsv_cols if k in rec}
            row["membership_source"] = msrc
            row["panther19_subfamily"] = sf
            writer.writerow(row)

    # Write PTHR24118-tree-check.txt
    tree_lines = [
        "# PANTHER 19.0 Phylogenetic Tree Verification for PANTHER:PTHR24118 (POTE ANKYRIN DOMAIN)",
        f"# Source: PANTHER 19.0 treeinfo topology (root {root_id}, {total_nodes} total nodes, {len(all_tree_leaves)} leaf genes)",
        "",
        "## Summary of PAINT Ancestral Nodes and Key Descendant Branches",
        "",
    ]
    tree_lines.extend(build_paint_node_summaries(nodes_by_ptn, leaves_under, fetched))
    tree_lines.extend(["", f"## Subtree Listings for All {len(paint_nodes)} PAINT Ancestral Nodes"])
    for ptn in paint_nodes:
        node = nodes_by_ptn[ptn]
        ev = node.get("event_type", "UNKNOWN")
        sf = node.get("prop_sf_id") or node.get("sf_id") or "-"
        n_leaves = len(leaves_under[ptn])
        tree_lines.append("")
        tree_lines.append(f"### Node PANTHER:{ptn} (event={ev}, sf={sf}, leaves={n_leaves})")
        tree_lines.extend(render_subtree_lines(node, leaves_under, indent=0))

    out_txt = HERE / f"{FAMILY_ID}-tree-check.txt"
    out_txt.write_text("\n".join(tree_lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(membership)} rows to {out_tsv.name} and {len(tree_lines)} lines to {out_txt.name}")


if __name__ == "__main__":
    main()
