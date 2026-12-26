"""Tree, alignment and experimental-annotation check for the PANTHER family of this folder.

Run from the repository root (after ``just fetch-panther-release``, once per machine):

    uv run python interpro/panther/PTHR20852/family_analysis.py

Nothing about the result is hard-coded. Inputs:

* the family tree, family alignment and full-length leaf sequences of the PANTHER release
  the repository is pinned to, read from the release database that
  ``just fetch-panther-release`` builds (``.cache/panther_release/``, git-ignored). The
  live PANTHER ``supportedgenomes`` service is asked only which release it serves, and
  the answer is printed; no tree or alignment is taken from the live service;
* the PAINT rows in ``<FAMILY>-paint.tsv``;
* the reference residues: every UniProt ``Binding site`` feature of ``REFERENCE`` (fetched
  from the UniProt REST service). The "site" used to classify leaves is the set of
  single-position features (in human GLUL the six metal ligands and three arginines);
  the first and last residue of every range feature are projected and printed as well,
  but are not part of the site, because a range also covers main-chain contacts;
* for leaves with two or more substituted site positions, an independent pairwise
  alignment (Biopython, BLOSUM62, local) of the leaf's full-length sequence against the
  reference, so that a call does not rest on the family alignment alone;
* the current UniProt entry of every leaf whose site pattern deviates from the reference
  (reviewed or not, protein existence, length, whether PANTHER's sequence is still the
  current one);
* GO annotations of all tree leaves from QuickGO, queried by gene product and filtered on
  the evidence code, with a positive control printed.

Positions are given in each protein's own numbering by laying the alignment row back on
the full-length PANTHER sequence (``embed_row``); a residue whose position is not forced
is printed with ``?``.

Output: ``<FAMILY>-analysis.txt`` beside this script (committed). Raw payloads are kept
only under the git-ignored ``.cache/``.
"""

from __future__ import annotations

import csv
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_families import PANTHER_RELEASE
from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_analysis" / FAMILY
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb/supportedgenomes"
#: Sequence whose UniProt binding-site features define the columns to check.
REFERENCE = "P15104"
#: Organisms whose leaves are all listed in section 5 (representative species).
REPRESENTATIVE = [
    "HUMAN",
    "MOUSE",
    "DANRE",
    "DROME",
    "CAEEL",
    "YEAST",
    "SCHPO",
    "ARATH",
    "ORYSJ",
    "CHLRE",
    "BRADU",
    "RHOBA",
    "STRCO",
    "COXBU",
]
#: Ligand-name prefix (UniProt) that marks a metal-ligand position of the reference.
METAL_PREFIX = "Mn"
#: A leaf is a pruning candidate when at least this many metal-ligand positions are lost.
MIN_METAL_LOST = 2
ENSEMBL = "https://rest.ensembl.org/lookup/id"
#: A distant, experimentally characterised member used as a control for the pairwise check.
CONTROL = "P32288"
EXPERIMENTAL = {
    "EXP",
    "IDA",
    "IMP",
    "IGI",
    "IPI",
    "IEP",
    "HDA",
    "HMP",
    "HGI",
    "HEP",
    "HTP",
}


def get_json(
    url: str, name: str, params: dict | None = None, ok_missing: bool = False
) -> dict:
    """GET a JSON payload, cached under ``.cache/`` (delete the cache to refresh)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text())
    for attempt in range(4):
        try:
            r = requests.get(
                url, params=params, timeout=180, headers={"Accept": "application/json"}
            )
            if ok_missing and r.status_code in (400, 404):
                path.write_text("{}")
                return {}
            r.raise_for_status()
            data = r.json()
            path.write_text(json.dumps(data))
            return data
        except (requests.RequestException, ValueError) as e:
            print(f"{name}: {e}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"could not fetch {name}")


def main() -> None:
    """Write the analysis report for FAMILY."""
    out: list[str] = []
    w = out.append
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the release database")
    msa = release.alignment(FAMILY)
    seqs = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    full = {an: seqs.get(tree.nodes[an].long_id, "") for an in leaves}
    acc = {an: tree.leaf(an).accession for an in leaves}
    org = {an: tree.leaf(an).organism for an in leaves}
    an_of_acc = {a: an for an, a in acc.items()}
    ptn = tree.ptn_of
    sf = {an: tree.subfamily_of.get(an, "") for an in leaves}

    def mrca(ans: list[str]) -> str:
        node = ans[0]
        for x in ans[1:]:
            node = tree.mrca(node, x)
        return node

    def describe(an: str) -> str:
        n = tree.nodes[an]
        if tree.is_leaf(an):
            return f"{ptn[an]} leaf {org[an]} UniProtKB:{acc[an]} {sf[an]}"
        below = tree.leaves_below(an)
        if n.event == "SPECIATION":
            where = n.taxon
        else:
            after, before = tree.taxon_bounds(an)
            where = f"after {after or '?'}, before {'/'.join(before)}"
        return (
            f"{ptn[an]} {n.event} {where}; {len(below)} leaves in "
            f"{len({org[x] for x in below})} species"
        )

    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(
        f"Repository pinned to PANTHER {PANTHER_RELEASE}. Tree, alignment and sequences are read from "
        f"the pinned release database: {manifest.get('source')} (Last-Modified "
        f"{manifest.get('source_last_modified')}); sequences {manifest.get('sequence_source')}."
    )
    live = get_json(PANTHER_API, "supportedgenomes.json", ok_missing=True)
    served = (
        (live.get("search") or {}).get("product", {}).get("version", "not reported")
    )
    w(
        f"Live PANTHER API serves release: {served} (reported only; not used for any result below)."
    )
    w("")

    # ---- 1. tree ------------------------------------------------------------------
    w("## 1. Tree")
    internal = [an for an in tree.nodes if not tree.is_leaf(an)]
    w(
        f"leaves {len(leaves)} in {len(set(org.values()))} species; internal nodes {len(internal)}; "
        f"events {dict(Counter(tree.nodes[a].event for a in internal))}; "
        f"alignment rows for leaves {sum(a in msa for a in leaves)}; "
        f"alignment columns {len(msa[leaves[0]])}"
    )
    w(f"root: {describe(tree.root)}")

    def outline(an: str, depth: int, max_depth: int) -> None:
        w("  " * depth + describe(an) + f" [branch {tree.nodes[an].branch_length}]")
        if depth < max_depth:
            for c in tree.nodes[an].children:
                if not tree.is_leaf(c) or len(tree.leaves_below(an)) <= 4 or depth < 2:
                    outline(c, depth + 1, max_depth)

    w(
        "Outline (to depth 4; leaves shown only near the root or in clades of at most 4 leaves):"
    )
    outline(tree.root, 0, 4)
    w("")
    w("Horizontal-transfer and duplication nodes with at least 5 leaves:")
    for an in internal:
        n = tree.nodes[an]
        if (
            n.event in ("HORIZONTAL_TRANSFER", "DUPLICATION")
            and len(tree.leaves_below(an)) >= 5
        ):
            w(
                f"  {describe(an)}; children: "
                + " | ".join(describe(c) for c in n.children)
            )
    w("")
    w(
        "Subfamilies (leaves; most recent common ancestor of the subfamily's leaves; whether that "
        "clade holds only this subfamily; species with most leaves):"
    )
    by_sf: dict[str, list[str]] = defaultdict(list)
    for an in leaves:
        by_sf[sf[an]].append(an)
    sf_root: dict[str, str] = {}
    for s, members in sorted(by_sf.items(), key=lambda kv: -len(kv[1])):
        top = mrca(members)
        sf_root[s] = top
        inside = tree.leaves_below(top)
        orgs = Counter(org[x] for x in members)
        w(
            f"  {s}: {len(members)} leaves; MRCA {describe(top)}; clade is exactly the subfamily: "
            f"{len(inside) == len(members)}; "
            + " ".join(f"{o}={c}" for o, c in orgs.most_common())
        )

    w(
        "Subfamilies with every leaf below the MRCA of another subfamily that is not a clade:"
    )
    for s_big, top in sf_root.items():
        if len(tree.leaves_below(top)) == len(by_sf[s_big]):
            continue
        nested = sorted(
            s2
            for s2, m2 in by_sf.items()
            if s2 != s_big and all(tree.is_ancestor(top, x) for x in m2)
        )
        w(
            f"  below the MRCA of {s_big} ({ptn[top]}): {len(nested)} other subfamilies: {', '.join(nested)}"
        )

    # ---- 2. PAINT rows ----------------------------------------------------------------
    w("")
    w("## 2. PAINT rows mapped on the tree")
    paint_rows = []
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) >= 7 and row[1].startswith("PTN"):
                paint_rows.append(row)
    seed_leaves: dict[str, set[str]] = defaultdict(set)
    for row in paint_rows:
        node, term, aspect, ev, neg, seeds = row[1:7]
        an = tree.an_of.get(node)
        if an is None:
            w(f"{ev} {node} {term}: NODE NOT IN TREE")
            continue
        w(f"{ev} {node} {term} ({aspect}) negated={neg} date={row[-1]}: {describe(an)}")
        per_child: Counter = Counter()
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                hits = [
                    an_of_acc[a]
                    for a in release.alias_accessions(seed)
                    if a in an_of_acc
                ]
                leaf = hits[0] if len(hits) == 1 else None
            if leaf is None:
                w(f"    seed {seed}: not resolved to a tree leaf")
                continue
            seed_leaves[term].add(leaf)
            child = next(
                c for c in tree.nodes[an].children if tree.is_ancestor(c, leaf)
            )
            per_child[child] += 1
            w(f"    seed {seed}: {describe(leaf)}")
        for c in tree.nodes[an].children:
            w(f"    child {describe(c)}: {per_child[c]} seeds")
        seed_sfs = Counter(sf[x] for x in seed_leaves[term])
        w(
            "    seeds per subfamily: "
            + ", ".join(f"{k}={v}" for k, v in sorted(seed_sfs.items()))
        )
        w(
            "    subfamilies with no seed for this term: "
            + ", ".join(sorted(s for s in by_sf if s not in seed_sfs))
        )

    # ---- 3. reference sites through the alignment -----------------------------------
    w("")
    w("## 3. Reference binding sites projected through the family alignment")
    ref_entry = get_json(f"{UNIPROT}/{REFERENCE}.json", f"uniprot-{REFERENCE}.json")
    ref_seq = ref_entry["sequence"]["value"]
    ref_an = an_of_acc[REFERENCE]
    w(
        f"reference UniProtKB:{REFERENCE} ({org[ref_an]}), UniProt sequence version "
        f"{ref_entry['entryAudit']['sequenceVersion']}, length {len(ref_seq)}; PANTHER full-length "
        f"sequence identical to current UniProt: {full[ref_an] == ref_seq}"
    )
    site_roles: dict[int, set[str]] = defaultdict(set)
    single: set[int] = set()
    metal: set[int] = set()
    for f in ref_entry.get("features", []):
        if f["type"] == "Binding site":
            s, e = f["location"]["start"]["value"], f["location"]["end"]["value"]
            lig = f.get("ligand", {}).get("name", "?")
            if s == e:
                single.add(s)
                if lig.startswith(METAL_PREFIX):
                    metal.add(s)
            for p in {s, e}:
                site_roles[p].add(lig)
    embedding = embed_row(msa[ref_an], full[ref_an])
    if embedding is None:
        raise SystemExit("reference row cannot be laid on its sequence")
    sites = []
    for p in sorted(site_roles):
        col = column_of_position(embedding, p)
        if col is None:
            w(
                f"  reference {ref_seq[p - 1]}{p} ({', '.join(sorted(site_roles[p]))}): not in an alignment column"
            )
            continue
        sites.append((p, col))
        cnt = Counter(msa[a][col].upper() for a in leaves)
        w(
            f"  reference {ref_seq[p - 1]}{p} ({', '.join(sorted(site_roles[p]))}): column {col + 1}; "
            "over all leaves: " + " ".join(f"{k}={v}" for k, v in cnt.most_common())
        )
    strict = [(p, col) for p, col in sites if p in single]
    ref_pattern = "".join(ref_seq[p - 1] for p, _ in strict)
    w(
        "site = the single-position Binding site features of the reference: "
        f"{' '.join(f'{ref_seq[p - 1]}{p}' for p, _ in strict)} (pattern {ref_pattern})"
    )
    w(
        "range end-points printed above but not part of the site: "
        + (
            " ".join(f"{ref_seq[p - 1]}{p}" for p, c in sites if (p, c) not in strict)
            or "none"
        )
    )

    def pattern(an: str) -> str:
        return "".join(
            msa[an][col].upper() if msa[an][col].isalpha() else "-" for _, col in strict
        )

    def own(an: str, col: int) -> str:
        emb = embed_row(msa[an], full[an]) if full[an] else None
        ch = msa[an][col]
        if not ch.isalpha():
            return "-"
        if emb is None:
            return f"{ch.upper()}?"
        pos, certain = emb[col]
        return f"{ch.upper()}{pos}{'' if certain else '?'}"

    pat = {an: pattern(an) for an in leaves}

    def state(an: str) -> str:
        """INTACT, GAPPED (only gaps differ) or SUBSTITUTED (a residue differs)."""
        p = pat[an]
        if p == ref_pattern:
            return "INTACT"
        if all(a == b or a == "-" for a, b in zip(p, ref_pattern)):
            return "GAPPED"
        return "SUBSTITUTED"

    st = {an: state(an) for an in leaves}
    w(
        f"leaf states over the site: {dict(Counter(st.values()))} "
        "(INTACT = every site position as in the reference; GAPPED = the only differences are "
        "alignment gaps; SUBSTITUTED = at least one aligned residue differs)"
    )
    w("per subfamily (leaves: INTACT / GAPPED / SUBSTITUTED):")
    for s, members in sorted(by_sf.items(), key=lambda kv: -len(kv[1])):
        c = Counter(st[x] for x in members)
        w(f"  {s}: {len(members)}: {c['INTACT']} / {c['GAPPED']} / {c['SUBSTITUTED']}")
    w(
        "per child of the root and of the eukaryotic node (leaves: INTACT / GAPPED / SUBSTITUTED):"
    )
    for top in tree.nodes[tree.root].children:
        for an in [top, *tree.nodes[top].children]:
            c = Counter(st[x] for x in tree.leaves_below(an))
            w(f"  {describe(an)}: {c['INTACT']} / {c['GAPPED']} / {c['SUBSTITUTED']}")

    def uniprot_status(a: str) -> str:
        e = get_json(f"{UNIPROT}/{a}.json", f"uniprot-{a}.json", ok_missing=True)
        if "sequence" not in e:
            return f"no current UniProt sequence ({e.get('entryType', 'not found')})"
        an = an_of_acc[a]
        name = (
            e.get("proteinDescription", {}).get("recommendedName")
            or (e.get("proteinDescription", {}).get("submissionNames") or [{}])[0]
        )
        gene = ((e.get("genes") or [{}])[0].get("geneName") or {}).get("value", "-")
        return (
            f"gene {gene}; {'reviewed' if 'Swiss-Prot' in e['entryType'] else 'unreviewed'}; "
            f"{e.get('proteinExistence')}; name '{name.get('fullName', {}).get('value', '-')}'; "
            f"UniProt length {e['sequence']['length']}; PANTHER sequence is the current UniProt "
            f"sequence: {e['sequence']['value'] == full[an]}"
        )

    def n_sub(an: str) -> int:
        return sum(a != b and a != "-" for a, b in zip(pat[an], ref_pattern))

    aligner = PairwiseAligner(
        mode="local",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-11,
        extend_gap_score=-1,
    )

    def pairwise_site(an: str) -> str:
        """Site residues of a leaf read from its own pairwise alignment with the reference."""
        aln = aligner.align(ref_seq, full[an])[0]
        to_leaf: dict[int, int] = {}
        for (r0, r1), (q0, _q1) in zip(*aln.aligned):
            for k in range(r1 - r0):
                to_leaf[r0 + k] = q0 + k
        return " ".join(
            f"{full[an][to_leaf[p - 1]]}{to_leaf[p - 1] + 1}"
            if p - 1 in to_leaf
            else "-"
            for p, _ in strict
        )

    for label in ("SUBSTITUTED", "GAPPED"):
        w("")
        w(
            f"{label} leaves (site residues in own numbering, from the family alignment; number of "
            "substituted site positions; residues in alignment / PANTHER full length; branch length "
            "to parent; current UniProt entry):"
        )
        for an in sorted(
            (x for x in leaves if st[x] == label), key=lambda x: -n_sub(x)
        ):
            res = " ".join(own(an, col) for _, col in strict)
            w(
                f"  {ptn[an]} {org[an]} UniProtKB:{acc[an]} {sf[an]} pattern {pat[an]} [{res}] "
                f"substituted {n_sub(an)} aligned {sum(c.isalpha() for c in msa[an])}/{len(full[an])} "
                f"branch {tree.nodes[an].branch_length}; {uniprot_status(acc[an])}"
            )
    w("")
    w(
        "Independent check of leaves with two or more substituted site positions: site residues read "
        "from a pairwise local alignment (BLOSUM62) of the leaf's PANTHER full-length sequence with the "
        "reference, and whether they agree with the family alignment:"
    )
    w(f"  control, reference against itself: {pairwise_site(ref_an)}")
    ctrl = an_of_acc.get(CONTROL)
    if ctrl:
        w(
            f"  control, {org[ctrl]} UniProtKB:{CONTROL} (family alignment "
            f"{' '.join(own(ctrl, col) for _, col in strict)}): {pairwise_site(ctrl)}"
        )
    for an in leaves:
        if st[an] == "SUBSTITUTED" and n_sub(an) >= 2:
            fam = " ".join(own(an, col) for _, col in strict)
            pw = pairwise_site(an)
            w(
                f"  {ptn[an]} {org[an]} UniProtKB:{acc[an]}: pairwise [{pw}] family alignment [{fam}] "
                f"agree: {pw == fam.replace('?', '')}"
            )

    # ---- pruning candidates ----------------------------------------------------------
    def internal(an: str, col: int) -> bool:
        """True when the row has aligned residues on both sides of a gap at ``col``."""
        row = msa[an]
        return (
            (not row[col].isalpha())
            and any(c.isalpha() for c in row[:col])
            and any(c.isalpha() for c in row[col + 1 :])
        )

    def lost(an: str, positions: set[int]) -> list[str]:
        """Reference positions substituted or internally deleted in a leaf."""
        out_: list[str] = []
        for p, col in strict:
            if p not in positions:
                continue
            ch = msa[an][col]
            if ch.isalpha() and ch.upper() != ref_seq[p - 1]:
                out_.append(f"{ref_seq[p - 1]}{p}>{ch.upper()}")
            elif internal(an, col):
                out_.append(f"{ref_seq[p - 1]}{p}>del")
        return out_

    def current(an: str) -> bool:
        e = get_json(
            f"{UNIPROT}/{acc[an]}.json", f"uniprot-{acc[an]}.json", ok_missing=True
        )
        return e.get("sequence", {}).get("value") == full[an]

    def entry_type(an: str) -> str:
        """UniProt entry type as served (``Inactive`` for a deleted entry)."""
        e = get_json(
            f"{UNIPROT}/{acc[an]}.json", f"uniprot-{acc[an]}.json", ok_missing=True
        )
        return e.get("entryType", "not found")

    def pairwise_agrees(an: str) -> bool:
        fam = " ".join(own(an, col) for _, col in strict).replace("?", "")
        return pairwise_site(an) == fam

    site_positions = {p for p, _ in strict}
    w("")
    w(
        f"metal-ligand positions of the reference (single-position features whose ligand name starts "
        f"with '{METAL_PREFIX}'): {' '.join(f'{ref_seq[p - 1]}{p}' for p in sorted(metal))}"
    )
    w(
        f"Pruning-candidate rule: a leaf is a candidate when (1) at least {MIN_METAL_LOST} metal-ligand "
        "positions are lost, counting a substitution or an internal deletion (a gap with aligned residues "
        "of the same row on both sides) and not a terminal truncation; (2) its PANTHER sequence is the "
        "current UniProt sequence; (3) the pairwise alignment gives the same site residues as the family "
        "alignment. Every leaf with any lost site position is listed with the outcome:"
    )
    candidates: list[str] = []
    for an in leaves:
        all_lost = lost(an, site_positions)
        if not all_lost:
            continue
        m_lost = lost(an, metal)
        c1, c2, c3 = len(m_lost) >= MIN_METAL_LOST, current(an), pairwise_agrees(an)
        verdict = "CANDIDATE" if c1 and c2 and c3 else "not a candidate"
        if verdict == "CANDIDATE":
            candidates.append(an)
        w(
            f"  {ptn[an]} {org[an]} UniProtKB:{acc[an]} {sf[an]}: lost {' '.join(all_lost)}; metal ligands "
            f"lost {len(m_lost)}; UniProt entry type {entry_type(an)}; current UniProt sequence {c2}; "
            f"pairwise agrees {c3}: {verdict}"
        )
    w(
        f"candidates: {len(candidates)}: "
        + ", ".join(f"{org[x]} {acc[x]}" for x in candidates)
    )
    w("")
    w(
        "Proposed-action target nodes: the largest clade around each candidate in which every leaf is a "
        "candidate (node, event, taxon, leaves; then its leaves, its parent and its sister clades):"
    )
    seen: set[str] = set()
    cand = set(candidates)
    for an in candidates:
        if an in seen:
            continue
        top = an
        while (parent := tree.nodes[top].parent) is not None and all(
            x in cand for x in tree.leaves_below(parent)
        ):
            top = parent
        below = tree.leaves_below(top)
        seen.update(below)
        par = tree.nodes[top].parent
        w(
            f"  target {describe(top)} [branch {tree.nodes[top].branch_length}]: leaves "
            + ", ".join(f"{org[x]} UniProtKB:{acc[x]}" for x in below)
        )
        for x in below:
            e = get_json(
                f"{UNIPROT}/{acc[x]}.json", f"uniprot-{acc[x]}.json", ok_missing=True
            )
            doms = [
                f"{f.get('description')} {f['location']['start']['value']}-{f['location']['end']['value']}"
                for f in e.get("features", [])
                if f["type"] == "Domain"
            ]
            w(
                f"    UniProt Domain features of UniProtKB:{acc[x]} (length {len(full[x])}): "
                + ("; ".join(doms) or "none")
            )
        if par:
            w(f"    parent {describe(par)}")
            for sib in tree.nodes[par].children:
                if sib != top:
                    states = Counter(st[x] for x in tree.leaves_below(sib))
                    w(
                        f"    sister {describe(sib)} [branch {tree.nodes[sib].branch_length}]: "
                        f"site states {dict(states)}"
                    )
    w("")
    w(
        "Ensembl gene models of candidate leaves and of their sister-clade leaves, where the tree gives an "
        "Ensembl gene id (chromosome:start-end, strand, biotype, exons of the canonical transcript):"
    )
    shown: set[str] = set()
    for an in candidates:
        par = tree.nodes[an].parent
        grand = tree.nodes[par].parent if par else None
        for x in tree.leaves_below(grand or par or an):
            lid = tree.leaf(x)
            if x in shown or lid.db != "Ensembl":
                continue
            shown.add(x)
            gid = lid.gene_id.split(".")[0]
            g = get_json(
                f"{ENSEMBL}/{gid}",
                f"ensembl-{gid}.json",
                {"expand": 1},
                ok_missing=True,
            )
            if not g:
                w(f"  {org[x]} UniProtKB:{acc[x]} {gid}: not found in current Ensembl")
                continue
            canon = g.get("canonical_transcript", "").split(".")[0]
            exons = next(
                (
                    len(t.get("Exon", []))
                    for t in g.get("Transcript", [])
                    if t["id"] == canon
                ),
                "?",
            )
            w(
                f"  {org[x]} UniProtKB:{acc[x]} {gid} ({st[x]}{', CANDIDATE' if x in cand else ''}): "
                f"{g.get('seq_region_name')}:{g.get('start')}-{g.get('end')} strand {g.get('strand')}; "
                f"{g.get('biotype')}; assembly {g.get('assembly_name')}; span {g.get('end') - g.get('start') + 1} bp; "
                f"exons {exons}"
            )
    w("")

    # ---- 4. annotations ---------------------------------------------------------------
    w("")
    w("## 4. Experimental GO annotations of tree leaves (QuickGO, by gene product)")
    accs = sorted(a for a in acc.values() if a)
    rows: list[dict] = []
    for k in range(0, len(accs), 40):
        page = 1
        while True:
            data = get_json(
                QUICKGO,
                f"quickgo-{k}-{page}.json",
                {
                    "geneProductId": ",".join(accs[k : k + 40]),
                    "limit": 200,
                    "page": page,
                },
            )
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    exp = [r for r in rows if r["goEvidence"] in EXPERIMENTAL]
    iba = [r for r in rows if r["goEvidence"] == "IBA"]
    w(
        f"rows returned for {len(accs)} leaf accessions: {len(rows)} (all evidence codes); "
        f"experimental: {len(exp)}; IBA: {len(iba)}"
    )
    w(
        f"positive control: experimental rows on the reference UniProtKB:{REFERENCE}: "
        f"{sum(r['geneProductId'].endswith(REFERENCE) for r in exp)}; rows for the PAINT terms on it: "
        + ", ".join(
            f"{t}={sum(r['geneProductId'].endswith(REFERENCE) and r['goId'] == t for r in rows)}"
            for t in dict.fromkeys(r[2] for r in paint_rows)
        )
    )

    def a_of(r: dict) -> str:
        return r["geneProductId"].split(":")[1].split("-")[0]

    w(
        "Experimental rows, one line per leaf, term, evidence and reference "
        "(aspect term qualifier evidence reference | leaf | subfamily | site state):"
    )
    seen_rows = set()
    for r in sorted(
        exp, key=lambda r: (r["goAspect"], r["goId"], a_of(r), r["reference"])
    ):
        key = (a_of(r), r["goId"], r["goEvidence"], r["reference"], r["qualifier"])
        if key in seen_rows or a_of(r) not in an_of_acc:
            continue
        seen_rows.add(key)
        an = an_of_acc[a_of(r)]
        w(
            f"  {r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} {r['goEvidence']} {r['reference']} | "
            f"{org[an]} {r.get('symbol')} UniProtKB:{acc[an]} | {sf[an]} | {st[an]} | {r['assignedBy']}"
        )
    w("")
    w("Leaves with an experimental row for each PAINT term, against the row's seeds:")
    for row in paint_rows:
        term = row[2]
        have = {
            an_of_acc[a_of(r)]
            for r in exp
            if r["goId"] == term and a_of(r) in an_of_acc
        }
        w(
            f"  {term}: {len(have)} leaves with an experimental row; seeds {len(seed_leaves[term])}; "
            "experimental leaves that are not seeds: "
            + (
                ", ".join(
                    f"{org[x]} {acc[x]}"
                    for x in sorted(have - seed_leaves[term], key=acc.get)
                )
                or "none"
            )
            + "; seeds without a current experimental row for the term: "
            + (
                ", ".join(
                    f"{org[x]} {acc[x]}"
                    for x in sorted(seed_leaves[term] - have, key=acc.get)
                )
                or "none"
            )
        )
    w("")
    w(
        "IBA rows GOA currently carries on SUBSTITUTED leaves (term qualifier | leaf | with/from):"
    )
    n_iba = 0
    for r in sorted(iba, key=lambda r: (a_of(r), r["goId"])):
        an = an_of_acc.get(a_of(r))
        if an and st[an] == "SUBSTITUTED":
            n_iba += 1
            src = ",".join(
                x["id"]
                for wf in (r.get("withFrom") or [])
                for x in wf["connectedXrefs"]
            )
            w(
                f"  {r['goId']} {r['qualifier']} | {org[an]} UniProtKB:{acc[an]} | {src[:60]}"
            )
    w(f"  total: {n_iba}")

    # ---- 5. representative species ----------------------------------------------------
    w("")
    w("## 5. Leaves of representative species")
    symbol = {a_of(r): r.get("symbol") for r in rows if r.get("symbol")}
    w(
        "(organism | accession | gene id | QuickGO symbol | subfamily | site state | site residues in own numbering | "
        "PANTHER length | terms with an experimental row)"
    )
    exp_terms: dict[str, set[str]] = defaultdict(set)
    for r in exp:
        exp_terms[a_of(r)].add(r["goId"])
    for o in REPRESENTATIVE:
        for an in leaves:
            if org[an] == o:
                w(
                    f"  {o} | UniProtKB:{acc[an]} | {tree.leaf(an).gene_id} | {symbol.get(acc[an], '-')} | "
                    f"{sf[an]} | {st[an]} | "
                    f"{' '.join(own(an, col) for _, col in strict)} | {len(full[an])} | "
                    f"{' '.join(sorted(exp_terms[acc[an]])) or '-'}"
                )
        if not any(org[an] == o for an in leaves):
            w(f"  {o}: no leaf in this tree")

    (HERE / f"{FAMILY}-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
