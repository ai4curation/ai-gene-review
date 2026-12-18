#!/usr/bin/env python3
"""Three checks on the Adineta ricciae shikimate-pathway locus.

1. GENE MODEL. Does the single-ORF model of the locus (UniParc UPI001A6B5B7F,
   whose UniProtKB accession A0A815HD89 was deleted) equal the concatenation of
   the two UniProtKB proteins that currently cover it?
2. DOMAIN ARCHITECTURE. Which of the seven shikimate-pathway steps has a Pfam
   domain in this locus, on which protein, and how does the arrangement compare
   with the fungal pentafunctional AROM?
3. CATALYTIC RESIDUES. For every ACT_SITE / BINDING residue that UniProt
   records on a characterised reference enzyme, is the aligned residue in the
   rotifer protein identical?
4. PRIOR ANNOTATION. What did UniProt's own deleted entry for the single ORF
   assert, and which of those assertions survive on the two live fragments?
   This is the question "what did the split actually cost", answered against
   UniProt's archived record rather than inferred from InterPro entries.

Everything is computed from the files in data/ (see fetch_data.py). No result
is written into this file. Inconclusive outcomes are reported as such.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).parent
DATA = HERE / "data"

CLUSTER_ORDER = [
    ("A0A813RXU1", "XAT740_LOCUS2489"),
    ("A0A813S5F3", "XAT740_LOCUS2490"),
    ("A0A813S7I5", "XAT740_LOCUS2491"),
    ("A0A813S7H2", "XAT740_LOCUS2492"),
    ("A0A815HCD5", "XAT740_LOCUS2493"),
    ("A0A815H5U2", "XAT740_LOCUS2494"),
    ("A0A813S5L8", "XAT740_LOCUS2495"),
]

AROM_UNIPARC = "UPI001A6B5B7F"

# Pfam families that mark each step of chorismate biosynthesis.
STEP_PFAM = {
    1: ("DAHP synthase", ["PF00793", "PF01474"]),
    2: ("3-dehydroquinate synthase", ["PF01761", "PF24621"]),
    3: ("3-dehydroquinate dehydratase", ["PF01487", "PF01220"]),
    4: ("shikimate dehydrogenase", ["PF01488", "PF08501", "PF18317"]),
    5: ("shikimate kinase", ["PF01202"]),
    6: ("EPSP synthase", ["PF00275"]),
    7: ("chorismate synthase", ["PF01264"]),
}

# Which reference enzyme's catalytic residues to transfer onto which rotifer
# protein. A reference is used only for the step it catalyses. The third field
# lists the Pfam families that define the domain being compared: both sequences
# are trimmed to that domain before alignment, because a local alignment of two
# whole multidomain proteins can settle on the wrong domain pair.
RESIDUE_CHECKS = [
    ("A0A813S7H2", "P0AB91", ["PF00793"], "DAHP synthase (step 1), E. coli AroG"),
    ("A0A813S7H2", "P32449", ["PF00793"], "DAHP synthase (step 1), yeast Aro4"),
    ("A0A813S5F3", "P07639", ["PF01761", "PF24621"], "3-dehydroquinate synthase (step 2), E. coli AroB"),
    ("A0A813RXU1", "P05194", ["PF01487"], "3-dehydroquinate dehydratase (step 3), E. coli AroD"),
    ("A0A813RXU1", "P15770", ["PF08501", "PF01488", "PF18317"], "shikimate dehydrogenase (step 4), E. coli AroE"),
    ("A0A813RXU1", "P0A6D7", ["PF01202"], "shikimate kinase (step 5), E. coli AroL"),
    ("A0A813RXU1", "P0A6E1", ["PF01202"], "shikimate kinase (step 5), E. coli AroK"),
    ("A0A813S5F3", "P0A6D3", ["PF00275"], "EPSP synthase (step 6), E. coli AroA"),
    ("A0A815HCD5", "P12008", ["PF01264"], "chorismate synthase (step 7), E. coli AroC"),
    ("A0A813S7I5", "P32178", ["PF01817"], "chorismate mutase, yeast Aro7"),
    ("A0A813S7I5", "P0AEJ2", ["PF30495", "PF00425"], "isochorismate synthase, E. coli EntC"),
    ("A0A815H5U2", "P0A9J8", ["PF00800"], "prephenate dehydratase, E. coli PheA"),
]

# Residues either side of a Pfam domain kept when trimming, so that a site just
# outside the modelled region is still testable.
DOMAIN_PAD = 40


def read_fasta(path: Path) -> str:
    return "".join(
        line.strip() for line in path.read_text().splitlines() if not line.startswith(">")
    )


def seq(acc: str) -> str:
    return read_fasta(DATA / f"{acc}.fasta")


def entry(acc: str) -> dict:
    return json.loads((DATA / f"{acc}.json").read_text())


def domains(acc: str) -> list[dict]:
    p = DATA / f"{acc}.interpro.json"
    return json.loads(p.read_text()) if p.exists() else []


def protein_name(acc: str) -> str:
    d = entry(acc)
    desc = d.get("proteinDescription", {})
    for key in ("recommendedName", "submissionNames"):
        v = desc.get(key)
        if isinstance(v, dict):
            return v["fullName"]["value"]
        if isinstance(v, list) and v:
            return v[0]["fullName"]["value"]
    return d.get("uniProtkbId", acc)


# ---------------------------------------------------------------- check 1

def check_gene_model() -> dict:
    arom = read_fasta(DATA / f"{AROM_UNIPARC}.fasta")
    n_half, c_half = "A0A813S5F3", "A0A813RXU1"
    a, b = seq(n_half), seq(c_half)

    def longest_prefix_in(s: str, hay: str) -> tuple[int, int]:
        for length in range(len(s), 20, -1):
            idx = hay.find(s[:length])
            if idx >= 0:
                return length, idx
        return 0, -1

    a_len, a_at = longest_prefix_in(a, arom)
    b_at = arom.find(b)

    status = json.loads((DATA / "A0A815HD89.status.json").read_text())

    # Walker A / P-loop of the shikimate kinase domain. In an AROM-type protein
    # this motif sits in the linker region the two models divide, so where it
    # falls relative to the split decides whether either model contains it whole.
    walker = re.compile(r"G.{2,4}G[KR][ST]")
    arom_hits = [(m.start() + 1, m.group()) for m in walker.finditer(arom)]
    aro1 = read_fasta(DATA / "P08566.fasta")
    aro1_sk = [
        (m.start() + 1, m.group())
        for m in walker.finditer(aro1)
        if 850 <= m.start() + 1 <= 1000
    ]

    result = {
        "arom_uniparc": AROM_UNIPARC,
        "arom_length": len(arom),
        "deleted_accession": status.get("primaryAccession"),
        "deleted_entry_type": status.get("entryType"),
        "deleted_reason": status.get("inactiveReason", {}).get("deletedReason"),
        "n_half": {"acc": n_half, "length": len(a), "prefix_matched": a_len, "at": a_at},
        "c_half": {"acc": c_half, "length": len(b), "exact_match_at": b_at},
        "sum_of_halves": len(a) + len(b),
    }
    if a_at == 0 and b_at > 0:
        result["gap_start_1based"] = a_len + 1
        result["gap_end_1based"] = b_at
        result["gap_length"] = b_at - a_len
        result["gap_residues"] = arom[a_len:b_at]
        result["n_half_unmatched_tail"] = a[a_len:]
        result["reconstructs"] = True
        gap_end = b_at  # 0-based index of first residue of the C-half
        result["walker_a"] = {
            "motifs_in_single_orf": arom_hits,
            "yeast_ARO1_sk_motif": aro1_sk,
            "context_in_single_orf": arom[gap_end - 12 : gap_end + 12],
        }
        for pos, motif in arom_hits:
            # the shikimate-kinase P-loop is the motif nearest the junction
            if abs(pos - (gap_end + 1)) <= 30:
                result["walker_a"]["sk_ploop_position"] = pos
                result["walker_a"]["sk_ploop_motif"] = motif
                result["walker_a"]["split_at"] = gap_end + 1
                result["walker_a"]["ploop_spans_split"] = pos < gap_end + 1 <= pos + len(motif)
                in_c_half = max(0, (pos + len(motif) - 1) - gap_end)
                result["walker_a"]["ploop_residues_in_c_half"] = in_c_half
                result["walker_a"]["ploop_residues_orphaned"] = len(motif) - in_c_half
                break
    else:
        result["reconstructs"] = False
    return result


def check_annotation_consequence() -> dict:
    """Which InterPro entries, and so which GO terms, the split costs.

    An entry built from a full-length model cannot match a fragment, so entries
    carried by the intact fungal AROM but by neither half are the ones at risk.
    """

    def entries(acc: str) -> dict[str, dict]:
        p = DATA / f"{acc}.interpro.json"
        if not p.exists():
            return {}
        return {d["accession"]: d for d in json.loads(p.read_text()) if d["db"] == "interpro"}

    def go_of(entry_acc: str) -> list[dict]:
        p = DATA / f"{entry_acc}.entry.json"
        if not p.exists():
            return []
        return json.loads(p.read_text()).get("go_terms", [])

    def meta(entry_acc: str) -> dict:
        p = DATA / f"{entry_acc}.entry.json"
        return json.loads(p.read_text()) if p.exists() else {}

    n_half, c_half = entries("A0A813S5F3"), entries("A0A813RXU1")
    aro1 = entries("P08566")
    on_fragments = set(n_half) | set(c_half)

    missing = []
    for acc in sorted(set(aro1) - on_fragments):
        m = meta(acc)
        missing.append(
            {
                "accession": acc,
                "name": aro1[acc]["name"],
                "type": aro1[acc]["type"],
                "member_databases": m.get("member_databases", {}),
                "go_terms": go_of(acc),
            }
        )

    # GO terms the fragments do collectively recover, from their own entries
    recovered = {}
    for acc, d in list(n_half.items()) + list(c_half.items()):
        for g in go_of(acc):
            recovered.setdefault(g["id"], {"name": g["name"], "from": []})["from"].append(acc)

    lost = {}
    for entry in missing:
        for g in entry["go_terms"]:
            if g["id"] not in recovered:
                lost.setdefault(g["id"], {"name": g["name"], "from": []})["from"].append(
                    entry["accession"]
                )

    # Does any single-domain shikimate-kinase entry carry a GO mapping at all?
    sk_entries = {}
    for acc in ("IPR031322", "IPR000623", "IPR023000"):
        m = meta(acc)
        if m:
            sk_entries[acc] = {"name": m.get("name"), "go_terms": m.get("go_terms", [])}

    return {
        "entries_on_intact_AROM_but_neither_fragment": missing,
        "go_terms_recovered_by_fragment_entries": recovered,
        "go_terms_lost": lost,
        "shikimate_kinase_entry_go_mappings": sk_entries,
    }


# ---------------------------------------------------------------- check 2

def check_prior_annotation() -> dict:
    """What the deleted single-ORF entry asserted, and what survives on the halves.

    The archived flat file (UniSave) holds every version of A0A815HD89. Its
    latest version is the annotation state that the two live fragment entries
    replaced. Read it for the protein name, EC numbers, GO cross-references and
    pathway assignments, with the evidence source of each, then compare the GO
    terms against those now annotated on the fragments (their committed GOA
    files, which are the rows actually under review).
    """
    p = DATA / "A0A815HD89.unisave.txt"
    if not p.exists():
        return {"available": False, "reason": f"{p.name} not fetched"}

    text = p.read_text()
    # Versions are concatenated flat files; the first is the latest.
    latest = text.split("\n//\n")[0]

    version = None
    m = re.search(r"^DT\s+(\S+), entry version (\d+)\.", latest, re.M)
    if m:
        version = {"date": m.group(1).rstrip(","), "entry_version": int(m.group(2))}

    rec_name = None
    m = re.search(r"^DE\s+RecName: Full=([^;{]+)", latest, re.M)
    if m:
        rec_name = m.group(1).strip()

    ec_numbers = sorted(set(re.findall(r"^DE\s+EC=([0-9.-]+)", latest, re.M)))

    go = []
    for gid, aspect, name, src in re.findall(
        r"^DR\s+GO; (GO:\d+); (\w):([^;]+); (\S+)\.", latest, re.M
    ):
        go.append({"id": gid, "aspect": aspect, "name": name.strip(), "source": src.rstrip(".")})

    unipathway = sorted(set(re.findall(r"^DR\s+UniPathway; (\S+); (\S+)\.", latest, re.M)))
    pathway_cc = sorted(
        {
            line.split("PATHWAY:", 1)[1].strip()
            for line in latest.splitlines()
            if "-!- PATHWAY:" in line
        }
    )
    # Which rule system assigned the name/EC: PIRNR, HAMAP, RuleBase, ARBA, ProtNLM...
    name_evidence = sorted(set(re.findall(r"ECO:\d+\|(\w+):(\S+?)[,}]", latest)))

    # What the live fragments carry now, from the GOA files under review.
    genes_dir = HERE.parent.parent
    now: dict[str, list[str]] = {}
    for acc in ("A0A813S5F3", "A0A813RXU1"):
        f = genes_dir / acc / f"{acc}-goa.tsv"
        terms = []
        if f.exists():
            for line in f.read_text().splitlines()[1:]:
                cols = line.split("\t")
                hit = [c for c in cols if c.startswith("GO:")]
                if hit:
                    terms.append(hit[0])
        now[acc] = sorted(set(terms))
    on_fragments_now = set().union(*now.values()) if now else set()

    prior_ids = {g["id"] for g in go}
    return {
        "available": True,
        "accession": "A0A815HD89",
        "archived_versions": len(re.findall(r"^ID   ", text, re.M)),
        "latest_version": version,
        "protein_name": rec_name,
        "ec_numbers": ec_numbers,
        "name_evidence_systems": name_evidence,
        "go_cross_references": go,
        "unipathway": unipathway,
        "pathway_comments": pathway_cc,
        "go_on_live_fragments_now": now,
        "prior_go_not_on_fragments_now": sorted(prior_ids - on_fragments_now),
        "fragment_go_not_on_prior_entry": sorted(on_fragments_now - prior_ids),
    }


def check_architecture() -> dict:
    per_protein = {}
    for acc, orf in CLUSTER_ORDER:
        doms = [d for d in domains(acc) if d["db"] == "pfam"]
        doms.sort(key=lambda d: min((s for s, _ in d["locations"]), default=0))
        per_protein[acc] = {
            "orf": orf,
            "name": protein_name(acc),
            "length": len(seq(acc)),
            "pfam": [
                {"accession": d["accession"], "name": d["name"], "locations": d["locations"]}
                for d in doms
            ],
        }

    steps = {}
    for step, (label, pfams) in STEP_PFAM.items():
        hits = []
        for acc, _ in CLUSTER_ORDER:
            for d in per_protein[acc]["pfam"]:
                if d["accession"] in pfams:
                    hits.append({"acc": acc, "pfam": d["accession"], "locations": d["locations"]})
        steps[step] = {"enzyme": label, "pfam_searched": pfams, "hits": hits}

    arom_doms = [d for d in domains("P08566") if d["db"] == "pfam"]
    arom_doms.sort(key=lambda d: min((s for s, _ in d["locations"]), default=0))
    return {
        "proteins": per_protein,
        "steps": steps,
        "yeast_ARO1_architecture": [
            {"accession": d["accession"], "name": d["name"], "locations": d["locations"]}
            for d in arom_doms
        ],
    }


# ---------------------------------------------------------------- check 3

@dataclass
class ResidueResult:
    query: str
    reference: str
    description: str
    score: float = 0.0
    identity_pct: float = 0.0
    aligned_cols: int = 0
    query_span: tuple[int, int] | None = None
    ref_span: tuple[int, int] | None = None
    query_span_source: str = ""
    ref_span_source: str = ""
    sites: list[dict] = field(default_factory=list)

    @property
    def conserved(self) -> int:
        return sum(1 for s in self.sites if s["match"])

    @property
    def total(self) -> int:
        return len(self.sites)


def catalytic_features(acc: str) -> list[dict]:
    out = []
    for feat in entry(acc).get("features", []):
        if feat["type"] not in ("Active site", "Binding site"):
            continue
        loc = feat["location"]
        start, end = loc["start"].get("value"), loc["end"].get("value")
        if start is None or end is None:
            continue
        for pos in range(start, end + 1):
            out.append(
                {
                    "type": feat["type"],
                    "position": pos,
                    "description": feat.get("description", ""),
                    "ligand": (feat.get("ligand") or {}).get("name", ""),
                }
            )
    # de-duplicate positions, keeping active sites ahead of binding sites
    seen: dict[int, dict] = {}
    for f in sorted(out, key=lambda f: (f["position"], f["type"] != "Active site")):
        seen.setdefault(f["position"], f)
    return [seen[p] for p in sorted(seen)]


def make_aligner() -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -11
    al.extend_gap_score = -1
    al.mode = "global"
    # Free end gaps on both sequences, so a domain that is shorter at one end
    # is not penalised for it. `end_gap_score` sets target and query together;
    # the separate `target_end_gap_score`/`query_end_gap_score` attributes this
    # originally used were removed in Biopython 1.89.
    al.end_gap_score = 0.0
    return al


def domain_span(acc: str, pfams: list[str], length: int) -> tuple[tuple[int, int], str]:
    """1-based inclusive span covering the named Pfam domains, padded.

    Falls back to the whole sequence when the entry has none of them, which the
    report states explicitly so a weak result is not read as a negative.
    """
    starts, ends = [], []
    for d in domains(acc):
        if d["db"] == "pfam" and d["accession"] in pfams:
            for s, e in d["locations"]:
                starts.append(s)
                ends.append(e)
    if not starts:
        return (1, length), "whole sequence (no matching Pfam domain in this entry)"
    lo = max(1, min(starts) - DOMAIN_PAD)
    hi = min(length, max(ends) + DOMAIN_PAD)
    return (lo, hi), f"Pfam {'+'.join(sorted(set(pfams)))} padded by {DOMAIN_PAD}"


def check_residues() -> list[ResidueResult]:
    aligner = make_aligner()
    results = []
    for q_acc, r_acc, pfams, desc in RESIDUE_CHECKS:
        q_full, r_full = seq(q_acc), seq(r_acc)
        (q_lo, q_hi), q_src = domain_span(q_acc, pfams, len(q_full))
        (r_lo, r_hi), r_src = domain_span(r_acc, pfams, len(r_full))
        q, r = q_full[q_lo - 1 : q_hi], r_full[r_lo - 1 : r_hi]

        aln = aligner.align(q, r)[0]
        q_idx, r_idx = aln.indices
        # map reference index (0-based, full-length) -> query index (0-based, full-length)
        ref_to_query = {
            int(ri) + r_lo - 1: int(qi) + q_lo - 1
            for qi, ri in zip(q_idx, r_idx)
            if qi >= 0 and ri >= 0
        }
        identical = sum(1 for ri, qi in ref_to_query.items() if q_full[qi] == r_full[ri])
        res = ResidueResult(
            query=q_acc,
            reference=r_acc,
            description=desc,
            score=float(aln.score),
            aligned_cols=len(ref_to_query),
            identity_pct=100.0 * identical / len(ref_to_query) if ref_to_query else 0.0,
            query_span=(q_lo, q_hi),
            ref_span=(r_lo, r_hi),
            query_span_source=q_src,
            ref_span_source=r_src,
        )
        for feat in catalytic_features(r_acc):
            ri = feat["position"] - 1
            in_span = r_lo - 1 <= ri <= r_hi - 1
            qi = ref_to_query.get(ri)
            res.sites.append(
                {
                    "ref_position": feat["position"],
                    "ref_residue": r_full[ri],
                    "type": feat["type"],
                    "ligand": feat["ligand"],
                    "description": feat["description"],
                    "in_compared_domain": in_span,
                    "query_position": (qi + 1) if qi is not None else None,
                    "query_residue": q_full[qi] if qi is not None else None,
                    "match": qi is not None and q_full[qi] == r_full[ri],
                    "aligned": qi is not None,
                }
            )
        results.append(res)
    return results


# ---------------------------------------------------------------- report

def main() -> None:
    out: dict = {}

    print("=" * 78)
    print("1. GENE MODEL: does the single-ORF model equal the two UniProtKB proteins?")
    print("=" * 78)
    gm = check_gene_model()
    out["gene_model"] = gm
    print(f"  single-ORF model {gm['arom_uniparc']}: {gm['arom_length']} aa")
    print(
        f"  its UniProtKB accession {gm['deleted_accession']}: {gm['deleted_entry_type']}"
        f" ({gm['deleted_reason']})"
    )
    print(
        f"  N-half {gm['n_half']['acc']} ({gm['n_half']['length']} aa): first"
        f" {gm['n_half']['prefix_matched']} residues match at offset {gm['n_half']['at']}"
    )
    print(
        f"  C-half {gm['c_half']['acc']} ({gm['c_half']['length']} aa): exact match at"
        f" offset {gm['c_half']['exact_match_at']}"
    )
    if gm["reconstructs"]:
        print(
            f"  => the two proteins reconstruct the single ORF, leaving residues"
            f" {gm['gap_start_1based']}-{gm['gap_end_1based']}"
            f" ({gm['gap_length']} aa) unassigned: {gm['gap_residues']}"
        )
        print(f"  => N-half residues not in the single-ORF model: {gm['n_half_unmatched_tail']!r}")
        w = gm.get("walker_a", {})
        if "sk_ploop_motif" in w:
            print()
            print(f"  shikimate kinase Walker A motif in the single ORF:"
                  f" {w['sk_ploop_motif']} at {w['sk_ploop_position']}")
            print(f"  yeast ARO1 equivalent: {w['yeast_ARO1_sk_motif']}")
            print(f"  sequence across the junction: {w['context_in_single_orf']}")
            print(f"  the C-half model begins at single-ORF residue {w['split_at']}")
            if w["ploop_spans_split"]:
                print(
                    f"  => the P-loop STRADDLES the split:"
                    f" {w['ploop_residues_orphaned']} of its residues fall in the"
                    f" unassigned gap and {w['ploop_residues_in_c_half']} in the C-half,"
                    f" so neither model contains the motif whole"
                )
            else:
                print("  => the P-loop lies entirely within one model")
    else:
        print("  => the two proteins do NOT reconstruct the single ORF")

    print()
    print("=" * 78)
    print("2. DOMAIN ARCHITECTURE of the locus")
    print("=" * 78)
    arch = check_architecture()
    out["architecture"] = arch
    for acc, _ in CLUSTER_ORDER:
        p = arch["proteins"][acc]
        print(f"  {acc} {p['orf']}  {p['length']:>5} aa  {p['name']}")
        for d in p["pfam"]:
            locs = ",".join(f"{s}-{e}" for s, e in d["locations"])
            print(f"      {d['accession']}  {locs:<16} {d['name']}")
        if not p["pfam"]:
            print("      (no Pfam match)")
    print()
    print("  Pathway-step coverage:")
    for step in sorted(arch["steps"]):
        s = arch["steps"][step]
        if s["hits"]:
            where = "; ".join(
                f"{h['acc']} {h['pfam']} " + ",".join(f"{a}-{b}" for a, b in h["locations"])
                for h in s["hits"]
            )
            print(f"    step {step} {s['enzyme']:<32} FOUND  {where}")
        else:
            print(f"    step {step} {s['enzyme']:<32} not found")
    print()
    print("  Fungal pentafunctional AROM (yeast ARO1 P08566) for comparison:")
    for d in arch["yeast_ARO1_architecture"]:
        locs = ",".join(f"{s}-{e}" for s, e in d["locations"])
        print(f"      {d['accession']}  {locs:<16} {d['name']}")

    print()
    print("=" * 78)
    print("3. CATALYTIC AND LIGAND-BINDING RESIDUES vs characterised references")
    print("=" * 78)
    residue_results = check_residues()
    out["residues"] = []
    for r in residue_results:
        print(f"  {r.query} vs {r.reference} - {r.description}")
        print(
            f"      query {r.query_span[0]}-{r.query_span[1]} ({r.query_span_source});"
            f" reference {r.ref_span[0]}-{r.ref_span[1]} ({r.ref_span_source})"
        )
        print(
            f"      global alignment of those spans: {r.aligned_cols} aligned columns,"
            f" {r.identity_pct:.1f}% identity, score {r.score:.0f}"
        )
        tested = [s for s in r.sites if s["in_compared_domain"]]
        outside = [s for s in r.sites if not s["in_compared_domain"]]
        if not r.sites:
            print("      reference entry records no active/binding site: no test possible")
        else:
            conserved_tested = sum(1 for s in tested if s["match"])
            print(
                f"      conserved {conserved_tested}/{len(tested)} sites inside the"
                f" compared domain ({len(outside)} reference sites lie outside it and"
                f" were not tested)"
            )
            for s in tested:
                if s["match"]:
                    continue
                q = (
                    f"{s['query_residue']}{s['query_position']}"
                    if s["aligned"]
                    else "no aligned residue"
                )
                lig = f" [{s['ligand']}]" if s["ligand"] else ""
                print(
                    f"        MISMATCH {s['type']} {s['ref_residue']}{s['ref_position']}"
                    f" -> {q}{lig}"
                )
        out["residues"].append(
            {
                "query": r.query,
                "reference": r.reference,
                "description": r.description,
                "query_span": list(r.query_span),
                "reference_span": list(r.ref_span),
                "query_span_source": r.query_span_source,
                "reference_span_source": r.ref_span_source,
                "aligned_columns": r.aligned_cols,
                "identity_pct": round(r.identity_pct, 1),
                "score": r.score,
                "sites_in_domain": len(tested),
                "conserved_in_domain": sum(1 for s in tested if s["match"]),
                "sites_outside_domain": len(outside),
                "sites": r.sites,
            }
        )
        print()

    print("=" * 78)
    print("4. WHAT THE SPLIT COSTS THE ANNOTATION")
    print("=" * 78)
    cons = check_annotation_consequence()
    out["annotation_consequence"] = cons
    print("  InterPro entries on the intact fungal AROM but on neither fragment:")
    for e in cons["entries_on_intact_AROM_but_neither_fragment"]:
        dbs = ", ".join(f"{k}:{'/'.join(v)}" for k, v in e["member_databases"].items())
        print(f"    {e['accession']} ({e['type']}) {e['name']}")
        if dbs:
            print(f"        signatures: {dbs}")
        if e["go_terms"]:
            for g in e["go_terms"]:
                print(f"        maps to {g['id']} {g['name']}")
    print()
    print("  GO terms those entries carry that no fragment entry recovers:")
    if cons["go_terms_lost"]:
        for gid, v in sorted(cons["go_terms_lost"].items()):
            print(f"    {gid} {v['name']}  (only via {', '.join(v['from'])})")
    else:
        print("    none")
    print()
    print("  Do single-domain shikimate-kinase entries map to GO at all?")
    for acc, v in cons["shikimate_kinase_entry_go_mappings"].items():
        terms = ", ".join(f"{g['id']} {g['name']}" for g in v["go_terms"]) or "no GO mapping"
        print(f"    {acc} {v['name']}: {terms}")
    print()

    print("=" * 78)
    print("4. PRIOR ANNOTATION: what UniProt's deleted single-ORF entry asserted")
    print("=" * 78)
    prior = check_prior_annotation()
    out["prior_annotation"] = prior
    if not prior.get("available"):
        print(f"  archived record unavailable: {prior.get('reason')}")
    else:
        v = prior["latest_version"] or {}
        print(
            f"  {prior['accession']}: {prior['archived_versions']} archived versions;"
            f" latest is entry version {v.get('entry_version')} ({v.get('date')})"
        )
        print(f"  protein name: {prior['protein_name']}")
        print(f"  EC numbers on that entry: {', '.join(prior['ec_numbers']) or 'none'}")
        print(f"  UniPathway: {prior['unipathway'] or 'none'}")
        for c in prior["pathway_comments"]:
            print(f"  CC PATHWAY: {c}")
        print("  GO cross-references, with the route each came by:")
        for g in prior["go_cross_references"]:
            print(f"    {g['id']} {g['aspect']}:{g['name']}  [{g['source']}]")
        print("  GO now on the two live fragments (from their GOA files):")
        for acc, terms in prior["go_on_live_fragments_now"].items():
            print(f"    {acc}: {', '.join(terms) or 'none'}")
        gone = prior["prior_go_not_on_fragments_now"]
        print(
            f"  => terms the deleted entry had that neither fragment now carries:"
            f" {', '.join(gone) if gone else 'none'}"
        )
        gained = prior["fragment_go_not_on_prior_entry"]
        print(
            f"  => terms the fragments now carry that the deleted entry did not:"
            f" {', '.join(gained) if gained else 'none'}"
        )
    print()

    (HERE / "results.json").write_text(json.dumps(out, indent=2))
    print(f"wrote {HERE / 'results.json'}")


if __name__ == "__main__":
    main()
