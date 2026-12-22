"""Tree, alignment and experimental-annotation check for the PANTHER family of this folder.

Run from the repository root (after ``just fetch-panther-release``, once per machine):

    uv run python interpro/panther/PTHR11468/family_analysis.py

Nothing about the result is hard-coded. Inputs:

* the family tree, family alignment and full-length leaf sequences of the PANTHER release
  the repository is pinned to, read from the local release database
  (``.cache/panther_release/``, written by ``just fetch-panther-release``). The live
  PANTHER API is asked only which release it serves, and that answer is printed; its
  tree is not used;
* the PAINT rows in ``<FAMILY>-paint.tsv``;
* the UniProt entry of ``REFERENCE`` (live): its pyridoxal-phosphate lysine, its
  phosphorylase-kinase serine and its AMP binding sites define the alignment columns
  that are read in every leaf;
* PROSITE ``PS00102`` (live), the pyridoxal-phosphate attachment-site pattern, searched
  in every leaf's full-length PANTHER sequence;
* the current UniProt record of every leaf (live; review status, name, length, fragment
  flag), so that a deviating row can be told from an obsolete or partial gene model;
* GO annotations of the tree leaves (QuickGO, live), queried by gene product and
  filtered on evidence code, so the query does not depend on a term-name field. A
  positive control is printed.

Positions are in each protein's own numbering: every alignment row is laid back onto the
full-length PANTHER sequence (PANTHER rows leave out unaligned stretches, so counting
along a row is not safe).

Live payloads are kept only under the git-ignored ``.cache/``; delete that folder to
refresh. Output: ``<FAMILY>-analysis.txt`` (committed).
"""

from __future__ import annotations

import csv
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import (
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
FAMILY = HERE.name
CACHE = Path(".cache") / "panther_family_analysis" / FAMILY
PANTHER_API = "https://pantherdb.org/services/oai/pantherdb"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
UNIPROT = "https://rest.uniprot.org/uniprotkb"
PROSITE_ID = "PS00102"
#: Sequence whose UniProt features define the alignment columns that are read.
REFERENCE = "P06737"
#: PANTHER organism codes whose leaves are all printed (section 4).
SHOW_ORGS = ["HUMAN", "MOUSE", "DANRE", "DROME", "CAEEL", "MONBE", "YEAST", "CANAL", "SCHPO", "DICDI",
             "ARATH", "ORYSJ", "SOLTU", "CHLRE", "PHYPA", "KLENI", "ECOLI", "SALTY", "YERPE", "VIBCH", "BACSU", "STRR6",
             "SYNY3", "GLOVI", "CHLTR", "GIAIC", "TRIV3", "ENTH1"]
#: Clades summarised in section 3 and 5: candidate targets of a PAINT action and the
#: branches below the root that the review discusses. Only the ids are parameters; event,
#: taxon and counts are read from the tree.
CLADES = ["PTN000157685", "PTN008518594", "PTN000157809", "PTN000157687", "PTN002607320",
          "PTN000157684", "PTN008970484", "PTN000895088", "PTN000895120", "PTN008970505",
          "PTN008970507", "PTN001290375", "PTN008970509", "PTN002607358", "PTN008518578",
          "PTN008970510", "PTN008970511", "PTN008518586", "PTN004262895", "PTN000895144",
          "PTN008518581", "PTN008970523", "PTN008518606", "PTN000157799", "PTN008518612",
          "PTN001352109", "PTN001690092", "PTN000157819", "PTN000157811", "PTN000157792"]
#: Nodes the review proposes as targets of a PAINT loss, per PAINT term. Only the ids are
#: parameters; section 6 reads what each covers from the tree and from QuickGO.
TARGETS = {
    "GO:0008184": ["PTN008518578", "PTN001690092", "PTN000157813"],  # the leaf: an IRD, see review
    "GO:0005980": ["PTN008518578", "PTN000157813"],
    "GO:0005829": ["PTN000895144", "PTN008518606", "PTN000157799"],
}
#: The duplication node whose leaves the review treats as the green-plant clade.
PLANT_NODE = "PTN008518578"
#: Taxon and Pfam entry used to find submitter-named homologues (Chlamydomonas reinhardtii
#: PHOA/PHOB) and match them to tree leaves by sequence.
NAMED_TAXON = 3055
NAMED_PFAM = "PF00343"
#: GO terms whose definition, cross-references and is_a parents are printed (section 0), so
#: that an argument about what a term means can quote the ontology and not the term name.
GO_TERMS = ["GO:0008184", "GO:0004645", "GO:0031220", "GO:0005980", "GO:0005982", "GO:0005983",
            "GO:0030980", "GO:0005829", "GO:0009570", "GO:0030170"]
EXPERIMENTAL = {"EXP", "IDA", "IMP", "IGI", "IPI", "IEP", "HDA", "HMP", "HGI", "HEP", "HTP"}


def fetch(url: str, name: str, params: dict | None = None, *, as_json: bool = True,
          timeout: int = 120, required: bool = True):
    """GET a payload, cached under ``.cache/`` (delete the cache to refresh)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if path.exists():
        return json.loads(path.read_text()) if as_json else path.read_text()
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, timeout=timeout,
                             headers={"Accept": "application/json" if as_json else "text/plain"})
            r.raise_for_status()
            if as_json:
                r.json()
            path.write_text(r.text)
            return r.json() if as_json else r.text
        except (requests.RequestException, ValueError) as e:  # external service
            print(f"{name}: {e}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    if required:
        raise SystemExit(f"could not fetch {name}")
    return None


def prosite_regex(text: str) -> tuple[str, str]:
    """Return (PROSITE pattern, equivalent regular expression) from a PROSITE text entry."""
    pattern = "".join(line[5:].strip() for line in text.splitlines() if line.startswith("PA   ")).rstrip(".")
    regex = ""
    for element in pattern.split("-"):
        m = re.fullmatch(r"(\[[A-Z]+\]|\{[A-Z]+\}|[A-Z]|x)(?:\((\d+)(?:,(\d+))?\))?", element)
        if m is None:
            raise SystemExit(f"cannot parse PROSITE element {element!r}")
        core, lo, hi = m.groups()
        core = "." if core == "x" else ("[^" + core[1:-1] + "]" if core.startswith("{") else core)
        regex += core + (f"{{{lo},{hi}}}" if hi else f"{{{lo}}}" if lo else "")
    return pattern, regex


def main() -> None:
    out: list[str] = []
    w = out.append
    release = PantherRelease()
    manifest = release.manifest()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the local PANTHER release")
    msa = release.alignment(FAMILY)
    full = release.sequences(FAMILY)
    nodes = tree.nodes
    ptn = tree.ptn_of
    leaves = tree.leaves_below(tree.root)
    internal = [a for a in nodes if nodes[a].event != LEAF]

    def acc(an: str) -> str:
        return tree.leaf(an).accession

    def org(an: str) -> str:
        return tree.leaf(an).organism

    def sf(an: str) -> str:
        return tree.subfamily_of.get(an, "")

    def describe(an: str) -> str:
        n = nodes[an]
        if n.event == LEAF:
            return f"{ptn[an]} leaf {org(an)} UniProtKB:{acc(an)} {sf(an)}"
        below = tree.leaves_below(an)
        sfs = Counter(sf(x) for x in below)
        return (f"{ptn[an]} {n.event} {n.taxon or '(no taxon)'}: {len(below)} leaves in "
                f"{len({org(x) for x in below})} species; subfamilies "
                + ", ".join(f"{k.split(':')[-1]}={v}" for k, v in sorted(sfs.items(), key=lambda kv: -kv[1])))

    w(f"# {FAMILY} family analysis (generated by family_analysis.py; do not edit)")
    w(f"PANTHER release read (local release database): {manifest.get('release')}; bundle "
      f"last modified {manifest.get('source_last_modified')}")
    live = fetch(f"{PANTHER_API}/treeinfo", "live-treeinfo.json", {"family": FAMILY},
                 timeout=300, required=False)
    live_version = (live or {}).get("search", {}).get("product", {}).get("version")
    w(f"PANTHER release served by the live API (not used for anything below): "
      f"{live_version if live_version is not None else 'not reachable'}")
    w("")

    # ---- 0. GO terms -----------------------------------------------------------------
    w("## 0. GO terms discussed (QuickGO ontology service, live)")
    onto = fetch(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{','.join(GO_TERMS)}", "go-terms.json")
    for term in sorted(onto["results"], key=lambda t: GO_TERMS.index(t["id"]) if t["id"] in GO_TERMS else 99):
        xrefs = sorted(f"{x['dbCode']}:{x['dbId']}" for x in term.get("definition", {}).get("xrefs", []))
        xrefs += sorted(f"{x['dbCode']}:{x['dbId']}" for x in term.get("xRefs", []))
        anc = fetch(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{term['id']}/paths/GO:0003674,GO:0008150,GO:0005575",
                    f"go-paths-{term['id'].replace(':', '_')}.json", {"relations": "is_a"}, required=False)
        direct = sorted({edge["parent"] for path in (anc or {}).get("results", []) for edge in path
                         if edge["child"] == term["id"] and edge["relationship"] == "is_a"})
        w(f"{term['id']} {term['name']}{' (OBSOLETE)' if term.get('isObsolete') else ''}: definition: "
          f"{term['definition']['text']} Cross-references: {', '.join(xrefs) or 'none'}. Direct is_a parents: "
          f"{', '.join(direct) or 'not retrieved'}.")
    w("")

    # ---- 1. tree ------------------------------------------------------------------
    w("## 1. Tree")
    w(f"leaves {len(leaves)} in {len({org(x) for x in leaves})} species; internal nodes {len(internal)}; "
      f"events {dict(sorted(Counter(nodes[a].event for a in internal).items()))}; "
      f"alignment rows for leaves {sum(x in msa for x in leaves)}; "
      f"full-length sequences for leaves {sum(nodes[x].long_id in full for x in leaves)}")
    w(f"root: {describe(tree.root)}")
    for c in nodes[tree.root].children:
        w(f"  root child: {describe(c)}")
    w("Subfamily root nodes (the highest node PANTHER labels with the subfamily):")
    sf_root: dict[str, str] = {}
    for an in nodes:
        s = sf(an)
        parent = nodes[an].parent
        if s and (parent is None or sf(parent) != s):
            below = tree.leaves_below(an)
            own = [x for x in below if sf(x) == s]
            sf_root.setdefault(s, an)
            w(f"  {s} at {describe(an)}; leaves labelled {s}: {len(own)}")
    sf_leaves = Counter(sf(x) for x in leaves)
    w("Leaves per subfamily label: " + ", ".join(f"{k}={v}" for k, v in sorted(sf_leaves.items())))
    w("Kingdom-level content: " + ", ".join(
        f"{nodes[c].taxon}={len(tree.leaves_below(c))}" for c in nodes[tree.root].children)
      + "; species codes under the bacterial child: "
      + " ".join(sorted({org(x) for x in tree.leaves_below(nodes[tree.root].children[-1])})))
    seed_leaves: set[str] = set()
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) >= 7 and row[1].startswith("PTN"):
                seed_leaves |= {lf for lf in map(tree.find_leaf, filter(None, row[6].split("|"))) if lf}

    def seeds_under(an: str) -> str:
        found = sorted(f"UniProtKB:{acc(x)}" for x in tree.leaves_below(an) if x in seed_leaves)
        return f"PAINT seed leaves below: {', '.join(found) or 'none'}"

    w("Duplication and horizontal-transfer nodes with more than 3 leaves below (seed leaves of any PAINT row "
      "are listed per child):")
    for an in internal:
        if nodes[an].event in ("DUPLICATION", "HORIZONTAL_TRANSFER") and len(tree.leaves_below(an)) > 3:
            w(f"  {describe(an)}")
            for c in nodes[an].children:
                w(f"      child: {describe(c)}; {seeds_under(c)}")
    small = [an for an in internal if nodes[an].event in ("DUPLICATION", "HORIZONTAL_TRANSFER")
             and len(tree.leaves_below(an)) <= 3]
    w(f"Duplication or transfer nodes with 3 or fewer leaves below: {len(small)}; transfer nodes among "
      f"them: " + (", ".join(describe(a) for a in small if nodes[a].event == "HORIZONTAL_TRANSFER") or "none"))
    w("")

    # ---- 2. PAINT rows ------------------------------------------------------------
    w("## 2. PAINT rows mapped on the tree")
    paint_rows = []
    with (HERE / f"{FAMILY}-paint.tsv").open() as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) >= 7 and row[1].startswith("PTN"):
                paint_rows.append(row)
    for row in paint_rows:
        node, term, aspect, ev, neg, seeds, date = row[1], row[2], row[3], row[4], row[5], row[6], row[-1]
        an = tree.an_of.get(node)
        if an is None:
            w(f"{ev} {node} {term}: NODE NOT IN TREE")
            continue
        w(f"{ev} {node} {term} ({aspect}) negated={neg} date={date}: {describe(an)}")
        seed_children: Counter = Counter()
        seed_sf: Counter = Counter()
        for seed in filter(None, seeds.split("|")):
            leaf = tree.find_leaf(seed)
            if leaf is None:
                w(f"    seed {seed}: not resolved to a leaf of this tree")
                continue
            child = next((c for c in nodes[an].children if tree.is_ancestor(c, leaf)), None)
            seed_children[child] += 1
            seed_sf[sf(leaf)] += 1
            w(f"    seed {seed}: {describe(leaf)}; below root child {ptn.get(child, '-')}")
        w("    seeds per subfamily: " + ", ".join(f"{k}={v}" for k, v in sorted(seed_sf.items())))
        w("    subfamilies below the node with no seed: "
          + (", ".join(f"{k} ({v} leaves)" for k, v in sorted(Counter(sf(x) for x in tree.leaves_below(an)).items())
                       if k not in seed_sf) or "none"))
    w("")

    # ---- 3. alignment: reference columns ------------------------------------------
    w("## 3. Key residues read from the family alignment")
    ref_entry = fetch(f"{UNIPROT}/{REFERENCE}.json", f"uniprot-{REFERENCE}.json")
    ref_seq = ref_entry["sequence"]["value"]
    ref_an = next(x for x in leaves if acc(x) == REFERENCE)
    ref_full = full[nodes[ref_an].long_id]
    w(f"reference UniProtKB:{REFERENCE} ({ref_entry['genes'][0]['geneName']['value']}, "
      f"{ref_entry['organism']['scientificName']}): UniProt sequence version "
      f"{ref_entry['entryAudit']['sequenceVersion']}, length {len(ref_seq)}; PANTHER full-length sequence "
      f"identical to the current UniProt sequence: {ref_full == ref_seq}")
    embed: dict[str, list | None] = {}
    for x in leaves:
        embed[x] = embed_row(msa[x], full[nodes[x].long_id]) if x in msa and nodes[x].long_id in full else None
    w(f"alignment columns {len(msa[ref_an])}; leaves whose row could be laid back on the full-length "
      f"sequence: {sum(v is not None for v in embed.values())} of {len(leaves)}")

    def residue_at(x: str, col: int) -> tuple[str, int | None]:
        """Residue of leaf ``x`` at alignment column ``col`` and its own position ('-' = gap)."""
        emb = embed[x]
        if emb is None:
            return "?", None
        pos, _certain = emb[col]
        if pos == 0:
            return "-", None
        return full[nodes[x].long_id][pos - 1], pos

    sites: list[tuple[str, int, str]] = []  # (label, reference position, evidence)
    for f in ref_entry["features"]:
        s, e = f["location"]["start"]["value"], f["location"]["end"]["value"]
        desc = f.get("description", "")
        ev = ",".join(sorted({f"{x.get('source')}:{x.get('id')}" for x in f.get("evidences", []) if x.get("id")}))
        if f["type"] == "Modified residue" and "pyridoxal phosphate" in desc:
            sites.append(("PLP-Lys", s, ev))
        elif f["type"] == "Modified residue" and "by PHK" in desc:
            sites.append(("PHK-Ser", s, ev))
        elif f["type"] == "Binding site" and f.get("ligand", {}).get("name") == "AMP":
            sites.extend((f"AMP-{p}", p, ev) for p in range(s, e + 1))
    ref_emb = embed[ref_an]
    assert ref_emb is not None
    site_cols = []
    for label, pos, ev in sites:
        col = column_of_position(ref_emb, pos)
        site_cols.append((label, pos, col, ev))
        w(f"reference site {label}: {ref_seq[pos - 1]}{pos} (UniProt feature evidence {ev or 'none given'}) = "
          f"alignment column {col if col is not None else 'NOT ALIGNED'}")
    plp_col = next(c for label, _p, c, _e in site_cols if label == "PLP-Lys")
    phk_col = next(c for label, _p, c, _e in site_cols if label == "PHK-Ser")
    prosite_text = fetch(f"https://prosite.expasy.org/{PROSITE_ID}.txt", f"{PROSITE_ID}.txt", as_json=False)
    pattern, regex = prosite_regex(prosite_text)
    prosite_de = next(line[5:].strip() for line in prosite_text.splitlines() if line.startswith("DE   "))
    w(f"PROSITE {PROSITE_ID} ({prosite_de}): pattern {pattern}; as regular expression {regex}")
    m_ref = re.search(regex, ref_seq)
    w(f"PROSITE {PROSITE_ID} in the reference: "
      + (f"{m_ref.group(0)} at {m_ref.start() + 1}-{m_ref.end()}" if m_ref else "no match"))

    # current UniProt status of every leaf
    accs = sorted({acc(x) for x in leaves})
    status: dict[str, dict] = {}
    for k in range(0, len(accs), 100):
        data = fetch(f"{UNIPROT}/accessions", f"uniprot-status-{k}.json",
                     {"accessions": ",".join(accs[k:k + 100]),
                      "fields": "accession,reviewed,protein_name,length,fragment,gene_names,"
                                "protein_existence,xref_pfam,ft_transit,cc_subcellular_location",
                      "size": 500})
        for e in data["results"]:
            status[e["primaryAccession"]] = e

    def uniprot_state(a: str) -> str:
        e = status.get(a)
        if e is None or e.get("entryType") == "Inactive":
            return "no current UniProt entry"
        reviewed = "Swiss-Prot" if "Swiss-Prot" in e.get("entryType", "") else "TrEMBL"
        frag = "; fragment" if "Fragment" in str(e.get("proteinDescription", {}).get("flag", "")) else ""
        return f"{reviewed}; UniProt length {e.get('sequence', {}).get('length')}{frag}"

    def name(a: str) -> str:
        e = status.get(a) or {}
        d = e.get("proteinDescription", {})
        n = d.get("recommendedName") or (d.get("submissionNames") or [{}])[0]
        return n.get("fullName", {}).get("value", "-")

    def gene(a: str) -> str:
        e = status.get(a) or {}
        g = (e.get("genes") or [{}])[0]
        return (g.get("geneName") or (g.get("orderedLocusNames") or [{}])[0]
                or (g.get("orfNames") or [{}])[0]).get("value", "-")

    def pfam(a: str) -> list[str]:
        """Pfam cross-references of the current UniProt record, as 'PFxxxxx name'."""
        out_: list[str] = []
        for x in (status.get(a) or {}).get("uniProtKBCrossReferences", []):
            if x["database"] == "Pfam":
                nm = next((p["value"] for p in x.get("properties", []) if p["key"] == "EntryName"), "")
                out_.append(f"{x['id']} {nm}")
        return out_

    def transit(a: str) -> str:
        """Transit-peptide feature of the current UniProt record ('' if none)."""
        for f in (status.get(a) or {}).get("features", []):
            if f["type"] == "Transit peptide":
                ev = ",".join(sorted({x.get("evidenceCode", "") for x in f.get("evidences", [])}))
                return f"{f.get('description', '')} 1-{f['location']['end'].get('value', '?')} ({ev})"
        return ""

    def location(a: str) -> str:
        """Subcellular-location comment of the current UniProt record ('' if none)."""
        vals = []
        for c in (status.get(a) or {}).get("comments", []):
            if c.get("commentType") == "SUBCELLULAR LOCATION":
                for loc in c.get("subcellularLocations", []):
                    ev = ",".join(sorted({x.get("evidenceCode", "") for x in loc["location"].get("evidences", [])}))
                    vals.append(f"{loc['location']['value']} ({ev or 'no evidence tag'})")
        return "; ".join(vals)

    w(f"current UniProt records retrieved for {sum(a in status for a in accs)} of {len(accs)} leaf accessions; "
      f"Swiss-Prot: {sum('Swiss-Prot' in status[a].get('entryType', '') for a in accs if a in status)}")

    def leaf_state(x: str) -> dict:
        seq = full[nodes[x].long_id]
        plp, plp_pos = residue_at(x, plp_col)
        phk, phk_pos = residue_at(x, phk_col)
        m = re.search(regex, seq)
        return {"plp": plp, "plp_pos": plp_pos, "phk": phk, "phk_pos": phk_pos,
                "prosite": f"{m.group(0)}@{m.start() + 1}" if m else "none", "len": len(seq)}

    states = {x: leaf_state(x) for x in leaves}

    def clade_line(an: str) -> str:
        below = tree.leaves_below(an)
        k = sum(states[x]["plp"] == "K" for x in below)
        p = sum(states[x]["prosite"] != "none" for x in below)
        s = Counter(states[x]["phk"] for x in below)
        lens = sorted(states[x]["len"] for x in below)
        return (f"PLP-Lys column is K in {k} of {len(below)}; {PROSITE_ID} matches {p} of {len(below)}; "
                f"PHK-Ser column: " + " ".join(f"{a}={n}" for a, n in s.most_common())
                + f"; length min/median/max {lens[0]}/{lens[len(lens) // 2]}/{lens[-1]}")

    w("Per clade (ids are parameters; everything else is read from the tree and alignment):")
    for p in CLADES:
        an = tree.an_of.get(p)
        if an is None:
            w(f"  {p}: NOT IN TREE")
            continue
        w(f"  {describe(an)}")
        w(f"      {clade_line(an)}")
        w(f"      children of {p}: " + "; ".join(
            f"{ptn[c]} ({nodes[c].event}{' ' + nodes[c].taxon if nodes[c].taxon else ''}, "
            f"{len(tree.leaves_below(c))} leaves)" for c in nodes[an].children))
    w("Per subfamily label (leaves carrying the label):")
    for s in sorted(sf_leaves):
        own = [x for x in leaves if sf(x) == s]
        k = sum(states[x]["plp"] == "K" for x in own)
        p = sum(states[x]["prosite"] != "none" for x in own)
        ser = Counter(states[x]["phk"] for x in own)
        lens = sorted(states[x]["len"] for x in own)
        w(f"  {s}: {len(own)} leaves; PLP-Lys column K in {k}; {PROSITE_ID} matches {p}; PHK-Ser column "
          + " ".join(f"{a}={n}" for a, n in ser.most_common())
          + f"; length min/median/max {lens[0]}/{lens[len(lens) // 2]}/{lens[-1]}")
    plant_an = tree.an_of[PLANT_NODE]
    plant_leaves = set(tree.leaves_below(plant_an))
    w(f"Green-plant clade used below: {describe(plant_an)}; species codes: "
      + " ".join(sorted({org(x) for x in plant_leaves})))
    w("species codes of the leaves outside it that sit under the same SAR/HA_supergroup node: "
      + " ".join(sorted({org(x) for x in tree.leaves_below(nodes[plant_an].parent) if x not in plant_leaves})))
    w(f"Per subfamily label: leaves inside / outside {PLANT_NODE}; leaves whose current UniProt record has a "
      "Pfam ACT-domain cross-reference (entry name starting ACT); leaves whose record has a transit-peptide feature:")
    for s in sorted(sf_leaves):
        own = [x for x in leaves if sf(x) == s]
        inside = [x for x in own if x in plant_leaves]
        act = [x for x in own if any(n.split(" ", 1)[1].startswith("ACT") for n in pfam(acc(x)))]
        tp = [x for x in own if transit(acc(x))]
        w(f"  {s}: inside {len(inside)}, outside {len(own) - len(inside)}; ACT-domain cross-reference in {len(act)} "
          f"of {sum(acc(x) in status for x in own)} with a current record; transit peptide feature in {len(tp)}")
        if inside and len(inside) < len(own):
            w("      leaves inside: " + "; ".join(f"{ptn[x]} {org(x)} UniProtKB:{acc(x)}" for x in inside))
    act_names = sorted({n for x in leaves for n in pfam(acc(x)) if n.split(" ", 1)[1].startswith("ACT")})
    w("Pfam ACT entries found on leaves: " + (", ".join(act_names) or "none"))
    w("Leaves with a UniProt transit-peptide feature or a subcellular-location comment:")
    for x in leaves:
        a = acc(x)
        if transit(a) or location(a):
            w(f"  {org(x)} UniProtKB:{a} {gene(a)} {sf(x)}: transit peptide: {transit(a) or 'none'}; "
              f"location: {location(a) or 'none'}")
    # Which tree leaves are the Chlamydomonas enzymes named in the literature? UniProt holds
    # submitter-named PHOA/PHOB records; compare their sequences with the tree leaves.
    named = fetch(f"{UNIPROT}/search", "uniprot-named-homologues.json",
                  {"query": f"(organism_id:{NAMED_TAXON}) AND (xref:pfam-{NAMED_PFAM})",
                   "fields": "accession,gene_names,length,sequence", "size": 50})
    w(f"UniProt records of taxon {NAMED_TAXON} with a Pfam {NAMED_PFAM} cross-reference, and the tree leaf "
      "with the identical sequence (gene names are the submitters', UniProt evidence ECO:0000313):")
    by_seq = {full[nodes[x].long_id]: x for x in leaves}
    for e in sorted(named["results"], key=lambda e: e["primaryAccession"]):
        g = (e.get("genes") or [{}])[0]
        gname = (g.get("geneName") or (g.get("orfNames") or [{}])[0]).get("value", "-")
        hit = by_seq.get(e["sequence"]["value"])
        seq = e["sequence"]["value"]
        if hit:
            verdict = f"identical to tree leaf {ptn[hit]} UniProtKB:{acc(hit)} {sf(hit)}"
        else:
            # same-length leaves compared position by position (no alignment is made)
            same = [(sum(c == d for c, d in zip(seq, o)), x) for o, x in by_seq.items() if len(o) == len(seq)]
            if same:
                n_id, x = max(same)
                verdict = (f"no identical tree leaf; of the leaves of the same length the closest is {ptn[x]} "
                           f"UniProtKB:{acc(x)} {sf(x)} with {n_id} of {len(seq)} positions identical")
            else:
                verdict = "no identical tree leaf and none of the same length"
        w(f"  UniProtKB:{e['primaryAccession']} gene {gname} length {len(seq)}: {verdict}")
    w(f"AMP-site columns (reference residues {' '.join(ref_seq[p - 1] + str(p) for label, p, _c, _e in site_cols if label.startswith('AMP'))}), "
      "residues per root-level group:")
    groups = {"Metazoa-Choanoflagellida SF3 clade PTN008970484": "PTN008970484",
              "Metazoa-Choanoflagellida SF13 clade PTN000895088": "PTN000895088",
              "Fungi PTN000895120": "PTN000895120", "Amoebozoa PTN008970505": "PTN008970505",
              "Viridiplantae PTN008970510": "PTN008970510", "Eubacteria PTN000157809": "PTN000157809"}
    for label, p in groups.items():
        below = tree.leaves_below(tree.an_of[p])
        parts = []
        for slabel, pos, col, _ev in site_cols:
            if slabel.startswith("AMP") and col is not None:
                cnt = Counter(residue_at(x, col)[0] for x in below)
                parts.append(f"{ref_seq[pos - 1]}{pos}:" + "/".join(f"{a}{n}" for a, n in cnt.most_common(3)))
        w(f"  {label} ({len(below)} leaves): " + " ".join(parts))

    w(f"Leaves that deviate: no K at the PLP-Lys column, or no {PROSITE_ID} match in the full-length "
      "PANTHER sequence. Every such leaf is listed; none is excluded.")
    deviants = [x for x in leaves if states[x]["plp"] != "K" or states[x]["prosite"] == "none"]
    w(f"deviating leaves: {len(deviants)} of {len(leaves)}")
    for x in deviants:
        st = states[x]
        a = acc(x)
        seq = full[nodes[x].long_id]
        emb = embed[x] or []
        aligned = sum(1 for pos, _certain in emb if pos)
        # the leaf's own residues in the columns around the PLP column, if it has any there
        near = [pos for pos, _certain in emb[plp_col - 8:plp_col + 5] if pos]
        window = f"{seq[near[0] - 1:near[-1]]}@{near[0]}" if near else "-"
        w(f"  {ptn[x]} {org(x)} UniProtKB:{a} {sf(x)} gene {gene(a)}; PANTHER length {st['len']} "
          f"(aligned residues {aligned}); PLP-Lys column {st['plp']}{st['plp_pos'] or ''}; {PROSITE_ID} "
          f"{st['prosite']}; aligned window around the PLP column: {window}; branch {nodes[x].branch_length}; "
          f"{uniprot_state(a)}; name: {name(a)}")
    w("")

    # ---- 4. representative species ------------------------------------------------
    w("## 4. Leaves of representative species")
    w(f"columns: organism, accession, gene, subfamily, node, PANTHER length, PLP-Lys column residue, "
      f"{PROSITE_ID} match, PHK-Ser column residue, UniProt state, name")
    for o in SHOW_ORGS:
        mine = [x for x in leaves if org(x) == o]
        if not mine:
            w(f"  {o}: no leaf in this tree")
        for x in mine:
            st = states[x]
            a = acc(x)
            w(f"  {o} UniProtKB:{a} {gene(a)} {sf(x)} {ptn[x]} len {st['len']} PLP {st['plp']}{st['plp_pos'] or ''} "
              f"{PROSITE_ID} {st['prosite']} PHK-col {st['phk']}{st['phk_pos'] or ''}; branch "
              f"{nodes[x].branch_length}; {uniprot_state(a)}; {name(a)}")
    archaea = [o for o in sorted({org(x) for x in leaves})
               if o in {"METJA", "SULSO", "THEKO", "HALSA", "METAC", "PYRAE", "NITMS", "KORCO"}]
    w("leaves from the PANTHER archaeal reference genomes METJA SULSO THEKO HALSA METAC PYRAE NITMS KORCO: "
      + (" ".join(archaea) or "none"))
    w("")

    # ---- 5. GO annotations --------------------------------------------------------
    w("## 5. GO annotations of tree leaves (QuickGO)")
    rows = []
    for k in range(0, len(accs), 40):
        page = 1
        while True:
            data = fetch(QUICKGO, f"quickgo-{k}-{page}.json",
                         {"geneProductId": ",".join(accs[k:k + 40]), "limit": 200, "page": page})
            rows.extend(data["results"])
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    leaf_of = {acc(x): x for x in leaves}

    def row_acc(r: dict) -> str:
        return r["geneProductId"].split(":")[1].split("-")[0]

    rows = [r for r in rows if row_acc(r) in leaf_of]
    exp = [r for r in rows if r["goEvidence"] in EXPERIMENTAL]
    w(f"annotation rows returned for {len(accs)} leaf accessions: {len(rows)} (all evidence codes); "
      f"by evidence: " + ", ".join(f"{k}={v}" for k, v in sorted(Counter(r['goEvidence'] for r in rows).items())))
    w(f"positive control: experimental rows on the reference UniProtKB:{REFERENCE}: "
      f"{sum(row_acc(r) == REFERENCE for r in exp)}")
    w("Experimental rows (aspect, term, qualifier, evidence, reference, protein, subfamily, assigned by):")
    seen = set()
    for r in sorted(exp, key=lambda r: (r["goAspect"], r["goId"], r["geneProductId"], r["reference"])):
        a = row_acc(r)
        key = (a, r["goId"], r["goEvidence"], r["reference"], r["qualifier"])
        if key in seen:
            continue
        seen.add(key)
        x = leaf_of[a]
        ext = r.get("extensions")
        ext_s = ""
        if ext:
            ext_s = " ext " + ";".join(",".join(f"{c['relation']}({c['db']}:{c['id']})" for c in e["connectedXrefs"]) for e in ext)
        w(f"  {r['goAspect'][:1].upper()} {r['goId']} {r['qualifier']} {r['goEvidence']} {r['reference']} "
          f"UniProtKB:{a} {r.get('symbol')} [{org(x)}] {sf(x)} assigned_by {r['assignedBy']}{ext_s}")
    paint_terms = sorted({r[2] for r in paint_rows})
    w("IBA rows per PAINT term and subfamily label (leaves carrying the row / leaves with the label):")
    for term in paint_terms:
        have = {row_acc(r) for r in rows if r["goEvidence"] == "IBA" and r["goId"] == term}
        w(f"  {term}: " + ", ".join(
            f"{s.split(':')[-1]} {sum(acc(x) in have for x in leaves if sf(x) == s)}/{sf_leaves[s]}"
            for s in sorted(sf_leaves)))
    other_iba = Counter(r["goId"] for r in rows if r["goEvidence"] == "IBA" and r["goId"] not in paint_terms)
    w("IBA rows on leaves for terms not in the family's PAINT slice: "
      + (", ".join(f"{k}={v}" for k, v in sorted(other_iba.items())) or "none"))
    w("All rows on the leaves of selected plant and bacterial members (term, qualifier, evidence, reference):")
    for a in ["Q9LIB2", "Q9SD76", "P00490", "P0AC86"]:
        if a not in leaf_of:
            w(f"  UniProtKB:{a}: not a tree leaf")
            continue
        mine = sorted({(r["goAspect"][:1].upper(), r["goId"], r["qualifier"], r["goEvidence"], r["reference"])
                       for r in rows if row_acc(r) == a})
        w(f"  UniProtKB:{a} {gene(a)} [{org(leaf_of[a])}] {sf(leaf_of[a])}: "
          + "; ".join(" ".join(t) for t in mine))

    w("IBA rows GOA carries for the leaves that deviate in section 3:")
    for x in deviants:
        mine = sorted({r["goId"] for r in rows if row_acc(r) == acc(x) and r["goEvidence"] == "IBA"})
        w(f"  {ptn[x]} {org(x)} UniProtKB:{acc(x)}: " + (" ".join(mine) or "none"))
    w("")

    # ---- 6. target nodes of the proposed PAINT actions ------------------------------
    w("## 6. Target nodes of the proposed PAINT losses")
    for term, targets in TARGETS.items():
        src = next(r[1] for r in paint_rows if r[2] == term)
        src_an = tree.an_of[src]
        for t in targets:
            an = tree.an_of.get(t)
            if an is None:
                w(f"{term} target {t}: NOT IN TREE")
                continue
            below = tree.leaves_below(an)
            below_acc = {acc(x) for x in below}
            steps = len(tree.path(src_an, an)) - 1 if tree.is_ancestor(src_an, an) else None
            strictly_below = steps is not None and steps > 0
            carried = {row_acc(r) for r in rows if r["goEvidence"] == "IBA" and r["goId"] == term} & below_acc
            row_seeds = [sd for sd in next(r[6] for r in paint_rows if r[2] == term).split("|") if sd]
            unresolved = [sd for sd in row_seeds if tree.find_leaf(sd) is None]
            seeds_below = [sd for sd in row_seeds if tree.find_leaf(sd) in below]
            if unresolved:
                seeds_below.append(f"UNRESOLVED (not placed in the tree): {', '.join(unresolved)}")
            exp_here = sorted({f"{r['goId']} {r['goEvidence']} {r['reference']} UniProtKB:{row_acc(r)}"
                               for r in exp if row_acc(r) in below_acc and r["goId"] != "GO:0005515"})
            w(f"{term} target {t}: {describe(an)}; {'below' if strictly_below else 'NOT below'} the PAINT node {src} "
              f"({steps} steps); leaves below carrying the IBA in GOA: {len(carried)} of {len(below)}; "
              f"seeds of the row below the target: {', '.join(seeds_below) or 'none'}")
            w(f"    experimental rows on leaves below {t} (protein binding left out): "
              + ("; ".join(exp_here) or "none"))

    (HERE / f"{FAMILY}-analysis.txt").write_text("\n".join(out) + "\n")
    print(f"wrote {FAMILY}-analysis.txt ({len(out)} lines)")


if __name__ == "__main__":
    main()
