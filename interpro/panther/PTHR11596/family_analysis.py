"""Tree, alignment and experimental-annotation analysis for this PANTHER family.

Run from the repository root (after ``just fetch-panther-release``, once per machine):

    uv run python interpro/panther/PTHR11596/family_analysis.py

The family is the name of the folder holding this script.

Inputs
------
* The tree, the family alignment and the full-length leaf sequences come from the
  repository's pinned PANTHER release (``ai_gene_review.etl.panther_release``), not from
  the live PANTHER services, so every node id, leaf count and alignment column printed
  here is that of the pinned release. The live ``treeinfo`` service is asked once only to
  record which release it currently serves.
* Current UniProt records of every tree leaf and of every reviewed family member listed
  in ``<FAMILY>-entries.csv`` (sequence, review status, protein existence, active-site,
  metal-binding, signal-peptide, lipidation and propeptide features).
* QuickGO annotations of every tree leaf, kept when the evidence code is experimental.
  Before the result is used, a positive control is run and printed (the first
  experimental annotation QuickGO returns for the alignment anchor).

Fetched documents are cached, git-ignored, under ``.cache/family_analysis/<FAMILY>/``.

Method
------
Nothing about the result is hard-coded. Key positions are the ``Active site`` and
``Binding site`` features of the anchor proteins named in ``ANCHORS`` (read from their
current UniProt records), used only when the anchor's PANTHER sequence equals its current
UniProt sequence. A position is carried to the other leaves through the alignment column
that holds it. PANTHER alignment rows contain only residues in the family model's match
columns, so each row is laid back on the leaf's full-length PANTHER sequence
(``embed_row``) and every residue is reported in the protein's own numbering; a ``?``
marks a position that the embedding does not determine uniquely.

Reviewed members that are not tree leaves have no alignment row. They are aligned
pairwise (Biopython, global, BLOSUM62) to the first anchor and read at its positions.

The C-terminal hydropathy column is a crude sequence heuristic, labelled as such
in the output; it is not a GPI-anchor prediction.

Output: ``<FAMILY>-family-analysis.txt`` next to this script.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import FamilyTree, PantherRelease, embed_row
from ai_gene_review.etl.panther_trees import served_release

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "family_analysis" / FAMILY
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
UNIPROT = "https://rest.uniprot.org/uniprotkb/search"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
EXPERIMENTAL = {"EXP", "IDA", "IMP", "IGI", "IPI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
UNIPROT_FIELDS = (
    "accession,id,reviewed,protein_existence,sequence,sequence_version,gene_names,organism_name,"
    "protein_name,ft_act_site,ft_binding,ft_signal,ft_lipid,ft_propep,ft_transmem,fragment"
)
# Anchors: the family review's reference protein first, then the bacterial enzyme in
# which the mechanism was worked out. Their UniProt features define the key positions.
ANCHORS = ("P05187", "P00634")
# Characterised members that are neither tree leaves nor in the entries file, read in
# section 6 beside the reviewed non-leaf members. O96056 is the Bombyx mori soluble
# midgut isozyme (s-Alp), the comparator for a non-anchored insect enzyme.
EXTRA_MEMBERS = ("O96056",)
# Kyte-Doolittle hydropathy (J Mol Biol 1982, 157:105), used only for the C-terminal-end heuristic.
KD = dict(zip("ARNDCQEGHILKMFPSTWYV", (1.8, -4.5, -3.5, -3.5, 2.5, -3.5, -3.5, -0.4, -3.2, 4.5, 3.8, -3.9, 1.9, 2.8, -1.6, -0.8, -0.7, -0.9, -1.3, 4.2)))
TAIL_WINDOW = 25
RUN_WINDOW = 12
KD_MIN = 1.6

def cached_json(name: str, url: str, params: dict[str, str]) -> Any:
    """Return JSON from ``url``, cached as ``name`` under the family cache."""
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    r = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=300)
    r.raise_for_status()
    data = r.json()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data))
    return data


def fetch_uniprot(accs: list[str], prefix: str) -> dict[str, dict]:
    """Current UniProt records for ``accs`` (batched search), keyed by primary accession."""
    out: dict[str, dict] = {}
    for i in range(0, len(accs), 60):
        batch = accs[i : i + 60]
        data = cached_json(
            f"{prefix}-{i:04d}.json",
            UNIPROT,
            {
                "query": " OR ".join(f"accession:{a}" for a in batch),
                "fields": UNIPROT_FIELDS,
                "format": "json",
                "size": "500",
            },
        )
        for rec in data["results"]:
            if "sequence" in rec:  # deleted or merged entries are served without one
                out[rec["primaryAccession"]] = rec
    return out


def fetch_quickgo(accs: list[str]) -> list[dict]:
    """All GO annotations of ``accs`` from QuickGO, every page; the caller filters codes."""
    rows: list[dict] = []
    for i in range(0, len(accs), 50):
        batch = accs[i : i + 50]
        page = 1
        while True:
            data = cached_json(
                f"quickgo-{i:04d}-p{page}.json",
                QUICKGO,
                {
                    "geneProductId": ",".join(batch),
                    "includeFields": "goName",
                    "limit": "200",
                    "page": str(page),
                },
            )
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    return rows


def features(rec: dict, kind: str) -> list[tuple[int, int, str]]:
    """(start, end, ligand-or-description) of a UniProt record's features of ``kind``."""
    out = []
    for f in rec.get("features", []):
        if f["type"] != kind:
            continue
        start, end = f["location"]["start"].get("value"), f["location"]["end"].get("value")
        if start is None or end is None:
            continue
        label = (f.get("ligand") or {}).get("name", "") or f.get("description", "")
        out.append((start, end, label))
    return out


def protein_name(rec: dict) -> str:
    """Recommended (or first submitted) protein name of a UniProt record."""
    desc = rec.get("proteinDescription", {})
    name = desc.get("recommendedName") or (desc.get("submissionNames") or [{}])[0]
    return name.get("fullName", {}).get("value", "?")


def gene_name(rec: dict) -> str:
    """Primary gene name, else first ordered-locus or ORF name, else '-'."""
    for g in rec.get("genes", []):
        if "geneName" in g:
            return g["geneName"]["value"]
        for key in ("orderedLocusNames", "orfNames"):
            if g.get(key):
                return g[key][0]["value"]
    return "-"


def status(rec: dict | None) -> str:
    """Swiss-Prot, TrEMBL or absent, with the UniProt protein-existence level."""
    if not rec:
        return "not-in-UniProt"
    kind = "TrEMBL" if "unreviewed" in rec["entryType"].lower() else "Swiss-Prot"
    return f"{kind}/PE{rec.get('proteinExistence', '?')[0]}"


def tail_hydropathy(seq: str) -> tuple[float, str]:
    """Highest mean Kyte-Doolittle hydropathy of a RUN_WINDOW window in the last TAIL_WINDOW residues.

    >>> tail_hydropathy("K" * 40 + "L" * 15)[0]
    3.8
    >>> tail_hydropathy("K" * 60)[0]
    -3.9
    """
    tail = seq[-TAIL_WINDOW:]
    best = -9.0
    for i in range(0, max(1, len(tail) - RUN_WINDOW + 1)):
        window = tail[i : i + RUN_WINDOW]
        best = max(best, sum(KD.get(c, 0.0) for c in window) / len(window))
    return round(best, 2), tail


def taxon_label(tree: FamilyTree, an: str) -> str:
    """Event and taxon of an internal node, as PANTHER labels it."""
    node = tree.nodes[an]
    if node.event == "SPECIATION" and node.taxon:
        return f"SPECIATION {node.taxon}"
    after, before = tree.taxon_bounds(an)
    return f"{node.event} after {after or '?'} before {'/'.join(before)}"


def main() -> None:
    """Write the analysis report for FAMILY."""
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the pinned PANTHER release")
    msa = release.alignment(FAMILY)
    full = {k.rsplit("UniProtKB=", 1)[-1]: v for k, v in release.sequences(FAMILY).items()}
    live = cached_json("treeinfo-live.json", f"{PANTHER_API}/treeinfo", {"family": FAMILY})
    leaves = tree.leaves_below(tree.root)
    ptn = tree.ptn_of
    acc_of = {an: tree.leaf(an).accession for an in leaves}
    org_of = {an: tree.leaf(an).organism for an in leaves}
    sf_of = {an: tree.subfamily_of.get(an, "").split(":")[-1] for an in leaves}
    accs = sorted(set(acc_of.values()))
    uni = fetch_uniprot(accs, "uniprot-leaves")
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        paint = [r for r in csv.DictReader(fh, delimiter="\t") if r["node"].startswith("PTN")]
    paint_ans = {tree.an_of[r["node"]]: r for r in paint if r["node"] in tree.an_of}

    out: list[str] = []
    w = out.append
    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(
        f"pinned PANTHER release {manifest['release']} (bundle last modified "
        f"{manifest['source_last_modified']}); live PANTHER treeinfo service currently serves "
        f"release {served_release(live)}. Tree, alignment and node ids below are those of the pinned release."
    )
    w(
        f"tree: {len(leaves)} leaves in {len(set(org_of.values()))} organisms, "
        f"{len(tree.nodes) - len(leaves)} internal nodes; alignment rows {len(msa)}, "
        f"{len(next(iter(msa.values())))} columns; UniProt records found for "
        f"{sum(a in uni for a in accs)} of {len(accs)} leaf accessions"
    )
    w("leaf subfamilies: " + ", ".join(f"{k}={v}" for k, v in sorted(Counter(sf_of.values()).items())))
    w("organisms: " + " ".join(f"{k}={v}" for k, v in sorted(Counter(org_of.values()).items())))
    w("")

    # ---------------------------------------------------------------- 1. node table
    w("## 1. Every internal node (tree order): id, event and taxon, leaves, species, leaf subfamilies")
    w("A proposed-action target node is checkable here. PAINT marks nodes carrying a PAINT row.")

    def walk(an: str, depth: int) -> None:
        if tree.is_leaf(an):
            return
        below = tree.leaves_below(an)
        sfs = Counter(sf_of[x] for x in below)
        tag = ""
        if an in paint_ans:
            tag = " PAINT:" + ",".join(r["go_id"] for r in paint if r["node"] == ptn[an])
        w(
            f"{'. ' * depth}node {ptn[an]} {taxon_label(tree, an)} leaves={len(below)} "
            f"species={len({org_of[x] for x in below})} "
            + ",".join(f"{k}={v}" for k, v in sorted(sfs.items()))
            + tag
        )
        for child in tree.nodes[an].children:
            walk(child, depth + 1)

    walk(tree.root, 0)
    w("")

    # ---------------------------------------------------------------- 2. subfamilies
    w("## 2. Subfamilies: deepest node holding every leaf of the subfamily")
    for sf in sorted(set(sf_of.values()), key=lambda s: int(s[2:])):
        members = [x for x in leaves if sf_of[x] == sf]
        common = members[0]
        for m in members[1:]:
            common = tree.mrca(common, m)
        below = tree.leaves_below(common)
        orgs = Counter(org_of[x] for x in members)
        where = (
            f"{ptn[common]} {taxon_label(tree, common)}"
            if not tree.is_leaf(common)
            else f"leaf {ptn[common]}"
        )
        w(
            f"subfamily {sf} leaves={len(members)} common ancestor {where} leaves below={len(below)} "
            f"({'monophyletic' if len(below) == len(members) else 'NOT monophyletic'}); "
            + " ".join(f"{k}={v}" for k, v in sorted(orgs.items()))
        )
    w("")

    # ---------------------------------------------------------------- 3. PAINT rows
    w("## 3. PAINT rows mapped onto the tree")
    for r in paint:
        an = tree.an_of.get(r["node"])
        if an is None:
            w(f"{r['evidence']} {r['node']} {r['go_id']}: NODE NOT IN TREE")
            continue
        below = tree.leaves_below(an)
        sfs = Counter(sf_of[x] for x in below)
        w(
            f"{r['evidence']} {r['node']} {r['go_id']} ({r['aspect']}) negated={r['negated']} date={r['date']} "
            f"PAINT taxon={r['taxon'] or '-'}: {taxon_label(tree, an)}; {len(below)} leaves in "
            f"{len({org_of[x] for x in below})} species; "
            + ", ".join(f"{k}={v}" for k, v in sorted(sfs.items()))
        )
        seeded: set[str] = set()
        for seed in filter(None, r["seeds"].split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                w(f"    seed {seed}: no tree leaf carries this id")
                continue
            if leaf not in below:
                w(f"    seed {seed}: leaf {ptn[leaf]} UniProtKB:{acc_of[leaf]} is OUTSIDE the node's clade")
                continue
            child = next((k for k in tree.nodes[an].children if leaf in tree.leaves_below(k)), an)
            seeded.add(child)
            rec = uni.get(acc_of[leaf])
            w(
                f"    seed {seed}: leaf {ptn[leaf]} {org_of[leaf]} UniProtKB:{acc_of[leaf]} "
                f"{gene_name(rec) if rec else '-'} {sf_of[leaf]}, below child {ptn[child]}"
            )
        seed_leaves = [x for x in map(tree.find_leaf, filter(None, r["seeds"].split("|"))) if x in below]
        if seed_leaves:
            top = seed_leaves[0]
            for x in seed_leaves[1:]:
                top = tree.mrca(top, x)
            under = tree.leaves_below(top)
            where = taxon_label(tree, top) if not tree.is_leaf(top) else f"leaf {org_of[top]} UniProtKB:{acc_of[top]}"
            sf_all = sorted(set(sf_of.values()), key=lambda s_: int(s_[2:]))
            w(f"    common ancestor of the seeds: {ptn[top]} {where}, {len(under)} leaves")
            w("    subfamilies with at least one leaf below the PAINT node: " + ", ".join(f for f in sf_all if any(sf_of[x] == f for x in below)))
            w("    subfamilies with at least one leaf below the common ancestor of the seeds: " + ", ".join(f for f in sf_all if any(sf_of[x] == f for x in under)))
            w("    subfamilies holding a seed: " + ", ".join(f for f in sf_all if any(sf_of[x] == f for x in seed_leaves)))
            outside = Counter(sf_of[x] for x in leaves if x not in below and sf_of[x] in {sf_of[y] for y in below})
            w("    leaves of those subfamilies that lie OUTSIDE the PAINT node: " + (", ".join(f"{k}={v}" for k, v in sorted(outside.items())) or "none"))
        for k in tree.nodes[an].children:
            if k not in seeded:
                kl = tree.leaves_below(k)
                desc = taxon_label(tree, k) if not tree.is_leaf(k) else f"leaf {org_of[k]} UniProtKB:{acc_of[k]}"
                w(f"    child with no seed below it: {ptn[k]} {desc} leaves={len(kl)}")
    w("")

    # ---------------------------------------------------------------- 4. key residues
    w("## 4. Key residues: anchor UniProt features carried through the alignment")
    emb: dict[str, list[tuple[int, bool]] | None] = {}
    same_as_uniprot: dict[str, bool] = {}
    for an in leaves:
        seq = full.get(acc_of[an], "")
        emb[an] = embed_row(msa[an], seq) if seq else None
        rec = uni.get(acc_of[an])
        same_as_uniprot[an] = bool(rec) and rec["sequence"]["value"] == seq
    w(
        f"leaves whose alignment row embeds in the PANTHER full-length sequence: "
        f"{sum(e is not None for e in emb.values())} of {len(leaves)}; leaves whose PANTHER sequence equals the "
        f"current UniProt sequence: {sum(same_as_uniprot.values())} of {len(leaves)}"
    )
    an_by_acc = {acc_of[an]: an for an in leaves}
    cols: dict[int, list[str]] = defaultdict(list)  # column -> labels
    anchor_cols: dict[str, dict[int, int]] = {}
    for a in ANCHORS:
        an = an_by_acc.get(a)
        rec = uni.get(a)
        if an is None or rec is None or not same_as_uniprot[an] or emb[an] is None:
            w(f"anchor {a}: not usable (not a leaf, no UniProt record, or sequence differs from PANTHER's)")
            continue
        pos_col = {pos: c for c, (pos, sure) in enumerate(emb[an] or []) if pos and sure}
        anchor_cols[a] = {}
        w(
            f"anchor UniProtKB:{a} {rec['uniProtkbId']} sequence version {rec['entryAudit']['sequenceVersion']} "
            f"length {rec['sequence']['length']}; PANTHER sequence identical: True"
        )
        feats = [("ACT_SITE", f) for f in features(rec, "Active site")] + [
            ("BINDING", f) for f in features(rec, "Binding site")
        ]
        for kind, (start, end, label) in feats:
            for pos in range(start, end + 1):
                res = rec["sequence"]["value"][pos - 1]
                c = pos_col.get(pos)
                if c is None:
                    w(f"    {a} {kind} {res}{pos} ({label}): not in an alignment match column")
                    continue
                anchor_cols[a][pos] = c
                cols[c].append(f"{a}:{res}{pos}:{kind}:{label}")
    key_cols = sorted(cols)
    w("")
    w("key columns (alignment column: anchor residue, feature, ligand):")
    for c in key_cols:
        counts = Counter(msa[an][c] for an in leaves)
        w(f"  column {c}: " + "; ".join(cols[c]) + " | all leaves: " + " ".join(f"{k}={v}" for k, v in counts.most_common()))
    primary = ANCHORS[0]
    prim_cols = sorted(anchor_cols.get(primary, {}).values())
    nucleophile_cols = sorted({c for c in key_cols if any(":ACT_SITE:" in s for s in cols[c])})
    w(f"active-site (nucleophile) columns: {nucleophile_cols}")

    def site(an: str, columns: list[int]) -> str:
        return "".join(msa[an][c] for c in columns)

    def own(an: str, columns: list[int]) -> str:
        e = emb[an]
        parts = []
        for c in columns:
            ch = msa[an][c]
            if ch == "-":
                parts.append("-")
            elif e is None:
                parts.append(f"{ch}?")
            else:
                pos, sure = e[c]
                parts.append(f"{ch}{pos}{'' if sure else '?'}")
        return ",".join(parts)

    consensus = "".join(Counter(msa[an][c] for an in leaves).most_common(1)[0][0] for c in key_cols)
    w(f"family consensus over the {len(key_cols)} key columns: {consensus}")
    w("")
    w("### 4a. Every leaf (tree order): key-column string, own numbering, coverage and sequence features")
    w(
        "columns: leaf PTN | organism | accession | gene | subfamily | status | PANTHER length (same as UniProt?) | "
        f"aligned residues in the {len(prim_cols)} key columns of {primary} | key string | own numbering | "
        "signal peptide (UniProt feature) | transmembrane features (UniProt, start-end; predicted for TrEMBL) | "
        "GPI lipidation (UniProt feature) | "
        f"best mean Kyte-Doolittle hydropathy of a {RUN_WINDOW}-residue window in the last {TAIL_WINDOW} residues "
        f"(heuristic) | residues after the last key column | last {TAIL_WINDOW} residues"
    )
    info: dict[str, dict[str, Any]] = {}
    for an in leaves:
        rec = uni.get(acc_of[an])
        seq = full.get(acc_of[an], "")
        s = site(an, key_cols)
        row_len = sum(ch != "-" for ch in msa[an])
        sig = "signal" if rec and features(rec, "Signal") else "no-signal-feature"
        gpi = [f"{lab}@{st}" for st, _e, lab in features(rec, "Lipidation")] if rec else []
        hyd, tail = tail_hydropathy(seq) if seq else (-9.0, "")
        last_key = max((e_[0] for c_, e_ in enumerate(emb[an] or []) if c_ in key_cols and e_[0]), default=0)
        after = len(seq) - last_key if last_key else -1
        frag = bool(rec) and any(f["type"] == "Non-terminal residue" for f in rec.get("features", []))
        tms = [f"{st}-{en}" for st, en, _lab in features(rec, "Transmembrane")] if rec else []
        info[an] = {"site": s, "row_len": row_len, "hyd": hyd, "gpi": gpi, "sig": sig, "tm": tms, "after": after}
        w(
            f"{ptn[an]} | {org_of[an]} | {acc_of[an]} | {gene_name(rec) if rec else '-'} | {sf_of[an]} | "
            f"{status(rec)}{'/fragment' if frag else ''} | {len(seq)} ({'same' if same_as_uniprot[an] else 'DIFFERS'}) | "
            f"row {row_len} | {s} | {own(an, key_cols)} | {sig} | {';'.join(tms) or 'no-TM-feature'} | {';'.join(gpi) or '-'} | {hyd} | {after} | {tail}"
        )
    w("")
    # Catalytic core = nucleophile plus Zn(2+) and Mg(2+) ligands of the first anchor; the
    # Ca(2+) ligands are a separate, lineage-restricted site and are reported apart.
    rec0 = uni.get(primary)
    lig_cols: dict[str, list[int]] = defaultdict(list)
    if rec0 and primary in anchor_cols:
        for st, en, lab in features(rec0, "Binding site"):
            for pos in range(st, en + 1):
                if pos in anchor_cols[primary]:
                    lig_cols[lab].append(anchor_cols[primary][pos])
    core_cols = sorted(set(nucleophile_cols) | {c for lab, cs in lig_cols.items() if not lab.startswith("Ca") for c in cs})
    ca_cols = sorted({c for lab, cs in lig_cols.items() if lab.startswith("Ca") for c in cs})
    anchor_an = an_by_acc[primary]
    core_ref = site(anchor_an, core_cols)
    ca_ref = site(anchor_an, ca_cols)
    w(f"### 4b. Catalytic core: nucleophile + Zn(2+) + Mg(2+) ligand columns of {primary}: {core_cols}")
    w(f"anchor core string {core_ref} ({own(anchor_an, core_cols)}); Ca(2+) columns {ca_cols}, anchor string {ca_ref} ({own(anchor_an, ca_cols)})")
    w(
        "Rule applied to every leaf: a leaf is listed when its core string differs from the anchor's, ignoring the "
        "conservative S/T alternation at the Mg(2+) column that both anchors show (P05187 S, P00634 T). "
        "'substituted' = at least one core column holds a different residue; 'gaps only' = the only differences are "
        "alignment gaps, which a truncated or mis-predicted gene model produces as readily as a real loss."
    )
    st_cols = {i for i, c in enumerate(core_cols) if {s.split(":")[1][0] for s in cols[c] if ":BINDING:Mg" in s} == {"S", "T"}}

    def core_diffs(an: str) -> list[tuple[int, str, str]]:
        s_ = site(an, core_cols)
        return [
            (core_cols[i], core_ref[i], s_[i])
            for i in range(len(core_cols))
            if s_[i] != core_ref[i] and not (i in st_cols and s_[i] in "ST")
        ]

    core_class: dict[str, str] = {}
    for an in leaves:
        d = core_diffs(an)
        core_class[an] = "intact" if not d else "substituted" if any(x[2] != "-" for x in d) else "gaps only"
    for klass in ("substituted", "gaps only"):
        w(f"core {klass}: {sum(v == klass for v in core_class.values())} of {len(leaves)} leaves")
        for an in leaves:
            if core_class[an] != klass:
                continue
            rec = uni.get(acc_of[an])
            d = core_diffs(an)
            w(
                f"  {klass} | {ptn[an]} {org_of[an]} {acc_of[an]} {gene_name(rec) if rec else '-'} {sf_of[an]} "
                f"{status(rec)} | PANTHER length {len(full.get(acc_of[an], ''))} aligned residues {info[an]['row_len']} | "
                f"core {site(an, core_cols)} ({own(an, core_cols)}) | "
                + " ".join(f"col{c}:{a}>{b}" for c, a, b in d)
                + f" | {protein_name(rec) if rec else '-'}"
            )
    w(f"core intact: {sum(v == 'intact' for v in core_class.values())} of {len(leaves)} leaves")
    w("")
    w(f"independent check of the 'substituted' leaves: global pairwise alignment (Biopython, BLOSUM62) of the full PANTHER sequence to {primary}, read at the same anchor positions")
    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score, aligner.extend_gap_score = -10, -0.5
    aligner.end_gap_score = 0
    ref_seq0 = full[primary]
    core_pos = sorted(p_ for p_, c_ in anchor_cols[primary].items() if c_ in core_cols)

    def pairwise_read(seq: str, positions: list[int]) -> str:
        aln = aligner.align(ref_seq0, seq)[0]
        mapping: dict[int, int] = {}
        for (r0, r1), (q0, _q1) in zip(*aln.aligned):
            for k in range(r1 - r0):
                mapping[r0 + k + 1] = q0 + k + 1
        return ",".join(f"{seq[mapping[p_] - 1]}{mapping[p_]}" if p_ in mapping else "-" for p_ in positions)

    for an in leaves:
        if core_class[an] != "substituted":
            continue
        seq = full[acc_of[an]]
        e = emb[an] or []
        pos, _sure = e[nucleophile_cols[0]]
        window = seq[max(0, pos - 6) : pos + 5] if pos else "(nucleophile column is a gap)"
        w(
            f"  {ptn[an]} {org_of[an]} {acc_of[an]}: family alignment {own(an, core_cols)} | pairwise "
            f"{pairwise_read(seq, core_pos)} | 11-residue window centred on the nucleophile-column residue: {window} | "
            f"Asp-Ser dipeptides within 30 residues of that position: "
            + (", ".join(f"DS@{i + 1}" for i in range(max(0, pos - 31), min(len(seq) - 1, pos + 30)) if seq[i : i + 2] == "DS") if pos else "n/a")
            + ("" if not pos or any(seq[i : i + 2] == "DS" for i in range(max(0, pos - 31), min(len(seq) - 1, pos + 30))) else "none")
        )
    w(f"  anchor {primary} window: {ref_seq0[core_pos[1] - 6 : core_pos[1] + 5]}")
    nuc_pos = next(p_ for p_, c_ in anchor_cols[primary].items() if c_ == nucleophile_cols[0])
    fam_non_ser = [x for x in leaves if msa[x][nucleophile_cols[0]] not in "S-"]
    both = [x for x in fam_non_ser if not pairwise_read(full[acc_of[x]], [nuc_pos]).startswith("S")]
    gap_nuc = [x for x in leaves if msa[x][nucleophile_cols[0]] == "-"]
    w(
        "nucleophile criterion (a residue other than Ser at the nucleophile column of the family alignment, and no Ser "
        "at that position in the pairwise alignment either): family alignment "
        + (", ".join(f"{ptn[x]} {org_of[x]} {acc_of[x]} {msa[x][nucleophile_cols[0]]}" for x in fam_non_ser) or "none")
        + "; confirmed by the pairwise alignment: "
        + (", ".join(f"{ptn[x]} {acc_of[x]}" for x in both) or "none")
    )
    w(
        "leaves with a gap at the nucleophile column (not counted as substitutions): "
        + (", ".join(f"{ptn[x]} {org_of[x]} {acc_of[x]} (aligned residues {info[x]['row_len']})" for x in gap_nuc) or "none")
    )
    w("")
    w("### 4c. Per subfamily and per selected clade: nucleophile, core class, Ca(2+)-site strings")
    groups: dict[str, list[str]] = {}
    for sf in sorted(set(sf_of.values()), key=lambda s: int(s[2:])):
        groups[f"subfamily {sf}"] = [x for x in leaves if sf_of[x] == sf]
    for an in tree.nodes:
        if tree.is_leaf(an):
            continue
        node = tree.nodes[an]
        if an in paint_ans or node.parent in (None, tree.root) or (node.event == "SPECIATION" and len(tree.leaves_below(an)) >= 10):
            groups[f"clade {ptn[an]} {taxon_label(tree, an)}"] = tree.leaves_below(an)
    for name, members in groups.items():
        nuc = Counter(site(x, nucleophile_cols) for x in members)
        cls = Counter(core_class[x] for x in members)
        ca = Counter(site(x, ca_cols) for x in members)
        w(
            f"{name}: leaves {len(members)}; nucleophile " + ", ".join(f"{k}={v}" for k, v in nuc.most_common())
            + "; core " + ", ".join(f"{k}={v}" for k, v in cls.most_common())
            + f"; Ca site = anchor's {ca_ref} in {ca[ca_ref]}; Ca strings " + ", ".join(f"{k}={v}" for k, v in ca.most_common(6))
        )
    w("")
    # ligand groups of the primary anchor
    if lig_cols:
        w(f"### 4d. Ligand groups of {primary}: residues per subfamily at each group's columns")
        for lab, lcols in lig_cols.items():
            lcols = sorted(set(lcols))
            w(f"ligand {lab}: columns {lcols}; anchor string {site(anchor_an, lcols)}")
            for sf in sorted(set(sf_of.values()), key=lambda s: int(s[2:])):
                c = Counter(site(x, lcols) for x in leaves if sf_of[x] == sf)
                w(f"    {sf}: " + ", ".join(f"{k}={v}" for k, v in c.most_common()))
    w("")

    # ---------------------------------------------------------------- 5. C-terminus
    w("## 5. C-terminal membrane-anchor indicators per subfamily and clade (UniProt features; heuristic)")
    w(
        f"A leaf is counted 'hydrophobic C-terminal end' when some {RUN_WINDOW}-residue window in its last {TAIL_WINDOW} "
        f"residues has mean Kyte-Doolittle hydropathy >= {KD_MIN}. This is a crude indicator of a C-terminal GPI signal "
        "peptide or membrane segment, computed on PANTHER's sequence: it is not a GPI predictor, a truncated gene model "
        "scores as absent, and a secreted enzyme with a hydrophobic C-terminus scores as present."
    )
    known = [x for x in leaves if info[x]["gpi"]]
    w(
        f"calibration: of the {len(known)} leaves with a UniProt GPI-anchor lipidation feature, "
        f"{sum(info[x]['hyd'] >= KD_MIN for x in known)} score as hydrophobic C-terminal end; "
        "the periplasmic/vacuolar anchors score "
        + ", ".join(f"{a} {info[an_by_acc[a]]['hyd']}" for a in ANCHORS[1:] if a in an_by_acc)
    )
    offsets = []
    for x in known:
        rec = uni[acc_of[x]]
        site_pos = features(rec, "Lipidation")[0][0]
        last_key = len(full[acc_of[x]]) - info[x]["after"]
        offsets.append(f"{acc_of[x]} {site_pos - last_key}/{info[x]['after']}")
    w(
        "for those leaves, residues from the last key column to the annotated GPI attachment residue / to the end of "
        "the precursor: " + ", ".join(offsets)
    )
    for name, members in groups.items():
        hyd_n = sum(info[x]["hyd"] >= KD_MIN for x in members)
        gpi = sum(bool(info[x]["gpi"]) for x in members)
        sig = sum(info[x]["sig"] == "signal" for x in members)
        ntm = sum(any(int(t.split("-")[0]) <= 60 for t in info[x]["tm"]) for x in members)
        afters = sorted(info[x]["after"] for x in members if info[x]["after"] >= 0)
        med = afters[len(afters) // 2] if afters else "-"
        w(
            f"{name}: leaves {len(members)}; hydrophobic C-terminal end {hyd_n}; UniProt GPI lipidation feature {gpi}; "
            f"UniProt signal feature {sig}; UniProt transmembrane feature starting in the first 60 residues {ntm}; "
            f"median residues after the last key column {med}"
        )
    w("")
    for an, r in paint_ans.items():
        if r["go_id"] != "GO:0005886":
            continue
        lacking = [x for x in tree.leaves_below(an) if info[x]["hyd"] < KD_MIN]
        w(f"leaves below {r['node']} ({r['go_id']}) without a hydrophobic C-terminal end by this heuristic: {len(lacking)} of {len(tree.leaves_below(an))}")
        for x in lacking:
            rec = uni.get(acc_of[x])
            seq = full.get(acc_of[x], "")
            w(
                f"  {ptn[x]} {org_of[x]} {acc_of[x]} {gene_name(rec) if rec else '-'} {sf_of[x]} {status(rec)} "
                f"length {len(seq)} aligned {info[x]['row_len']} hydropathy {info[x]['hyd']} residues after last key column "
                f"{info[x]['after']} last-{TAIL_WINDOW} {seq[-TAIL_WINDOW:]}"
            )
        w(f"maximal clades (two or more leaves) below {r['node']} in which no leaf has a hydrophobic C-terminal end:")

        def bare(node_an: str) -> bool:
            return all(info[x]["hyd"] < KD_MIN for x in tree.leaves_below(node_an))

        stack = [an]
        while stack:
            cur = stack.pop()
            if tree.is_leaf(cur):
                continue
            if bare(cur):
                members = tree.leaves_below(cur)
                w(
                    f"  {ptn[cur]} {taxon_label(tree, cur)}: {len(members)} leaves ("
                    + ", ".join(f"{org_of[x]} {acc_of[x]} {gene_name(uni.get(acc_of[x])) if uni.get(acc_of[x]) else '-'} after={info[x]['after']}" for x in members)
                    + ")"
                )
                continue
            stack.extend(reversed(tree.nodes[cur].children))
    w("")

    # ---------------------------------------------------------------- 6. reviewed non-leaf members
    w("## 6. Reviewed family members in the entries file that are not tree leaves (pairwise to the first anchor)")
    with (HERE / f"{FAMILY}-entries.csv").open() as fh:
        entries = list(csv.DictReader(fh))
    non_leaf = [m["id"] for m in entries if m["id"] not in an_by_acc]
    w(f"entries: {len(entries)}; tree leaves among them: {len(entries) - len(non_leaf)}; not leaves: {len(non_leaf)}")
    w(f"additional comparators named in EXTRA_MEMBERS (neither leaves nor in the entries file): {', '.join(EXTRA_MEMBERS)}")
    non_leaf += [a for a in EXTRA_MEMBERS if a not in an_by_acc and a not in non_leaf]
    extra = fetch_uniprot(non_leaf, "uniprot-members")
    if rec0 and primary in anchor_cols:
        ref_seq = rec0["sequence"]["value"]
        ref_positions = sorted(anchor_cols[primary])
        w(f"positions of {primary} read: " + ",".join(f"{ref_seq[p - 1]}{p}" for p in ref_positions))
        for acc in non_leaf:
            rec = extra.get(acc)
            if rec is None:
                w(f"member {acc}: no current UniProt record")
                continue
            seq = rec["sequence"]["value"]
            aln = aligner.align(ref_seq, seq)[0]
            mapping: dict[int, int] = {}
            for (r0, r1), (q0, _q1) in zip(*aln.aligned):
                for k in range(r1 - r0):
                    mapping[r0 + k + 1] = q0 + k + 1
            own_str = ",".join(f"{seq[mapping[p] - 1]}{mapping[p]}" if p in mapping else "-" for p in ref_positions)
            last = max((mapping[p] for p in ref_positions if p in mapping), default=0)
            hyd, tail = tail_hydropathy(seq)
            gpi = [f"{lab}@{st}" for st, _e, lab in features(rec, "Lipidation")]
            w(
                f"member {acc} {rec['uniProtkbId']} '{protein_name(rec)}' {rec['organism']['scientificName'].split(' (')[0]} "
                f"{status(rec)} sequence version {rec['entryAudit']['sequenceVersion']} length {len(seq)}: {own_str} | "
                f"residues after the last key position {len(seq) - last if last else '-'} | tail hydropathy {hyd} | "
                f"GPI feature {';'.join(gpi) or '-'} | last {TAIL_WINDOW} {tail}"
            )
    w("")

    # ---------------------------------------------------------------- 7. GO
    w("## 7. Experimental GO annotations of the tree leaves (QuickGO)")
    go_rows = fetch_quickgo(accs)
    codes = Counter(row["goEvidence"] for row in go_rows)
    exp = [row for row in go_rows if row["goEvidence"] in EXPERIMENTAL]
    w(
        f"QuickGO rows for {len(accs)} leaf accessions: {len(go_rows)} "
        f"({', '.join(f'{k}={v}' for k, v in codes.most_common())}); experimental rows kept "
        f"({','.join(sorted(EXPERIMENTAL))}): {len(exp)}"
    )
    control = [row for row in exp if row["geneProductId"].endswith(primary)]
    if not control:
        raise SystemExit(f"positive control failed: QuickGO returned no experimental row for {primary}")
    c0 = sorted(control, key=lambda r: (r["goId"], r["reference"]))[0]
    w(
        f"positive control: the query returns {len(control)} experimental rows for the anchor {primary}, e.g. "
        f"{c0['goId']} {c0.get('goName')} {c0['goEvidence']} {c0['reference']} (so an empty result below is a real absence in QuickGO)"
    )
    by_acc: dict[str, dict[tuple[str, str, bool], set[str]]] = defaultdict(lambda: defaultdict(set))
    for row in exp:
        acc = row["geneProductId"].split(":")[1].split("-")[0]
        neg = "NOT" in row["qualifier"]
        by_acc[acc][(row["goId"], row.get("goName") or "", neg)].add(f"{row['goEvidence']}:{row['reference']}")
    w(f"leaves with at least one experimental annotation: {len(by_acc)} of {len(accs)}")
    w("")
    w("### 7a. PAINT terms: experimental annotation to exactly that term, below and outside each node")
    for r in paint:
        an = tree.an_of.get(r["node"])
        if an is None:
            continue
        below = set(tree.leaves_below(an))
        hits, outside = [], []
        for x in leaves:
            for (go, _name, neg), refs in by_acc.get(acc_of[x], {}).items():
                if go != r["go_id"]:
                    continue
                item = f"{acc_of[x]}({org_of[x]} {sf_of[x]}{' NOT' if neg else ''}; {'; '.join(sorted(refs))})"
                (hits if x in below else outside).append(item)
        w(f"{r['evidence']} {r['node']} {r['go_id']}: PAINT seeds {len(r['seeds'].split('|'))}; leaves below with experimental rows: {len(hits)}")
        for h in hits:
            w(f"  below: {h}")
        w(f"  outside the node with experimental {r['go_id']}: {'; '.join(outside) or 'none'}")
    w("")
    w("### 7b. Every experimental annotation of a tree leaf (GO:0005515 protein binding counted only)")
    for x in leaves:
        acc = acc_of[x]
        if acc not in by_acc:
            continue
        rec = uni.get(acc)
        w(f"leaf {ptn[x]} {org_of[x]} UniProtKB:{acc} {gene_name(rec) if rec else '-'} {sf_of[x]}")
        for (go, name, neg), refs in sorted(by_acc[acc].items()):
            if go == "GO:0005515":
                w(f"  {acc} GO:0005515 protein binding: {len(refs)} rows")
                continue
            w(f"  {acc} {'NOT ' if neg else ''}{go} {name}: {'; '.join(sorted(refs))}")
    w("")
    w("### 7c. Cellular-component terms with experimental evidence, per term (leaf count and leaves)")
    cc_rows = [row for row in exp if row.get("goAspect") == "cellular_component"]
    cc: dict[tuple[str, str], set[str]] = defaultdict(set)
    for row in cc_rows:
        acc = row["geneProductId"].split(":")[1].split("-")[0]
        an = an_by_acc.get(acc)
        if an:
            cc[(row["goId"], row.get("goName") or "")].add(f"{acc}({org_of[an]} {sf_of[an]})")
    for (go, name), members in sorted(cc.items(), key=lambda kv: -len(kv[1])):
        w(f"  {go} {name}: {len(members)}: {' '.join(sorted(members))}")

    (HERE / f"{FAMILY}-family-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-family-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
