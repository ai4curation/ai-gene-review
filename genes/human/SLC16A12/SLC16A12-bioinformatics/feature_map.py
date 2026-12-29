# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython>=1.83", "pyyaml>=6"]
# ///
"""Feature map of the canonical human MCT12 / SLC16A12 sequence (UniProtKB Q6ZSM3, 516 aa).

Everything is computed from records downloaded at run time (UniProt, AlphaFold DB, PDBe,
InterPro) and from one experimental structure of the paralog MCT1 (PDB 6LZ0, MCT1-basigin-2
with L-lactate). Nothing is hard-coded except:

* the accessions and the PDB id;
* the list of residues named in the MCT12 literature (LITERATURE_RESIDUES), which is input
  data: the script checks each against the real sequence in both candidate numberings and
  reports which numbering the paper must have used. A residue that fits neither is reported
  as unresolved, not fixed up.

Outputs (written next to this script):
  data/                    raw downloads (cached; delete to refetch)
  feature_map.yaml         segment- and site-level features in canonical numbering
  per_residue.tsv          one row per canonical residue (generated table)
  results.txt              the log printed below

Usage:  uv run feature_map.py
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import yaml
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import MMCIFParser, NeighborSearch, PDBParser
from Bio.SeqUtils import seq1

HERE = Path(__file__).parent
DATA = HERE / "data"
DATA.mkdir(exist_ok=True)

TARGET = "Q6ZSM3"   # human MCT12
PARALOG = "P53985"  # human MCT1 (template with experimental structures)
TEMPLATE_PDB = "6lz0"  # MCT1 / basigin-2 / L-lactate, cryo-EM
CONTACT_CUTOFF = 4.5   # angstrom, heavy atoms

# Residues as *named in the papers* (paper numbering unknown a priori). (paper, residue, aa, note)
LITERATURE_RESIDUES = [
    ("PMID:18304496", 215, "Q", "p.Q215X, nonsense, juvenile cataract family"),
    ("PMID:23578822", 407, "G", "p.G407S, age-related cataract patient, reduced creatine transport"),
    ("PMID:29088427", 158, "S", "p.Ser158Pro, age-related cataract, severe transport reduction"),
    ("PMID:29088427", 205, "G", "p.Gly205Val, severe reduction, not at oocyte membrane"),
    ("PMID:29088427", 395, "P", "p.Pro395Gln, severe transport reduction"),
    ("PMID:29088427", 453, "S", "p.Ser453Arg, severe reduction, not at oocyte membrane"),
    ("PMID:29088427", 406, "S", "p.Ser406Cys, reduced uptake in oocytes"),
    ("PMID:29088427", 60, "I", "p.Ile60Val, no uptake deficiency"),
    ("PMID:29088427", 76, "F", "p.Phe76Leu, no uptake deficiency"),
    ("PMID:29088427", 136, "T", "p.Thr136Met, no uptake deficiency"),
    ("PMID:29088427", 53, "A", "p.Ala53= (synonymous)"),
    ("PMID:29088427", 87, "T", "p.Thr87= (synonymous)"),
    ("PMID:29088427", 178, "I", "p.Ile178= (synonymous)"),
    ("PMID:29088427", 410, "A", "p.Ala410= (synonymous)"),
    ("PMID:32249133", 37, "R", "Arg37 to Ala, creatine efflux lost"),
    ("PMID:32249133", 65, "D", "Asp65 to Ala, creatine efflux reduced"),
    ("PMID:32249133", 299, "D", "Asp299 to Ala, creatine efflux reduced"),
]

# The 14 human SLC16 members (UniProtKB accessions; each is fetched and its gene name checked at run time)
SLC16_HUMAN = [
    ("SLC16A1", "P53985"), ("SLC16A2", "P36021"), ("SLC16A3", "O15427"), ("SLC16A4", "O15374"),
    ("SLC16A5", "O15375"), ("SLC16A6", "O15403"), ("SLC16A7", "O60669"), ("SLC16A8", "O95907"),
    ("SLC16A9", "Q7RTY1"), ("SLC16A10", "Q8TF71"), ("SLC16A11", "Q8NCK7"), ("SLC16A12", "Q6ZSM3"),
    ("SLC16A13", "Q7RTY0"), ("SLC16A14", "Q7RTX9"),
]

LOG: list[str] = []


def say(msg: str = "") -> None:
    print(msg)
    LOG.append(msg)


def fetch(url: str, name: str, binary: bool = False) -> Path | None:
    path = DATA / name
    if path.exists() and path.stat().st_size > 0:
        return path
    body = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "feature-map-script"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = resp.read()
            break
        except urllib.error.HTTPError as exc:
            if exc.code in (500, 502, 503, 504) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            say(f"  [fetch] {url} -> HTTP {exc.code}")
            return None
        except Exception as exc:  # network failure is reported, never papered over
            if attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            say(f"  [fetch] {url} -> {type(exc).__name__}: {exc}")
            return None
    path.write_bytes(body)
    return path


def uniprot(acc: str) -> dict:
    p = fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.json", f"{acc}.json")
    if p is None:
        sys.exit(f"cannot continue without the UniProt record for {acc}")
    return json.loads(p.read_text())


def gene_name(rec: dict) -> str:
    return rec["genes"][0]["geneName"]["value"]


def feats(rec: dict, ftype: str) -> list[dict]:
    out = []
    for f in rec["features"]:
        if f["type"] != ftype:
            continue
        loc = f["location"]
        out.append(
            {
                "start": loc["start"]["value"],
                "end": loc["end"]["value"],
                "description": f.get("description", ""),
                "evidence": sorted(
                    {
                        (e.get("evidenceCode", "") + ("|" + e["source"] + ":" + e["id"] if e.get("id") else ""))
                        for e in f.get("evidences", [])
                    }
                ),
                "alt": f.get("alternativeSequence", {}),
            }
        )
    return out


def align(a: str, b: str):
    al = PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -11
    al.extend_gap_score = -1
    al.mode = "global"
    al.end_gap_score = 0.0  # free end gaps: the termini differ in length
    best = al.align(a, b)[0]
    a2b: dict[int, int] = {}
    b2a: dict[int, int] = {}
    ident = 0
    n = 0
    for (a0, a1), (b0, b1) in zip(*best.aligned):
        for i, j in zip(range(a0, a1), range(b0, b1)):
            a2b[i + 1] = j + 1
            b2a[j + 1] = i + 1
            n += 1
            ident += a[i] == b[j]
    return a2b, b2a, ident, n, best.score


def main() -> None:
    say(f"# Feature map for {TARGET} (human MCT12 / SLC16A12)")
    rec = uniprot(TARGET)
    seq = rec["sequence"]["value"]
    L = len(seq)
    say(f"UniProt entry {rec['uniProtkbId']}, entry version {rec['entryAudit']['entryVersion']}, "
        f"sequence version {rec['entryAudit']['sequenceVersion']}, length {L}")

    # ---------------------------------------------------------------- topology
    tm = feats(rec, "Transmembrane")
    topo = feats(rec, "Topological domain")
    say(f"\n## Topology (UniProt; evidence {sorted({e for t in tm for e in t['evidence']})})")
    say(f"UniProt annotates {len(tm)} helical TM segments and {len(topo)} topological domains "
        f"(only the two termini carry a side).")
    for i, t in enumerate(tm, 1):
        say(f"  TM{i:<2} {t['start']:>3}-{t['end']:<3} {seq[t['start']-1:t['end']]}")
    for t in topo:
        say(f"  {t['description']:<12} {t['start']}-{t['end']}")
    # loops between TMs: side inferred by alternation from the cytoplasmic N-terminus
    segments = []
    side = "cytoplasmic"
    prev_end = 0
    for i, t in enumerate(tm, 1):
        if t["start"] - 1 > prev_end:
            name = "N-terminal tail" if i == 1 else f"loop TM{i-1}-TM{i}"
            segments.append({"name": name, "start": prev_end + 1, "end": t["start"] - 1, "kind": "loop",
                             "side": side, "side_basis": "UniProt" if i == 1 else "alternation from cytoplasmic N-terminus"})
        segments.append({"name": f"TM{i}", "start": t["start"], "end": t["end"], "kind": "transmembrane",
                         "side": "membrane", "side_basis": "UniProt ECO:0000255 prediction"})
        side = "extracellular" if side == "cytoplasmic" else "cytoplasmic"
        prev_end = t["end"]
    segments.append({"name": "C-terminal tail", "start": prev_end + 1, "end": L, "kind": "loop",
                     "side": side, "side_basis": "UniProt"})
    say("  Loops (side inferred by alternation; long TM6-TM7 loop is the cytoplasmic MFS linker):")
    for s in segments:
        if s["kind"] == "loop":
            say(f"    {s['name']:<16} {s['start']:>3}-{s['end']:<3} ({s['end']-s['start']+1:>2} aa) {s['side']}")
    signal = feats(rec, "Signal") + feats(rec, "Transit peptide")
    say(f"  Signal / transit peptide features in UniProt: {len(signal)} (none expected for an MFS carrier)")

    # ------------------------------------------------------- alternative start
    say("\n## Initiator methionine and literature numbering")
    cautions = [c for c in rec.get("comments", []) if c["commentType"] == "CAUTION"]
    for c in cautions:
        say("  UniProt CAUTION: " + " ".join(t["value"] for t in c["texts"]))
    mets = [i + 1 for i, a in enumerate(seq[:60]) if a == "M"]
    say(f"  Methionines in the first 60 residues of the canonical sequence: {mets}")
    say("  Check of residues named in the literature against the canonical sequence:")
    lit_rows = []
    offsets_seen = set()
    for pmid, pos, aa, note in LITERATURE_RESIDUES:
        fits = []
        for m in mets:
            off = m - 1
            if pos + off <= L and seq[pos + off - 1] == aa:
                fits.append(off)
        direct = seq[pos - 1] == aa
        lit_rows.append({"paper": pmid, "as_reported": f"{aa}{pos}", "note": note,
                         "canonical_residue_at_reported_number": f"{seq[pos-1]}{pos}",
                         "offsets_that_fit": fits})
        offsets_seen.add(tuple(fits))
        say(f"    {pmid} {aa}{pos:<4} canonical residue {pos} is {seq[pos-1]} "
            f"({'match' if direct else 'MISMATCH'}); start-Met offsets that fit: {fits}  [{note}]")
    by_paper: dict[str, set[int]] = {}
    for r in lit_rows:
        cur = set(r["offsets_that_fit"])
        by_paper[r["paper"]] = by_paper[r["paper"]] & cur if r["paper"] in by_paper else cur
    paper_offset: dict[str, int | None] = {}
    for paper, offs in by_paper.items():
        nres = sum(1 for r in lit_rows if r["paper"] == paper)
        if len(offs) == 1:
            paper_offset[paper] = next(iter(offs))
            verdict = f"offset {paper_offset[paper]} (numbered from Met-{paper_offset[paper]+1}; a {L-paper_offset[paper]}-residue protein)"
        elif 30 in offs and nres == 1:
            # a single residue can fit by chance at more than one start; report, do not choose silently
            paper_offset[paper] = None
            verdict = f"ambiguous on this residue alone: offsets {sorted(offs)} fit"
        else:
            paper_offset[paper] = None
            verdict = f"unresolved: offsets {sorted(offs)}"
        say(f"  {paper}: {nres} residue(s) -> {verdict}")
    for r in lit_rows:
        off = paper_offset[r["paper"]]
        r["offset"] = off
        if off is not None:
            p_ = int(r["as_reported"][1:]) + off
            r["canonical"] = f"{seq[p_-1]}{p_}"
    offs_used = sorted({o for o in paper_offset.values() if o is not None})
    say(f"  Offsets in use across the literature: {offs_used}. Numbering is PAPER-SPECIFIC: "
        f"never convert a literature residue without checking which start the paper used.")
    lit_offset = 30 if 30 in offs_used else None

    # -------------------------------------------------- UniProt variants/mutagenesis
    say("\n## UniProt natural variants and mutagenesis (canonical numbering)")
    sites = []
    for ftype in ("Natural variant", "Mutagenesis"):
        for f in feats(rec, ftype):
            alt = f["alt"]
            change = ""
            if alt.get("originalSequence") is not None:
                change = f"{alt.get('originalSequence','')}>{','.join(alt.get('alternativeSequences', []))}"
            sites.append({"type": ftype, "start": f["start"], "end": f["end"], "change": change,
                          "description": f["description"], "evidence": f["evidence"]})
            say(f"  {ftype:<15} {f['start']}-{f['end']} {change:<6} {f['description']}")

    # ------------------------------------------------------------- domains
    say("\n## Domain / family signatures (InterPro API)")
    domains = []
    p = fetch(f"https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{TARGET}?page_size=100", "interpro.json")
    if p:
        for r in json.loads(p.read_text())["results"]:
            m = r["metadata"]
            for prot in r["proteins"]:
                for loc in prot["entry_protein_locations"]:
                    for fr in loc["fragments"]:
                        domains.append({"accession": m["accession"], "database": m["source_database"],
                                        "name": m["name"], "start": fr["start"], "end": fr["end"]})
        for d in sorted(domains, key=lambda d: (d["database"], d["start"])):
            say(f"  {d['database']:<11} {d['accession']:<18} {d['start']:>3}-{d['end']:<3} {d['name']}")
    else:
        say("  InterPro not reachable; domains not listed.")

    # ---------------------------------------------------------- structures
    say("\n## Experimental structures (PDBe SIFTS best_structures)")
    pdb_target = None
    p = fetch(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{TARGET}", "pdbe_best_structures.json")
    if p is None:
        say(f"  PDBe returns no entry for {TARGET}: no experimental structure of MCT12 found "
            f"(HTTP error above; a 404 is PDBe's 'no data' answer).")
        pdb_target = []
    else:
        pdb_target = json.loads(p.read_text()).get(TARGET, [])
        for x in pdb_target:
            say(f"  {x['pdb_id']} chain {x['chain_id']} {x['unp_start']}-{x['unp_end']} {x['experimental_method']} {x['resolution']}")
    xrefs_pdb = [x["id"] for x in rec.get("uniProtKBCrossReferences", []) if x["database"] == "PDB"]
    say(f"  UniProt PDB cross-references on {TARGET}: {xrefs_pdb if xrefs_pdb else 'none'}")

    say("\n## AlphaFold DB model")
    plddt: dict[int, float] = {}
    af_meta = {}
    p = fetch(f"https://alphafold.ebi.ac.uk/api/prediction/{TARGET}", "alphafold_api.json")
    if p:
        meta = json.loads(p.read_text())[0]
        af_meta = {k: meta.get(k) for k in ("entryId", "latestVersion", "modelCreatedDate", "uniprotStart",
                                              "uniprotEnd", "globalMetricValue", "pdbUrl")}
        say(f"  {af_meta}")
        pp = fetch(meta["pdbUrl"], Path(meta["pdbUrl"]).name)
        if pp:
            st = PDBParser(QUIET=True).get_structure("af", str(pp))
            for res in st[0].get_residues():
                plddt[res.id[1]] = res["CA"].get_bfactor()
            assert len(plddt) == L, "AlphaFold model length differs from the canonical sequence"
            say(f"  Covers residues {min(plddt)}-{max(plddt)} of {L} (full length).")
            for s in segments:
                vals = [plddt[i] for i in range(s["start"], s["end"] + 1)]
                s["mean_plddt"] = round(sum(vals) / len(vals), 1)
            tmv = [plddt[i] for s in segments if s["kind"] == "transmembrane" for i in range(s["start"], s["end"] + 1)]
            say(f"  Mean pLDDT: all {sum(plddt.values())/L:.1f}; TM helices {sum(tmv)/len(tmv):.1f}")
            for s in segments:
                say(f"    {s['name']:<16} {s['start']:>3}-{s['end']:<3} mean pLDDT {s['mean_plddt']}")
            low = [i for i in range(1, L + 1) if plddt[i] < 50]
            runs = []
            for i in low:
                if runs and i == runs[-1][1] + 1:
                    runs[-1][1] = i
                else:
                    runs.append([i, i])
            say(f"  Very-low-confidence runs (pLDDT < 50, >= 5 aa): {[r for r in runs if r[1]-r[0] >= 4]}")
    else:
        say("  AlphaFold DB not reachable.")

    # ------------------------------------------------ homology to MCT1 (6LZ0)
    say(f"\n## Mapping from the paralog MCT1 ({PARALOG}) and its structure {TEMPLATE_PDB.upper()}")
    prec = uniprot(PARALOG)
    pseq = prec["sequence"]["value"]
    t2p, p2t, ident, ncol, score = align(seq, pseq)
    say(f"  Global pairwise alignment (BLOSUM62, gap -11/-1, free end gaps): {ident}/{ncol} identical "
        f"aligned columns ({100*ident/ncol:.1f}%), score {score:.0f}.")
    ptm = feats(prec, "Transmembrane")
    conc = []
    for i, (a, b) in enumerate(zip(tm, ptm), 1):
        mapped = {t2p[r] for r in range(a["start"], a["end"] + 1) if r in t2p}
        ov = len(mapped & set(range(b["start"], b["end"] + 1)))
        conc.append(ov)
        say(f"    TM{i:<2} MCT12 {a['start']}-{a['end']} <-> MCT1 {b['start']}-{b['end']}: {ov} aligned residues inside the MCT1 helix")
    say(f"  TM-helix concordance: {sum(1 for c in conc if c >= 10)}/{len(conc)} helices with >= 10 residues co-aligned "
        f"(sanity check on a ~{100*ident/ncol:.0f}%-identity alignment; treat single-residue equivalences as approximate).")

    homology_sites = []
    # (a) MCT1 sites annotated in UniProt
    for ftype in ("Binding site", "Site", "Mutagenesis"):
        for f in feats(prec, ftype):
            if f["start"] != f["end"]:
                continue
            pos = f["start"]
            tpos = p2t.get(pos)
            homology_sites.append({"source": f"UniProt {PARALOG} {ftype}", "mct1": f"{pseq[pos-1]}{pos}",
                                   "mct12": f"{seq[tpos-1]}{tpos}" if tpos else None,
                                   "description": f["description"][:140]})
    # (b) contacts in the experimental MCT1-basigin-lactate structure
    contact_sites = []
    cif = fetch(f"https://files.rcsb.org/download/{TEMPLATE_PDB}.cif", f"{TEMPLATE_PDB}.cif")
    sifts = fetch(f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{TEMPLATE_PDB}", f"{TEMPLATE_PDB}_sifts.json")
    if cif and sifts:
        mp = json.loads(sifts.read_text())[TEMPLATE_PDB]["UniProt"]
        chain_of = {}
        for acc, d in mp.items():
            for m in d["mappings"]:
                chain_of.setdefault(m["chain_id"], (acc, d.get("identifier", ""), m))
        say(f"  {TEMPLATE_PDB.upper()} chains (SIFTS): " + ", ".join(f"{c}={v[0]} ({v[1]})" for c, v in sorted(chain_of.items())))
        st = MMCIFParser(QUIET=True).get_structure("t", str(cif))
        model = st[0]
        mct1_chains = [c for c, v in chain_of.items() if v[0] == PARALOG]
        partner_chains = [c for c, v in chain_of.items() if v[0] != PARALOG]
        ch = model[mct1_chains[0]]
        # confirm author numbering equals UniProt numbering before using it
        mism = sum(1 for r in ch if r.id[0] == " " and r.id[1] <= len(pseq)
                   and seq1(r.get_resname()) != pseq[r.id[1] - 1])
        nres = sum(1 for r in ch if r.id[0] == " ")
        say(f"  MCT1 chain {ch.id}: {nres} modelled residues, {mism} disagree with UniProt numbering "
            f"({'author numbering = UniProt numbering' if mism == 0 else 'NUMBERING DIFFERS: contacts not mapped'}).")
        if mism == 0:
            prot_atoms = [a for r in ch if r.id[0] == " " for a in r if a.element != "H"]
            ns = NeighborSearch(prot_atoms)
            ligands = {}
            for c in model:
                for r in c:
                    if r.id[0].startswith("H_"):
                        ligands.setdefault(r.get_resname(), []).append(r)
            say(f"  Hetero groups in the model: { {k: len(v) for k, v in ligands.items()} }")
            def near(atoms):
                out = set()
                for a in atoms:
                    for b in ns.search(a.coord, CONTACT_CUTOFF):
                        out.add(b.get_parent().id[1])
                return sorted(out)
            for lig, rs in ligands.items():
                res = near([a for r in rs for a in r if a.element != "H"])
                contact_sites.append({"kind": f"within {CONTACT_CUTOFF} A of ligand {lig}", "mct1": res})
            for pc in partner_chains:
                res = near([a for r in model[pc] if r.id[0] == " " for a in r if a.element != "H"])
                contact_sites.append({"kind": f"within {CONTACT_CUTOFF} A of chain {pc} ({chain_of[pc][0]} {chain_of[pc][1]})", "mct1": res})
            for cs in contact_sites:
                pairs = []
                for pos in cs["mct1"]:
                    tpos = p2t.get(pos)
                    pairs.append({"mct1": f"{pseq[pos-1]}{pos}", "mct12": f"{seq[tpos-1]}{tpos}" if tpos else None,
                                  "identical": bool(tpos and seq[tpos-1] == pseq[pos-1])})
                cs["pairs"] = pairs
                del cs["mct1"]
                nid = sum(p["identical"] for p in pairs)
                say(f"  {cs['kind']}: {len(pairs)} MCT1 residues, {nid} identical in MCT12")
                say("     " + " ".join(f"{p['mct1']}>{p['mct12']}" for p in pairs))
    else:
        say("  Template structure or SIFTS mapping not reachable; contact mapping skipped.")
    say("  MCT1 single-residue sites annotated in UniProt, mapped onto MCT12:")
    for h in homology_sites:
        say(f"    {h['source']:<28} {h['mct1']:<6} -> {h['mct12']}  {h['description']}")

    # (c) what every human SLC16 member has at the MCT1 substrate/proton-coupling positions
    say("  Human SLC16 members at the MCT1 lactate-site positions (each aligned pairwise to MCT1):")
    key_pos = sorted({f["start"] for f in feats(prec, "Binding site") if f["start"] == f["end"]})
    say("    " + "member".ljust(22) + " ".join(f"{pseq[k-1]}{k}".ljust(6) for k in key_pos) + " id%")
    family_table = []
    for sym, acc in SLC16_HUMAN:
        if acc == PARALOG:
            mseq, m2p = pseq, {i: i for i in range(1, len(pseq) + 1)}
            pid = 100.0
            p2m = m2p
        else:
            mrec = uniprot(acc)
            assert gene_name(mrec) == sym, f"{acc} is {gene_name(mrec)}, not {sym}"
            mseq = mrec["sequence"]["value"]
            m2p, p2m, idn, nc, _ = align(mseq, pseq)
            pid = 100 * idn / nc
        row = {"gene": sym, "accession": acc, "identity_to_mct1": round(pid, 1)}
        cells = []
        for k in key_pos:
            q = p2m.get(k)
            row[f"mct1_{pseq[k-1]}{k}"] = f"{mseq[q-1]}{q}" if q else None
            cells.append((f"{mseq[q-1]}{q}" if q else "-").ljust(6))
        family_table.append(row)
        say("    " + f"{sym} ({acc})".ljust(22) + " ".join(cells) + f" {pid:.0f}")

    # MCT12 mutagenesis sites seen from the MCT1 side
    say("  MCT12 functional residues (UniProt mutagenesis/variants) and their MCT1 equivalents:")
    for s in sites:
        if s["start"] == s["end"]:
            q = t2p.get(s["start"])
            s["mct1_equivalent"] = f"{pseq[q-1]}{q}" if q else None
            say(f"    {seq[s['start']-1]}{s['start']} -> MCT1 {s['mct1_equivalent']}")

    # ---------------------------------------------------------------- outputs
    seg_of = {}
    for s in segments:
        for i in range(s["start"], s["end"] + 1):
            seg_of[i] = s
    site_notes: dict[int, list[str]] = {}
    for s in sites:
        if s["start"] == s["end"]:
            site_notes.setdefault(s["start"], []).append(f"{s['type']}: {s['change']}")
        else:
            site_notes.setdefault(s["start"], []).append(f"{s['type']} start ({s['start']}-{s['end']})")
    for cs in contact_sites:
        for pr in cs["pairs"]:
            if pr["mct12"]:
                site_notes.setdefault(int(pr["mct12"][1:]), []).append(f"MCT1 {pr['mct1']} {cs['kind']}")
    with open(HERE / "per_residue.tsv", "w") as fh:
        fh.write("canonical_pos\taa\tmet31_numbering_pos\tsegment\tside\tplddt\tmct1_equivalent\tnotes\n")
        for i in range(1, L + 1):
            s = seg_of[i]
            lit = i - lit_offset if (lit_offset is not None and i - lit_offset >= 1) else ""
            q = t2p.get(i)
            fh.write(f"{i}\t{seq[i-1]}\t{lit}\t{s['name']}\t{s['side']}\t{plddt.get(i, '')}\t"
                     f"{(pseq[q-1] + str(q)) if q else ''}\t{'; '.join(site_notes.get(i, []))}\n")
    out = {
        "protein": {"accession": f"UniProtKB:{TARGET}", "entry_name": rec["uniProtkbId"], "length": L,
                    "sequence_version": rec["entryAudit"]["sequenceVersion"],
                    "uniprot_entry_version": rec["entryAudit"]["entryVersion"]},
        "numbering": {"canonical_start": "Met-1", "alternative_start_offset": lit_offset,
                      "alternative_protein_length": (L - lit_offset) if lit_offset is not None else None,
                      "rule": "paper-specific; canonical = reported + that paper's offset (see literature_residues)",
                      "offset_by_paper": paper_offset,
                      "literature_residues": lit_rows},
        "segments": segments,
        "signal_or_transit_peptide": signal,
        "domains": sorted(domains, key=lambda d: (d["database"], d["start"])),
        "uniprot_sites": sites,
        "experimental_structures": pdb_target,
        "alphafold": {**af_meta, "coverage": f"1-{L}" if plddt else None},
        "paralog_mapping": {"paralog": f"UniProtKB:{PARALOG}", "template_pdb": TEMPLATE_PDB,
                            "identity_aligned_columns": round(100 * ident / ncol, 1),
                            "tm_helices_coaligned": f"{sum(1 for c in conc if c >= 10)}/{len(conc)}",
                            "contact_cutoff_angstrom": CONTACT_CUTOFF,
                            "structure_contacts": contact_sites, "uniprot_sites": homology_sites,
                            "family_at_mct1_lactate_site": family_table},
    }
    (HERE / "feature_map.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=110, allow_unicode=True))
    (HERE / "results.txt").write_text("\n".join(LOG) + "\n")
    say("\nWrote feature_map.yaml, per_residue.tsv, results.txt")


if __name__ == "__main__":
    main()
