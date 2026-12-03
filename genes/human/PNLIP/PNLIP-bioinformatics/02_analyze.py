#!/usr/bin/env python3
"""Place PNLIP variants on the protein and compute structural / conservation / population context.

Inputs (data/, from 01_fetch_data.py) and literature_variants.yaml.
Outputs (committed, all derived):
  output/variant_table.tsv      one row per literature variant
  output/residue_features.tsv   one row per canonical residue
  output/clinvar_summary.tsv    ClinVar records with a protein consequence
  output/gnomad_plof.tsv        gnomAD v4 predicted loss-of-function variants
  output/summary.json           headline numbers quoted in RESULTS.md

All residue numbers are UniProt P16233 precursor numbering unless a column says "pdb".
The "pdb"/classical numbering (Ser152, Asp176, His263, lid Cys237-Cys261) is read from the
residue ids of PDB 1N8S, including insertion codes; it is NOT a constant offset from the
precursor numbering (16 for the first residues, 17 for most), so it is looked up, never computed.
Nothing is hardcoded as a result: a quantity that cannot be computed is written as NA.
"""
from __future__ import annotations

import csv
import json
import math
import re
import warnings
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import yaml
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import PDBParser, PPBuilder, ShrakeRupley, Superimposer
from Bio.PDB.Polypeptide import three_to_index, index_to_one
from Bio.Seq import Seq

warnings.filterwarnings("ignore")
HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "output"
ACC = "P16233"
ORTHOLOGS = ["P27657", "Q6P8U6", "O88354", "P00591", "P29183", "Q64425", "P50903", "Q02157"]
PARALOGS = ["P54315", "P54317", "Q17RR3", "P06858", "P11150", "Q9Y5X9"]

# Tien et al. 2013 theoretical max ASA (A^2), for relative accessibility
MAX_ASA = dict(A=129, R=274, N=195, D=193, C=167, Q=225, E=223, G=104, H=224, I=197, L=201,
               K=236, M=224, F=240, P=159, S=155, T=172, W=285, Y=263, V=174)
# side-chain volumes (A^3), Zamyatnin 1972
VOLUME = dict(A=88.6, R=173.4, N=114.1, D=111.1, C=108.5, Q=143.8, E=138.4, G=60.1, H=153.2,
              I=166.7, L=166.7, K=168.6, M=162.9, F=189.9, P=112.7, S=89.0, T=116.1, W=227.8,
              Y=193.6, V=140.0)


def read_fasta(acc: str) -> str:
    return str(next(SeqIO.parse(DATA / f"{acc}.fasta", "fasta")).seq)


def aligner() -> PairwiseAligner:
    a = PairwiseAligner()
    a.substitution_matrix = substitution_matrices.load("BLOSUM62")
    a.open_gap_score, a.extend_gap_score = -10, -0.5
    a.mode = "global"
    return a


def map_to_query(query: str, other: str) -> dict[int, str]:
    """1-based query position -> aligned residue of `other` ('-' for a gap)."""
    aln = aligner().align(query, other)[0]
    out = {i + 1: "-" for i in range(len(query))}
    for (qs, qe), (os_, oe) in zip(*aln.aligned):
        for k in range(qe - qs):
            out[qs + k + 1] = other[os_ + k]
    return out


def chain_to_uniprot(chain, canonical: str) -> dict[int, object]:
    """Map a PDB chain's observed residues to canonical positions by sequence alignment."""
    residues = [r for r in chain if r.id[0] == " " and "CA" in r]
    seq = "".join(index_to_one(three_to_index(r.get_resname())) for r in residues)
    aln = aligner().align(canonical, seq)[0]
    mapping = {}
    for (qs, qe), (os_, oe) in zip(*aln.aligned):
        for k in range(qe - qs):
            mapping[qs + k + 1] = residues[os_ + k]
    return mapping


def rel_sasa(residue) -> float:
    aa = index_to_one(three_to_index(residue.get_resname()))
    return round(residue.sasa / MAX_ASA[aa], 3)


def min_dist(res, coords: np.ndarray) -> float:
    if coords is None or len(coords) == 0:
        return float("nan")
    a = np.array([at.coord for at in res if at.element != "H"])
    d = np.sqrt(((a[:, None, :] - coords[None, :, :]) ** 2).sum(-1))
    return round(float(d.min()), 2)


def phi_psi(chain) -> dict[int, tuple[float, float]]:
    out = {}
    for pp in PPBuilder().build_peptides(chain):
        for res, (phi, psi) in zip(pp, pp.get_phi_psi_list()):
            out[res.id[1]] = (
                None if phi is None else round(math.degrees(phi), 0),
                None if psi is None else round(math.degrees(psi), 0),
            )
    return out


def fmt(x) -> str:
    if x is None:
        return "NA"
    if isinstance(x, float):
        return "NA" if math.isnan(x) else f"{x:g}"
    return str(x)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    summary: dict = {}
    canon = read_fasta(ACC)
    up = json.loads((DATA / f"{ACC}.json").read_text())
    assert up["sequence"]["value"] == canon
    summary["canonical_length"] = len(canon)
    summary["uniprot_entry_version"] = up["entryAudit"]["entryVersion"]
    summary["uniprot_sequence_version"] = up["entryAudit"]["sequenceVersion"]

    # ---- UniProt features -------------------------------------------------------------
    feats = defaultdict(list)
    disulfide_partner = {}
    for f in up["features"]:
        s, e = f["location"]["start"]["value"], f["location"]["end"]["value"]
        t = f["type"]
        if t == "Disulfide bond":
            disulfide_partner[s], disulfide_partner[e] = e, s
            feats[s].append(f"disulfide Cys{s}-Cys{e}")
            feats[e].append(f"disulfide Cys{s}-Cys{e}")
        elif t in ("Active site", "Binding site", "Glycosylation", "Site"):
            lig = f.get("ligand", {}).get("name", "")
            for p in range(s, e + 1):
                feats[p].append(f"{t}{': ' + lig if lig else ''}{': ' + f['description'] if f.get('description') else ''}")
    signal = next(f for f in up["features"] if f["type"] == "Signal")
    sig_end = signal["location"]["end"]["value"]
    plat = next(f for f in up["features"] if f["type"] == "Domain")
    plat_s, plat_e = plat["location"]["start"]["value"], plat["location"]["end"]["value"]
    triad = sorted(f["location"]["start"]["value"] for f in up["features"] if f["type"] == "Active site")
    ca_ligands = sorted(f["location"]["start"]["value"] for f in up["features"]
                        if f["type"] == "Binding site" and "Ca" in f.get("ligand", {}).get("name", ""))
    summary.update(signal_peptide=f"1-{sig_end}", plat_domain=f"{plat_s}-{plat_e}", catalytic_triad=triad,
                   catalytic_triad_residues="".join(canon[p - 1] for p in triad),
                   calcium_ligands=ca_ligands,
                   disulfides=sorted({tuple(sorted(x)) for x in disulfide_partner.items()}))

    # ---- structures -------------------------------------------------------------------
    parser = PDBParser(QUIET=True)
    sr = ShrakeRupley()

    def load(name, lipase_chain, colipase_chain=None, ligands=()):
        model = parser.get_structure(name, DATA / f"{name}.pdb")[0]
        lip = model[lipase_chain]
        mapping = chain_to_uniprot(lip, canon)
        offs = Counter(int(p - r.id[1]) for p, r in mapping.items())
        # SASA of the lipase chain alone (protein atoms only)
        lip_only = lip.copy()
        for r in list(lip_only):
            if r.id[0] != " ":
                lip_only.detach_child(r.id)
        sr.compute(lip_only, level="R")
        sasa = {r.id[1]: rel_sasa(r) for r in lip_only if r.get_resname() in
                {"ALA","ARG","ASN","ASP","CYS","GLN","GLU","GLY","HIS","ILE","LEU","LYS","MET","PHE","PRO","SER","THR","TRP","TYR","VAL"}}
        col = None
        if colipase_chain:
            col = np.array([a.coord for r in model[colipase_chain] if r.id[0] == " " for a in r])
        lig = {}
        for ch in model:
            for r in ch:
                if r.id[0].startswith("H_") and r.get_resname().strip() in ligands:
                    lig.setdefault(r.get_resname().strip(), []).extend(a.coord for a in r)
        lig = {k: np.array(v) for k, v in lig.items()}
        return dict(model=model, lip=lip, map=mapping, offset=offs, sasa=sasa, col=col, lig=lig,
                    phipsi=phi_psi(lip))

    closed = load("1N8S", "A", "C", ligands=("CA",))
    opened = load("1LPB", "B", "A", ligands=("CA", "MUP"))
    opened_a = load("1LPA", "B", "A", ligands=("CA", "PLC"))
    afm = parser.get_structure("AF", DATA / "AF-model.pdb")[0]["A"]
    sr.compute(afm, level="R")
    af_plddt = {r.id[1]: round(r["CA"].get_bfactor(), 1) for r in afm}
    af_sasa = {r.id[1]: rel_sasa(r) for r in afm}
    summary["pdb_numbering_offset"] = {n: dict(s["offset"]) for n, s in
                                       (("1N8S", closed), ("1LPB", opened), ("1LPA", opened_a))}
    summary["pdb_observed_residues"] = {n: len(s["map"]) for n, s in
                                        (("1N8S", closed), ("1LPB", opened), ("1LPA", opened_a))}
    summary["ligands_found"] = {n: {k: len(v) for k, v in s["lig"].items()} for n, s in
                                (("1N8S", closed), ("1LPB", opened), ("1LPA", opened_a))}

    # closed -> open displacement: superpose on CA atoms that are present in both, iteratively
    # dropping movers (>2 A) so the fit is on the rigid core, then report per-residue CA shift.
    common = sorted(set(closed["map"]) & set(opened["map"]))
    core = [p for p in common if p < plat_s]
    sup = Superimposer()
    for _ in range(5):
        sup.set_atoms([closed["map"][p]["CA"] for p in core], [opened["map"][p]["CA"] for p in core])
        rot, tran = sup.rotran
        shift = {p: float(np.linalg.norm(closed["map"][p]["CA"].coord - (opened["map"][p]["CA"].coord @ rot + tran)))
                 for p in common}
        new_core = [p for p in core if shift[p] <= 2.0]
        if len(new_core) == len(core):
            break
        core = new_core
    summary["closed_open_core_rmsd"] = round(float(sup.rms), 2)
    summary["closed_open_core_size"] = len(core)
    movers = [p for p in common if p < plat_s and shift[p] > 3.0]

    def pdbnum(p: int) -> str:
        r = closed["map"].get(p)
        return f"{r.id[1]}{r.id[2].strip()}" if r is not None else "NA"

    summary["pdb_numbering_of_key_residues"] = {f"{canon[p - 1]}{p}": f"{canon[p - 1]}{pdbnum(p)}"
                                                for p in [*triad, *ca_ligands, *sorted(disulfide_partner)]}

    def segments(pos):
        segs, start, prev = [], None, None
        for p in sorted(pos):
            if start is None:
                start = prev = p
            elif p - prev <= 2:
                prev = p
            else:
                segs.append((start, prev)); start = prev = p
        if start is not None:
            segs.append((start, prev))
        return segs

    mover_segments = [(a, b, round(max(shift[p] for p in range(a, b + 1) if p in shift), 1))
                      for a, b in segments(movers) if b - a >= 2]
    summary["segments_moving_gt3A_on_opening_Ndomain"] = [
        dict(start=a, end=b, pdb=f"{pdbnum(a)}-{pdbnum(b)}", max_ca_shift=m) for a, b, m in mover_segments]
    # C-terminal domain rigid-body shift relative to the N-domain core
    cshift = [shift[p] for p in common if p >= plat_s]
    summary["plat_domain_median_ca_shift_on_opening"] = round(float(np.median(cshift)), 1)

    def element(p: int) -> str:
        if p <= sig_end:
            return "signal peptide"
        tags = []
        tags.append("C-terminal PLAT domain" if p >= plat_s else "N-terminal alpha/beta-hydrolase domain")
        for a, b, m in mover_segments:
            if a <= p <= b:
                tags.append(f"segment that moves on lid opening ({a}-{b})")
        return "; ".join(tags)

    ser_og = {n: s["map"][triad[0]]["OG"].coord[None, :] for n, s in (("closed", closed), ("open", opened))}
    triad_atoms_open = np.array([a.coord for p in triad for a in opened["map"][p]])
    triad_atoms_closed = np.array([a.coord for p in triad for a in closed["map"][p]])

    # ---- conservation -----------------------------------------------------------------
    orth = {a: map_to_query(canon, read_fasta(a)) for a in ORTHOLOGS}
    para = {a: map_to_query(canon, read_fasta(a)) for a in PARALOGS}
    summary["pairwise_identity_to_human_PNLIP"] = {
        a: round(sum(m[i + 1] == canon[i] for i in range(len(canon))) / len(canon), 3)
        for a, m in {**orth, **para}.items()}

    # ---- AlphaMissense ----------------------------------------------------------------
    am = {}
    with open(DATA / "alphamissense.csv") as fh:
        for row in csv.DictReader(fh):
            am[row["protein_variant"]] = (float(row["am_pathogenicity"]), row["am_class"])
    am_mean = {}
    for p in range(1, len(canon) + 1):
        v = [s for k, (s, _) in am.items() if int(k[1:-1]) == p]
        am_mean[p] = round(sum(v) / len(v), 3) if v else float("nan")

    # ---- per-residue table ------------------------------------------------------------
    col_if_open, col_if_closed = [], []
    with open(OUT / "residue_features.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["pos", "pdb_pos", "aa", "element", "uniprot_features", "rsa_closed_1N8S", "rsa_open_1LPB",
                    "rsa_alphafold", "plddt", "ca_shift_closed_to_open", "dist_Ser169_OG_closed", "dist_Ser169_OG_open",
                    "dist_inhibitor_MUP_open", "dist_Ca_open", "dist_colipase_closed", "dist_colipase_open",
                    "ortholog_identity", "paralog_identity", "ortholog_residues", "paralog_residues",
                    "alphamissense_mean"])
        for p in range(1, len(canon) + 1):
            rc, ro = closed["map"].get(p), opened["map"].get(p)
            dco = min_dist(ro, opened["col"]) if ro else float("nan")
            dcc = min_dist(rc, closed["col"]) if rc else float("nan")
            if ro and dco <= 4.0:
                col_if_open.append(p)
            if rc and dcc <= 4.0:
                col_if_closed.append(p)
            ores = "".join(orth[a][p] for a in ORTHOLOGS)
            pres = "".join(para[a][p] for a in PARALOGS)
            w.writerow([p, pdbnum(p) if p > sig_end else "", canon[p - 1], element(p), " | ".join(feats.get(p, [])),
                        fmt(closed["sasa"].get(rc.id[1]) if rc else None), fmt(opened["sasa"].get(ro.id[1]) if ro else None),
                        fmt(af_sasa.get(p)), fmt(af_plddt.get(p)), fmt(round(shift[p], 2) if p in shift else None),
                        fmt(min_dist(rc, ser_og["closed"]) if rc else None), fmt(min_dist(ro, ser_og["open"]) if ro else None),
                        fmt(min_dist(ro, opened["lig"].get("MUP")) if ro else None),
                        fmt(min_dist(ro, opened["lig"].get("CA")) if ro else None), fmt(dcc), fmt(dco),
                        fmt(round(sum(c == canon[p - 1] for c in ores) / len(ores), 2)),
                        fmt(round(sum(c == canon[p - 1] for c in pres) / len(pres), 2)), ores, pres, fmt(am_mean[p])])
    summary["colipase_interface_residues_open_1LPB_le4A"] = col_if_open
    summary["colipase_interface_residues_closed_1N8S_le4A"] = col_if_closed
    summary["colipase_interface_lid_contacts_open_only"] = [p for p in col_if_open if p < plat_s]
    site = [p for p in range(1, len(canon) + 1) if opened["map"].get(p) is not None and "MUP" in opened["lig"]
            and min_dist(opened["map"][p], opened["lig"]["MUP"]) <= 4.0]
    summary["residues_within_4A_of_bound_inhibitor_MUP_1LPB"] = [f"{canon[p - 1]}{p}" for p in site]
    # how exposed is the catalytic serine in each state
    summary["Ser169_rsa"] = dict(closed=closed["sasa"].get(closed["map"][triad[0]].id[1]),
                                 open=opened["sasa"].get(opened["map"][triad[0]].id[1]))

    # ---- cDNA numbering check ----------------------------------------------------------
    gb = SeqIO.read(DATA / "NM_000936.gb", "genbank")
    cds = next(f for f in gb.features if f.type == "CDS")
    cds_seq = cds.extract(gb.seq)
    assert str(cds_seq.translate(to_stop=True)) == canon, "RefSeq CDS does not translate to the canonical sequence"
    cds_start = int(cds.location.start)
    exons = sorted((int(f.location.start), int(f.location.end)) for f in gb.features if f.type == "exon")
    last_junction_cds = exons[-1][0] - cds_start  # 0-based CDS coordinate of the last exon's first base
    summary["refseq"] = dict(id=gb.id, cds_length=len(cds_seq), n_exons=len(exons),
                             last_exon_junction_after_cds_nt=last_junction_cds,
                             last_exon_first_codon=last_junction_cds // 3 + 1)

    def exon_of(cds_pos1: int) -> int:
        g = cds_start + cds_pos1 - 1
        return next(i + 1 for i, (s, e) in enumerate(exons) if s <= g < e)

    def apply_cdna(cdna: str):
        m = re.fullmatch(r"c\.(\d+)([ACGT])>([ACGT])", cdna)
        pos, ref, alt = int(m.group(1)), m.group(2), m.group(3)
        ok_ref = str(cds_seq[pos - 1]) == ref
        mut = cds_seq[: pos - 1] + alt + cds_seq[pos:]
        codon = (pos - 1) // 3
        aa_ref = str(Seq(str(cds_seq[codon * 3: codon * 3 + 3])).translate())
        aa_alt = str(Seq(str(mut[codon * 3: codon * 3 + 3])).translate())
        return ok_ref, f"{aa_ref}{codon + 1}{aa_alt}", pos

    def snvs_giving(pos: int, alt_aa: str):
        out = []
        for k in range(3):
            c = (pos - 1) * 3 + k
            for b in "ACGT":
                if b == cds_seq[c]:
                    continue
                cod = list(str(cds_seq[(pos - 1) * 3: pos * 3])); cod[k] = b
                if str(Seq("".join(cod)).translate()) == alt_aa:
                    out.append(f"c.{c + 1}{cds_seq[c]}>{b}")
        return out

    # ---- gnomAD -----------------------------------------------------------------------
    g = json.loads((DATA / "gnomad.json").read_text())["data"]["gene"]
    summary["gnomad_constraint"] = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in g["gnomad_constraint"].items()}
    three = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E", "Gly": "G", "His": "H",
             "Ile": "I", "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W",
             "Tyr": "Y", "Val": "V", "Ter": "*"}

    def short(hgvsp):
        m = re.fullmatch(r"p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})", hgvsp or "")
        return f"{three[m.group(1)]}{m.group(2)}{three[m.group(3)]}" if m and m.group(1) in three and m.group(3) in three else None

    gn = {}
    plof_rows, max_an = [], 0
    for v in g["variants"]:
        ac = sum((v[k] or {}).get("ac", 0) for k in ("exome", "genome"))
        an = sum((v[k] or {}).get("an", 0) for k in ("exome", "genome"))
        hom = sum((v[k] or {}).get("homozygote_count", 0) for k in ("exome", "genome"))
        max_an = max(max_an, an)
        s = short(v["hgvsp"])
        if s:
            gn[s] = dict(ac=ac, an=an, hom=hom, id=v["variant_id"], hgvsc=v["hgvsc"])
        if v["lof"] == "HC" or v["consequence"] in ("stop_gained", "frameshift_variant", "splice_donor_variant", "splice_acceptor_variant"):
            plof_rows.append([v["variant_id"], v["consequence"], v["hgvsc"], v["hgvsp"], v["lof"], ac, an, hom,
                              f"{ac / an:.3g}" if an else "NA"])
    plof_rows.sort(key=lambda r: -r[5])
    with open(OUT / "gnomad_plof.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["variant_id", "consequence", "hgvsc", "hgvsp", "loftee", "ac", "an", "homozygotes", "af"])
        w.writerows(plof_rows)
    hc = [r for r in plof_rows if r[4] == "HC" and r[5] > 0]
    cum_af = sum(r[5] / r[6] for r in hc if r[6])
    summary["gnomad_plof"] = dict(n_high_confidence_variants=len(hc), total_allele_count=sum(r[5] for r in hc),
                                  homozygotes=sum(r[7] for r in hc), cumulative_allele_frequency=float(f"{cum_af:.3g}"),
                                  expected_biallelic_plof_per_million=round(cum_af ** 2 * 1e6, 2),
                                  top=[dict(id=r[0], hgvsc=r[2], hgvsp=r[3], ac=r[5], hom=r[7]) for r in hc[:5]])

    # ---- ClinVar ----------------------------------------------------------------------
    cv = json.loads((DATA / "clinvar.json").read_text())
    cv_by_p, cv_rows, cls_count = {}, [], Counter()
    for rec in cv.values():
        title = rec.get("title", "")
        cls = (rec.get("germline_classification") or {}).get("description", "") or "not provided"
        genes = [x.get("symbol") for x in rec.get("genes", [])]
        single = genes == ["PNLIP"]
        cls_count[(cls, "single-gene" if single else "multi-gene (CNV)")] += 1
        m = re.search(r"\(p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2}|=|\*)\)", title)
        if m and single:
            alt = three.get(m.group(3), m.group(3))
            s = f"{three[m.group(1)]}{m.group(2)}{alt}"
            traits = "; ".join(t.get("trait_name", "") for t in (rec.get("germline_classification") or {}).get("trait_set", []))
            cv_by_p[s] = (cls, rec.get("accession", ""), (rec.get("germline_classification") or {}).get("review_status", ""))
            cv_rows.append([rec.get("accession", ""), title, s, cls,
                            (rec.get("germline_classification") or {}).get("review_status", ""), traits])
    cv_rows.sort(key=lambda r: int(re.search(r"\d+", r[2]).group()))
    with open(OUT / "clinvar_summary.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["accession", "title", "protein_change", "classification", "review_status", "conditions"])
        w.writerows(cv_rows)
    summary["clinvar"] = dict(total_records=len(cv),
                              classification_counts={f"{k[0]} / {k[1]}": v for k, v in sorted(cls_count.items())},
                              pathogenic_or_likely_pathogenic_single_gene=[
                                  dict(accession=r[0], title=r[1], classification=r[3], review_status=r[4], conditions=r[5])
                                  for r in cv_rows if "athogenic" in r[3] and "Conflicting" not in r[3]])

    # ---- variant table ----------------------------------------------------------------
    lit = yaml.safe_load((HERE / "literature_variants.yaml").read_text())["variants"]
    rows = []
    for v in lit:
        prot = v["protein"]
        ref, pos, alt = prot[0], int(prot[1:-1]), prot[-1]
        ref_ok = canon[pos - 1] == ref
        if v["cdna"]:
            c_ok, c_prot, cpos = apply_cdna(v["cdna"])
            cdna_note = f"{v['cdna']} -> {c_prot} (ref base {'ok' if c_ok else 'MISMATCH'})"
            numbering_ok = ref_ok and c_ok and c_prot == prot
            exon = exon_of(cpos)
        else:
            cands = snvs_giving(pos, alt)
            cdna_note = "candidates: " + ",".join(cands)
            numbering_ok = ref_ok and bool(cands)
            exon = exon_of((pos - 1) * 3 + 1)
        rc, ro = closed["map"].get(pos), opened["map"].get(pos)
        nb = []
        if rc is not None:
            mine = np.array([a.coord for a in rc])
            for q, r in closed["map"].items():
                if abs(q - pos) < 2:
                    continue
                d = np.sqrt(((mine[:, None, :] - np.array([a.coord for a in r])[None, :, :]) ** 2).sum(-1)).min()
                if d <= 4.0:
                    nb.append(f"{canon[q - 1]}{q}")
        hb = []
        if rc is not None:
            for a in rc:
                if a.element not in ("N", "O") or a.get_id() in ("N", "O"):
                    continue
                for q, r in closed["map"].items():
                    if q == pos:
                        continue
                    for b in r:
                        if b.element in ("N", "O") and np.linalg.norm(a.coord - b.coord) <= 3.3:
                            hb.append(f"{a.get_id()}...{canon[q - 1]}{q}:{b.get_id()}")
        phi, psi = closed["phipsi"].get(rc.id[1], (None, None)) if rc is not None else (None, None)
        if alt == "*":
            lost = len(canon) - pos + 1
            cpos_nt = (pos - 1) * 3
            nmd = (last_junction_cds - cpos_nt) > 55
            consequence = (f"truncation: removes {lost} residues ({pos}-{len(canon)}); stop is {last_junction_cds - cpos_nt} nt "
                           f"upstream of the last exon junction -> NMD {'predicted' if nmd else 'not predicted'} (50-55 nt rule)")
            dvol = None
        else:
            dvol = round(VOLUME[alt] - VOLUME[ref], 1)
            consequence = "missense"
        g_ = gn.get(prot)
        rows.append(dict(
            protein=prot, cdna=v["cdna"] or "", exon=exon, numbering_check=cdna_note, numbering_ok=numbering_ok,
            pdb_numbering=f"{ref}{pdbnum(pos)}{alt}", lit_class=v["class"], zygosity=v.get("zygosity", ""),
            secretion_pct=fmt(v.get("secretion_pct")), activity_pct=fmt(v.get("activity_pct")),
            element=element(pos), uniprot_features=" | ".join(feats.get(pos, [])), consequence=consequence,
            rsa_closed=fmt(closed["sasa"].get(rc.id[1]) if rc else None),
            rsa_open=fmt(opened["sasa"].get(ro.id[1]) if ro else None),
            plddt=fmt(af_plddt.get(pos)), volume_change_A3=fmt(dvol), phi=fmt(phi), psi=fmt(psi),
            dist_Ser169_OG_closed=fmt(min_dist(rc, ser_og["closed"]) if rc else None),
            dist_triad_closed=fmt(min_dist(rc, triad_atoms_closed) if rc else None),
            dist_triad_open=fmt(min_dist(ro, triad_atoms_open) if ro else None),
            dist_inhibitor_open=fmt(min_dist(ro, opened["lig"].get("MUP")) if ro else None),
            dist_Ca_open=fmt(min_dist(ro, opened["lig"].get("CA")) if ro else None),
            dist_colipase_open=fmt(min_dist(ro, opened["col"]) if ro else None),
            ca_shift_on_opening=fmt(round(shift[pos], 2) if pos in shift else None),
            sidechain_hbonds_closed=",".join(sorted(set(hb))), neighbours_4A_closed=",".join(nb),
            ortholog_residues="".join(orth[a][pos] for a in ORTHOLOGS),
            paralog_residues="".join(para[a][pos] for a in PARALOGS),
            alphamissense=fmt(am.get(prot, (None, None))[0]), alphamissense_class=am.get(prot, (None, "NA"))[1] or "NA",
            gnomad_ac=fmt(g_["ac"] if g_ else 0), gnomad_an=fmt(g_["an"] if g_ else None),
            gnomad_hom=fmt(g_["hom"] if g_ else 0), gnomad_id=g_["id"] if g_ else "",
            clinvar=" / ".join(cv_by_p[prot]) if prot in cv_by_p else "", pmids=",".join(str(x) for x in v["pmids"]),
        ))
    with open(OUT / "variant_table.tsv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader(); w.writerows(rows)
    # cDNA spellings printed in Table 2 of PMID:40840699 that differ from the primary reports
    alt_spellings = {"c.661C>T": "T221M", "c.1256G>A": "W419*"}
    summary["alternative_cdna_spellings"] = {}
    for c, expected in alt_spellings.items():
        ok, got, _ = apply_cdna(c)
        summary["alternative_cdna_spellings"][c] = dict(expected=expected, reference_base_matches=ok, gives=got)
    # carrier arithmetic: high-confidence pLoF plus missense alleles with <=15% secretion in vitro
    null_mis = [r for r in rows if r["consequence"] == "missense" and r["secretion_pct"] not in ("NA", "ND")
                and float(r["secretion_pct"]) <= 15 and r["gnomad_an"] not in ("NA", "0")]
    mis_af = sum(float(r["gnomad_ac"]) / float(r["gnomad_an"]) for r in null_mis)
    q = cum_af + mis_af
    summary["gnomad_loss_of_function_allele_budget"] = dict(
        secretion_defective_missense={r["protein"]: int(float(r["gnomad_ac"])) for r in null_mis},
        missense_cumulative_af=float(f"{mis_af:.3g}"), plof_cumulative_af=float(f"{cum_af:.3g}"),
        combined_af=float(f"{q:.3g}"), expected_biallelic_per_million=round(q * q * 1e6, 2),
        carrier_frequency_1_in=round(1 / (2 * q)) if q else None)
    summary["literature_variants"] = dict(n=len(rows), numbering_all_consistent=all(r["numbering_ok"] for r in rows),
                                          numbering_failures=[r["protein"] for r in rows if not r["numbering_ok"]])

    # class-level statistics: burial and AlphaMissense by functional class
    def stat(sel, key):
        vals = [float(r[key]) for r in rows if sel(r) and r[key] not in ("NA", "")]
        return dict(n=len(vals), median=round(float(np.median(vals)), 3) if vals else None,
                    min=min(vals) if vals else None, max=max(vals) if vals else None)

    def secretion_defect(r):
        return r["consequence"] == "missense" and r["secretion_pct"] not in ("NA", "ND") and float(r["secretion_pct"]) <= 15

    def secreted(r):
        return r["consequence"] == "missense" and r["secretion_pct"] not in ("NA", "ND") and float(r["secretion_pct"]) >= 75

    def secreted_inactive(r):
        return secreted(r) and r["activity_pct"] not in ("NA", "ND") and float(r["activity_pct"]) <= 10

    summary["class_statistics"] = {
        name: dict(variants=[r["protein"] for r in rows if sel(r)], rsa_closed=stat(sel, "rsa_closed"),
                   alphamissense=stat(sel, "alphamissense"), dist_triad_closed=stat(sel, "dist_triad_closed"))
        for name, sel in [("missense_secretion_le15pct", secretion_defect), ("missense_secretion_ge75pct", secreted),
                          ("missense_secreted_but_activity_le10pct", secreted_inactive),
                          ("protease_sensitive", lambda r: r["lit_class"] == "CP_PROTEASE_SENSITIVE")]}
    summary["alphamissense_mean_by_region"] = {
        "signal_peptide": round(float(np.nanmean([am_mean[p] for p in range(1, sig_end + 1)])), 3),
        "N_domain": round(float(np.nanmean([am_mean[p] for p in range(sig_end + 1, plat_s)])), 3),
        "PLAT_domain": round(float(np.nanmean([am_mean[p] for p in range(plat_s, plat_e + 1)])), 3)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1, default=str) + "\n")
    print(json.dumps(summary, indent=1, default=str))


if __name__ == "__main__":
    main()
