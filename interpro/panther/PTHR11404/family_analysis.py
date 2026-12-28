"""Tree, alignment and annotation survey of this PANTHER family.

Run from the repository root (after ``just fetch-panther-release``):

    uv run python interpro/panther/PTHR11404/family_analysis.py

The family is the name of the folder holding this script. Inputs:

* the PANTHER tree, family alignment and full-length leaf sequences of the release the
  repository is pinned to, read from ``.cache/panther_release/PANTHER<release>.sqlite``
  (built by ``just fetch-panther-release`` from PANTHER's own TreeGrafter bundle). The
  live PANTHER ``treeinfo`` service is asked only which release it serves and whether
  PAINT nodes missing from the pinned tree are in the live tree; none of its data is used
  for a residue or clade statement;
* the committed ``<FAMILY>-paint.tsv`` (PAINT rows) and, when present, the
  ``proposed_action`` targets, subfamily clade nodes and member exceptions of
  ``<FAMILY>-review.yaml``;
* UniProt REST: the anchor entry (sequence, sequence version, metal-binding features)
  and, for every tree leaf, whether the entry is reviewed, its protein name and length;
* QuickGO: every experimental GO annotation of every tree leaf, preceded by a positive
  control showing the query can return a hit.

Network responses are cached under the git-ignored ``.cache/panther_family_checks/``.
Writes ``<FAMILY>-family-analysis.txt`` beside this script. Nothing about the result is
hard-coded: the anchor positions below are inputs (each is checked against the anchor's
UniProt sequence, and the metal ligands are read from its UniProt features), and every
count is computed from the tree and the alignment.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import requests
import yaml

from ai_gene_review.etl.panther_release import (
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_checks" / FAMILY
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"

# Anchor: human SOD2 precursor numbering (UniProtKB:P04179). The four metal ligands are
# read from the entry's "Binding site" features; the positions below are second-sphere
# residues named in the literature (mature-enzyme numbering + 24-residue transit peptide).
ANCHOR = "P04179"
SECOND_SPHERE: dict[int, tuple[str, str]] = {
    54: ("H", "His30 (mature): gateway / proton relay"),
    58: ("Y", "Tyr34 (mature): gateway, hydrogen-bond network"),
    167: ("Q", "Gln143 (mature): Mn-type second-sphere Gln hydrogen-bonded to the metal-bound solvent"),
    185: ("W", "Trp161 (mature): active-site cage"),
    186: ("E", "Glu162 (mature): bridges the dimer to the partner's His163 ligand"),
}
# In Fe-specific SODs the second-sphere Gln comes from the N-terminal domain, four
# residues before the second His ligand (E. coli FeSOD Gln69/His73); Mn-specific enzymes
# carry Gly there (E. coli MnSOD Gly77/His81). Reported, not used as a criterion.
FE_TYPE_GLN_OFFSET = -4

# Evidence codes QuickGO reports for experimental annotations (GO evidence code names).
EXPERIMENTAL = ("EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP")
# Terms of the family's PAINT rows and their relatives, flagged in the annotation listing.
POSITIVE_CONTROL = ("P04179", "GO:0004784")
# Fe/Mn-SOD-fold proteins a reader might expect in this tree; the script reports which
# family of the pinned release each is a leaf of (inputs, not results).
RELATED: dict[str, str] = {
    "P00448": "E. coli SodA (Mn-SOD)",
    "P0AGD3": "E. coli SodB (Fe-SOD)",
    "P21276": "Arabidopsis FSD1 (chloroplast Fe-SOD)",
    "Q9LU64": "Arabidopsis FSD2 (chloroplast Fe-SOD)",
    "Q9FMX0": "Arabidopsis FSD3 (chloroplast Fe-SOD)",
    "P10662": "S. cerevisiae MRP1 (mitoribosomal mS43)",
    "P47141": "S. cerevisiae RSM26 (mitoribosomal mS42)",
}
OBO = Path("interpro/panther/panther.obo")


def family_names() -> dict[str, str]:
    """PANTHER family names from the committed panther.obo."""
    names: dict[str, str] = {}
    current = ""
    for line in OBO.read_text().splitlines():
        if line.startswith("id: PANTHER:"):
            current = line.removeprefix("id: PANTHER:")
        elif line.startswith("name: ") and current:
            names[current] = line.removeprefix("name: ")
            current = ""
    return names


def sgd_accession(sgd_id: str) -> tuple[str, str]:
    """UniProt accession and gene name carrying an SGD cross-reference."""
    data = cached_json(f"uniprot-sgd-{sgd_id}.json", f"{UNIPROT}/search",
                       {"query": f"xref:sgd-{sgd_id}", "fields": "accession,gene_names"})
    hit = data["results"][0]
    return hit["primaryAccession"], hit["genes"][0]["geneName"]["value"]


def cached_json(name: str, url: str, params: dict | None = None) -> dict:
    """Fetch a JSON document once and keep it in the git-ignored cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    r = requests.get(url, params=params, timeout=300, headers={"Accept": "application/json"})
    r.raise_for_status()
    data = r.json()
    path.write_text(json.dumps(data))
    return data


def uniprot_summaries(accessions: list[str]) -> dict[str, dict]:
    """Reviewed flag, protein name, gene and length for each accession (one cached call per 100)."""
    out: dict[str, dict] = {}
    for i in range(0, len(accessions), 100):
        chunk = accessions[i : i + 100]
        data = cached_json(
            f"uniprot-summary-{i}.json",
            f"{UNIPROT}/search",
            {
                "query": " OR ".join(f"accession:{a}" for a in chunk),
                "fields": "accession,reviewed,protein_name,gene_names,length,sequence_version",
                "size": "500",
            },
        )
        for e in data["results"]:
            if "sequence" not in e:  # an entry UniProt has since deleted or merged
                out[e["primaryAccession"]] = {"reviewed": False, "name": f"{e['entryType']} UniProt entry", "gene": "-", "length": 0}
                continue
            desc = e.get("proteinDescription", {})
            name = (desc.get("recommendedName") or (desc.get("submissionNames") or [{}])[0]).get("fullName", {})
            genes = e.get("genes") or [{}]
            gene = genes[0].get("geneName", genes[0].get("orderedLocusNames", [{}])[0] if genes[0].get("orderedLocusNames") else {})
            out[e["primaryAccession"]] = {
                "reviewed": e["entryType"].startswith("UniProtKB reviewed"),
                "name": name.get("value", "?"),
                "gene": gene.get("value", "-") if isinstance(gene, dict) else "-",
                "length": e["sequence"]["length"],
            }
            for sec in e.get("secondaryAccessions", []):
                out.setdefault(sec, out[e["primaryAccession"]])
    return out


def quickgo(accessions: list[str], tag: str) -> list[dict]:
    """Every experimental annotation of the given accessions (paged, cached per batch)."""
    rows: list[dict] = []
    for i in range(0, len(accessions), 50):
        chunk = accessions[i : i + 50]
        page = 1
        while True:
            data = cached_json(
                f"quickgo-{tag}-{i}-{page}.json",
                QUICKGO,
                {"geneProductId": ",".join(chunk), "limit": "200", "page": str(page)},
            )
            # QuickGO silently ignores an evidence filter it does not recognise, so every
            # row is fetched and the evidence code is filtered here.
            rows.extend(x for x in data["results"] if x["goEvidence"] in EXPERIMENTAL)
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    return rows


def go_names(ids: list[str]) -> dict[str, str]:
    """Labels for GO ids (the annotation search returns none)."""
    out: dict[str, str] = {}
    for i in range(0, len(ids), 50):
        chunk = ids[i : i + 50]
        data = cached_json(
            f"goterms-{i}.json",
            "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/" + ",".join(chunk),
        )
        for t in data["results"]:
            out[t["id"]] = t["name"] + (" [OBSOLETE]" if t.get("isObsolete") else "")
    return out


def label(tree: FamilyTree, an: str) -> str:
    """One-line description of a tree node: PTN id, event, taxon or leaf id, leaf count."""
    node = tree.nodes[an]
    ptn = tree.ptn_of.get(an, an)
    if tree.is_leaf(an):
        lf = tree.leaf(an)
        return f"{ptn} leaf {lf.organism} UniProtKB:{lf.accession} ({tree.subfamily_of.get(an, '-')})"
    after, before = tree.taxon_bounds(an)
    where = node.taxon or f"after {after or '?'} before {'/'.join(before)}"
    return f"{ptn} [{node.event}] {where}; {len(tree.leaves_below(an))} leaves"


def main() -> None:
    """Write the family analysis report."""
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the pinned PANTHER release")
    msa = release.alignment(FAMILY)
    by_long_id = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    full = {an: by_long_id.get(tree.nodes[an].long_id, "") for an in leaves}
    acc_of = {an: tree.leaf(an).accession for an in leaves}
    an_of_acc = {acc: an for an, acc in acc_of.items()}
    out: list[str] = []
    w = out.append

    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(f"pinned PANTHER release {manifest['release']} (TreeGrafter bundle last modified "
      f"{manifest['source_last_modified']}); tree {len(leaves)} leaves, "
      f"{len(tree.nodes) - len(leaves)} internal nodes; alignment rows {len(msa)}, "
      f"{len(next(iter(msa.values())))} columns; leaves with a full-length sequence: "
      f"{sum(bool(full[x]) for x in leaves)}")

    # ---- 0. live API release -----------------------------------------------------------
    live = cached_json("live-treeinfo.json", f"{PANTHER_API}/treeinfo", {"family": FAMILY})
    live_version = live["search"]["product"]["version"]
    live_ptns: set[str] = set()
    live_leaves = 0
    stack = [live["search"]["tree_topology"]["annotation_node"]]
    while stack:
        n = stack.pop()
        live_ptns.add(n["persistent_id"])
        ch = n.get("children", {}).get("annotation_node", [])
        ch = [ch] if isinstance(ch, dict) else ch
        live_leaves += not ch
        stack.extend(ch)
    w(f"live PANTHER treeinfo service serves release {live_version}: {len(live_ptns)} nodes, "
      f"{live_leaves} leaves for {FAMILY}. It is NOT the pinned release; it is used below only "
      "to say whether a PAINT node missing from the pinned tree exists in the live tree.")
    w("")

    # ---- 1. topology ---------------------------------------------------------------------
    w("## 1. Topology (pinned release)")
    w("root: " + label(tree, tree.root))
    sf_names: dict[str, str] = {}
    with (HERE / f"{FAMILY}-entries.csv").open() as fh:
        members = list(csv.DictReader(fh))
    for m in members:
        sf_names[m["subfamily"]] = m["subfamily_name"]
    sf_leaves: dict[str, list[str]] = defaultdict(list)
    for an in leaves:
        sf_leaves[tree.subfamily_of.get(an, "-")].append(an)
    for sf, lv in sorted(sf_leaves.items(), key=lambda kv: -len(kv[1])):
        top = lv[0]
        for other in lv[1:]:
            top = tree.mrca(top, other)
        orgs = Counter(tree.leaf(x).organism for x in lv)
        extra = len(tree.leaves_below(top)) - len(lv)
        w(f"subfamily {sf} ({sf_names.get(sf, 'name not in entries.csv')}): {len(lv)} leaves; "
          f"common ancestor {label(tree, top)}"
          + (f" (which also holds {extra} leaves of other subfamilies)" if extra else "")
          + "; " + " ".join(f"{o}={c}" for o, c in sorted(orgs.items())))
    for an, node in tree.nodes.items():
        if node.event in ("DUPLICATION", "HORIZONTAL_TRANSFER"):
            w(f"{node.event.lower()} {label(tree, an)}: children "
              + " | ".join(label(tree, k) for k in node.children))
    w("")

    fam_names = family_names()
    w("related Fe/Mn-SOD-fold proteins and the pinned-release family each is a leaf of:")
    for acc, what in RELATED.items():
        hits = sorted({fam for fam, _ in release.locate_accession(acc)})
        w(f"  UniProtKB:{acc} {what}: " + (", ".join(f"{f} ({fam_names.get(f, '?')})" for f in hits) or "no family"))
    w("")

    # ---- 2. PAINT rows -------------------------------------------------------------------
    w("## 2. PAINT rows mapped onto the pinned tree")
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        paint = [r for r in csv.reader(fh, delimiter="\t") if len(r) > 6 and r[1].startswith("PTN")]
    for r in paint:
        node, term, aspect, ev, neg, seeds, date = r[1], r[2], r[3], r[4], r[5], r[6], r[-1]
        an = tree.an_of.get(node)
        if an is None:
            where = release.locate_node(node)
            w(f"{ev} {node} {term} ({aspect}) negated={neg} date={date}: NOT a node of the pinned "
              f"{FAMILY} tree; pinned release places it in {where[0] if where else 'no family'}"
              f"{' as that family root' if where and release.tree(where[0]).root == where[1] else ''}; "
              f"present in the live release-{live_version} {FAMILY} tree: {node in live_ptns}")
            for seed in filter(None, seeds.split("|")):
                acc, gene = (seed.split(":")[-1], "") if seed.startswith("UniProtKB:") else ("", "")
                if seed.startswith("SGD:"):
                    acc, gene = sgd_accession(seed.split(":")[-1])
                hits = release.locate_accession(acc) if acc else []
                who = f" = UniProtKB:{acc} {gene}".rstrip() if gene else ""
                w(f"    seed {seed}{who}: " + (f"pinned-release leaf of {hits[0][0]} ({fam_names.get(hits[0][0], '?')})" if hits else
                                          f"{'not a leaf' if tree.find_leaf(seed) is None else 'a leaf'} of the pinned {FAMILY} tree"))
            continue
        sf = Counter(tree.subfamily_of.get(x, "-") for x in tree.leaves_below(an))
        w(f"{ev} {node} {term} ({aspect}) negated={neg} date={date}: {label(tree, an)}; "
          + ", ".join(f"{k}={v}" for k, v in sorted(sf.items())))
        seeded: set[str] = set()
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                for acc in release.alias_accessions(seed):
                    leaf = leaf or an_of_acc.get(acc)
            if leaf is None:
                w(f"    seed {seed}: no leaf of the pinned tree carries this id")
            elif not tree.is_ancestor(an, leaf):
                w(f"    seed {seed}: {label(tree, leaf)} is OUTSIDE the node's clade")
            else:
                path = tree.path(an, leaf)
                child = path[1] if len(path) > 1 else an
                seeded.add(child)
                w(f"    seed {seed}: {label(tree, leaf)}; under child {label(tree, child)}")
        unseeded = [k for k in tree.nodes[an].children if k not in seeded]
        if unseeded:
            w("    children with no seed below: " + " | ".join(label(tree, k) for k in unseeded))
    w("")

    # ---- 3. UniProt status of every leaf -------------------------------------------------
    info = uniprot_summaries(sorted(acc_of.values()))
    reviewed = {an for an in leaves if info.get(acc_of[an], {}).get("reviewed")}
    w("## 3. Tree leaves: UniProt status")
    w(f"{len(reviewed)} of {len(leaves)} leaves are reviewed (Swiss-Prot) entries; "
      f"{sum(acc_of[an] not in info for an in leaves)} leaf accessions were not returned by UniProt.")
    in_csv = {m["id"] for m in members}
    w(f"{FAMILY}-entries.csv lists {len(members)} reviewed InterPro members, of which "
      f"{sum(a in in_csv for a in acc_of.values())} are tree leaves; the rest are HMM-classified "
      "sequences outside the tree.")
    w("")

    # ---- 4. key residues ------------------------------------------------------------------
    anchor = cached_json(f"uniprot-{ANCHOR}.json", f"{UNIPROT}/{ANCHOR}.json")
    aseq = anchor["sequence"]["value"]
    a_an = an_of_acc[ANCHOR]
    w("## 4. Key residues projected from the anchor through the family alignment")
    w(f"anchor UniProtKB:{ANCHOR} sequence version {anchor['entryAudit']['sequenceVersion']}, "
      f"length {len(aseq)}; PANTHER full-length sequence identical to UniProt: {full[a_an] == aseq}")
    sites: dict[int, tuple[str, str]] = {}
    for f in anchor["features"]:
        if f["type"] == "Binding site" and "Mn" in f.get("ligand", {}).get("name", ""):
            p = f["location"]["start"]["value"]
            sites[p] = (aseq[p - 1], f"UniProt binding site {f['ligand']['name']}")
        if f["type"] == "Transit peptide":
            w(f"anchor transit peptide (UniProt feature): {f['location']['start']['value']}-"
              f"{f['location']['end']['value']}")
    ligands = sorted(sites)
    for p, (res, role) in SECOND_SPHERE.items():
        if aseq[p - 1] != res:
            raise SystemExit(f"anchor position {p} is {aseq[p - 1]}, script expects {res}")
        sites[p] = (res, role)
    fe_pos = ligands[1] + FE_TYPE_GLN_OFFSET
    sites[fe_pos] = (aseq[fe_pos - 1], f"Fe-type Gln position ({-FE_TYPE_GLN_OFFSET} before ligand {ligands[1]}); Gly in Mn-type")
    a_embed = embed_row(msa[a_an], full[a_an])
    assert a_embed is not None
    cols: dict[int, int] = {}
    for p in sorted(sites):
        col = column_of_position(a_embed, p)
        certain = col is not None and a_embed[col][1]
        w(f"site {sites[p][0]}{p}: {sites[p][1]}; alignment column "
          f"{col if col is not None else 'NOT ALIGNED'}{'' if certain else ' (position uncertain)'}")
        if col is not None:
            cols[p] = col
    order = sorted(cols)
    w("")
    w("per leaf (order: " + " ".join(f"{sites[p][0]}{p}" for p in order) + "); '-' = alignment gap; "
      "aligned = residues in match columns / full length; * = reviewed entry")
    state: dict[str, str] = {}
    lig_state: dict[str, str] = {}
    for an in leaves:
        row = msa[an]
        s = "".join(row[cols[p]] for p in order)
        state[an] = s
        lig_state[an] = "".join(row[cols[p]] for p in ligands)
        lf = tree.leaf(an)
        i = info.get(lf.accession, {})
        w(f"{tree.subfamily_of.get(an, '-'):15s} {lf.organism:6s} {lf.accession:11s}{'*' if an in reviewed else ' '} "
          f"{tree.ptn_of[an]} {s}  ligands={lig_state[an]}  aligned={len(row) - row.count('-')}/{len(full[an]) or '?'} "
          f"{i.get('gene', '-')} | {i.get('name', '?')}")
    w("")
    w("reviewed leaves: the same sites in each protein's OWN numbering (alignment row laid back on the "
      "full-length PANTHER sequence; '?' = position not uniquely determined, '-' = gap)")
    for an in sorted(reviewed, key=lambda x: (tree.leaf(x).organism, acc_of[x])):
        emb = embed_row(msa[an], full[an])
        if emb is None:
            w(f"  {tree.leaf(an).organism} {acc_of[an]}: alignment row is not a subsequence of the full-length sequence")
            continue
        parts = []
        for p in order:
            pos, certain = emb[cols[p]]
            parts.append(f"{sites[p][0]}{p}->" + (f"{full[an][pos - 1]}{pos}{'' if certain else '?'}" if pos else "-"))
        w(f"  {tree.leaf(an).organism} {acc_of[an]} (PANTHER sequence length {len(full[an])}, UniProt length "
          f"{info[acc_of[an]]['length']}): " + " ".join(parts))
    w("")
    anchor_lig = lig_state[a_an]
    w(f"metal-ligand tetrad of the anchor ({' '.join(f'{sites[p][0]}{p}' for p in ligands)}): {anchor_lig}")
    intact = [an for an in leaves if lig_state[an] == anchor_lig]
    broken = [an for an in leaves if lig_state[an] != anchor_lig]
    w(f"leaves with the anchor's tetrad: {len(intact)} of {len(leaves)}; without: {len(broken)}")
    for an in broken:
        lf = tree.leaf(an)
        gaps = lig_state[an].count("-")
        kind = "alignment gap(s) only" if all(c == "-" or c == a for c, a in zip(lig_state[an], anchor_lig)) else "SUBSTITUTION"
        w(f"    not intact: {label(tree, an)} ligands={lig_state[an]} ({kind}; {gaps} gap(s)); "
          f"reviewed={an in reviewed}; aligned {len(msa[an]) - msa[an].count('-')}/{len(full[an]) or '?'}; "
          f"{info.get(lf.accession, {}).get('name', '?')}")
    w("")
    w("per subfamily: variants of all sites (order as above) and of the ligand tetrad")
    for sf, lv in sorted(sf_leaves.items(), key=lambda kv: -len(kv[1])):
        w(f"  {sf} ({len(lv)} leaves): sites " + " ".join(f"{k}={v}" for k, v in Counter(state[x] for x in lv).most_common())
          + "; tetrad " + " ".join(f"{k}={v}" for k, v in Counter(lig_state[x] for x in lv).most_common()))
    w("per clade (children of the family root, then of every PAINT node and its children):")
    clades: list[str] = list(tree.nodes[tree.root].children)
    for r in paint:
        an = tree.an_of.get(r[1])
        if an:
            clades.append(an)
            clades.extend(tree.nodes[an].children)
            for k in tree.nodes[an].children:
                clades.extend(tree.nodes[k].children)
    seen: set[str] = set()
    for an in clades:
        if an in seen:
            continue
        seen.add(an)
        lv = tree.leaves_below(an)
        w(f"  {label(tree, an)}: tetrad " + " ".join(f"{k}={v}" for k, v in Counter(lig_state[x] for x in lv).most_common())
          + f"; {sites[167][0]}167 column: " + " ".join(f"{k}={v}" for k, v in Counter(msa[x][cols[167]] for x in lv).most_common())
          + f"; Fe-type Gln column ({fe_pos}): " + " ".join(f"{k}={v}" for k, v in Counter(msa[x][cols[fe_pos]] for x in lv).most_common()))
    w("")

    # ---- 5. N-terminal extension relative to the anchor's mature start -------------------
    w("## 5. N-terminal extension before the first aligned residue")
    w("residues of the full-length sequence that precede the first alignment match column "
      "(a mitochondrial presequence, another targeting sequence, or a gene-model difference; "
      "the number alone does not say which)")
    for sf, lv in sorted(sf_leaves.items(), key=lambda kv: -len(kv[1])):
        ext = []
        for an in lv:
            emb = embed_row(msa[an], full[an]) if full[an] else None
            first = next((p for p, _ in emb if p), None) if emb else None
            ext.append((tree.leaf(an).organism, acc_of[an], first - 1 if first else None))
        if len(lv) <= 12:
            w(f"  {sf}: " + " ".join(f"{o}:{a}={e}" for o, a, e in ext))
        else:
            vals = [e for _, _, e in ext if e is not None]
            w(f"  {sf}: {len(lv)} leaves; extension min {min(vals)} median {sorted(vals)[len(vals) // 2]} max {max(vals)}; "
              f"leaves with extension < 10: " + (" ".join(f"{o}:{a}={e}" for o, a, e in ext if e is not None and e < 10) or "none"))
    w("")

    # ---- 6. experimental GO annotations of every leaf (QuickGO) --------------------------
    w("## 6. Experimental GO annotations of every tree leaf (QuickGO)")
    ctl = cached_json("quickgo-control.json", QUICKGO,
                      {"geneProductId": POSITIVE_CONTROL[0], "goId": POSITIVE_CONTROL[1], "limit": "100"})
    ctl_exp = sorted({x["goEvidence"] + ":" + x["reference"] for x in ctl["results"] if x["goEvidence"] in EXPERIMENTAL})
    ctl_other = sorted({x["goEvidence"] for x in ctl["results"] if x["goEvidence"] not in EXPERIMENTAL})
    w(f"positive control: {POSITIVE_CONTROL[0]} x {POSITIVE_CONTROL[1]} returns {ctl['numberOfHits']} rows, "
      f"{len(ctl_exp)} distinct experimental evidence/reference pairs after filtering on the evidence code "
      f"({', '.join(ctl_exp)}); non-experimental codes filtered out: {', '.join(ctl_other) or 'none'}")
    if not ctl_exp:
        raise SystemExit("QuickGO positive control returned nothing; the annotation listing cannot be trusted")
    rows = quickgo(sorted(acc_of.values()), "leaves")
    names = go_names(sorted({x["goId"] for x in rows}))
    per: dict[str, dict[tuple[str, str], set[str]]] = defaultdict(lambda: defaultdict(set))
    for x in rows:
        acc = x["geneProductId"].split(":")[1].split("-")[0]
        qual = x["qualifier"]
        per[acc][(x["goAspect"][0].upper() if x["goAspect"] != "cellular_component" else "C", f"{qual} {x['goId']} {names.get(x['goId'], '?')}")].add(
            f"{x['goEvidence']}:{x['reference']}")
    w(f"{len(rows)} experimental annotation rows on {len(per)} of {len(leaves)} leaves "
      f"(evidence codes queried: {', '.join(EXPERIMENTAL)}); leaves not listed have none.")
    for an in leaves:
        acc = acc_of[an]
        if acc not in per:
            continue
        w(f"{label(tree, an)} {info.get(acc, {}).get('gene', '-')}")
        for (aspect, term), refs in sorted(per[acc].items()):
            w(f"    {aspect} {term}: {', '.join(sorted(refs))}")
    w("")
    w("leaves with an experimental annotation to each PAINT term (exact term id):")
    for term in sorted({r[2] for r in paint}):
        hits = sorted(tree.leaf(an).organism + ":" + acc_of[an] for an in leaves
                      if any(term in t for _, t in per.get(acc_of[an], {})))
        w(f"  {term} {names.get(term, '')}: {len(hits)} leaves: {' '.join(hits) or 'none'}")
    w("leaves with an experimental cellular-component annotation, by term:")
    cc: dict[str, list[str]] = defaultdict(list)
    for an in leaves:
        for aspect, term in per.get(acc_of[an], {}):
            if aspect == "C":
                cc[term].append(tree.leaf(an).organism + ":" + acc_of[an])
    for term, hits in sorted(cc.items(), key=lambda kv: -len(kv[1])):
        w(f"  {term}: {' '.join(sorted(hits))}")
    w("")

    # ---- 7. nodes the review names ---------------------------------------------------------
    review_path = HERE / f"{FAMILY}-review.yaml"
    w("## 7. Nodes named by the family review (read from the review file)")
    if review_path.exists():
        review = yaml.safe_load(review_path.read_text())
        named: list[tuple[str, str]] = []
        for na in review.get("node_assessments", []):
            pa = na.get("proposed_action") or {}
            if pa.get("target_node_id"):
                named.append((f"proposed_action {pa['paint_action']} for {na['node_id']} {na['asserted_term']['id']}", pa["target_node_id"]))
        for sf in review.get("subfamilies", []):
            if sf.get("clade_node_id"):
                named.append((f"clade_node_id of {sf['subfamily_id']}", sf["clade_node_id"]))
        for ta in review.get("term_assessments", []):
            for ex in ta.get("member_exceptions", []) or []:
                for key in ("pruned_node_id", "lost_in_clade_node_id"):
                    if ex.get(key):
                        named.append((f"{key} of exception {ex['member']['id']} for {ta['assessed_term']['id']}", ex[key]))
        if not named:
            w("the review names no target, clade or exception node")
        for why, curie in named:
            ptn = curie.removeprefix("PANTHER:")
            an = tree.an_of.get(ptn)
            if an is None:
                w(f"{why}: {ptn} is NOT a node of the pinned tree")
                continue
            lv = tree.leaves_below(an)
            sfc = Counter(tree.subfamily_of.get(x, "-") for x in lv)
            w(f"{why}: {label(tree, an)}; subfamilies " + ", ".join(f"{k}={v}" for k, v in sorted(sfc.items()))
              + "; leaves: " + " ".join(f"{tree.leaf(x).organism}:{acc_of[x]}" for x in lv))
        w("")
        w("N-terminal 60 residues (full-length PANTHER sequence) of every leaf under the parent of each "
          "proposed-action target; * marks leaves inside the target")
        for why, curie in named:
            if not why.startswith("proposed_action"):
                continue
            an = tree.an_of.get(curie.removeprefix("PANTHER:"))
            if an is None or tree.nodes[an].parent is None:
                continue
            parent = tree.nodes[an].parent
            w(f"{why}; parent {label(tree, parent)}")
            inside = set(tree.leaves_below(an))
            for x in tree.leaves_below(parent):
                w(f"  {'*' if x in inside else ' '} {tree.leaf(x).organism:6s} {acc_of[x]:11s} "
                  f"{tree.subfamily_of.get(x, '-'):15s} {full[x][:60]}")
    else:
        w("no review file")

    (HERE / f"{FAMILY}-family-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-family-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
