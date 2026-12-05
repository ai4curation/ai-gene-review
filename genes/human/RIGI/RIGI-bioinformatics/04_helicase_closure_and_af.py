#!/usr/bin/env python
"""Two follow-up measurements.

(1) Helicase closure across nucleotide states. For each human RIG-I structure, superpose Hel1
    (UniProt helicase ATP-binding domain, CA atoms) on the ADP-BeF3 reference 5E3H and report the CA RMSD
    of Hel2 (UniProt helicase C-terminal domain) in that frame, plus the motif I Lys270 CA - motif VI
    Arg730 CA distance (motif VI = QTRGR 726-730, UniProt mutagenesis feature). This asks whether the
    nucleotide-free SMS variants C268F (6GPG) and E373A (9KU4) sit in the closed, ATP-like conformation.
(2) AlphaFold model: contacts (<4.5 A) between the CARDs and the rest of the protein, to see whether the
    model is in the autoinhibited CARD2-Hel2i arrangement and which variant residues take part.
Outputs: results/helicase_closure.tsv, results/alphafold_card_contacts.tsv
"""
import csv
import numpy as np
from Bio.PDB import Superimposer, NeighborSearch
from Bio.SeqUtils import seq1
from rigi_common import *
import importlib
vp = importlib.import_module("03_variant_placement")

PANEL = ["5E3H", "7JL1", "3ZD7", "4AY2", "8DVS", "7TO2", "5F9H", "5F9F", "7TNX", "8DVR", "4BPB", "2YKG", "3ZD6", "6GPG", "9KU4", "4ON9"]
REG = {n: (s, e) for n, s, e in vp.REG}

def ca(ch, s, e):
    return {r.id[1]: r["CA"] for r in ch if r.id[0] == " " and s <= r.id[1] <= e and "CA" in r}

def main():
    ref_model, _ = load("5E3H")
    ref = vp.best_chain(ref_model)
    r1, r2 = ca(ref, *REG["Hel1"]), ca(ref, *REG["Hel2"])
    rows = []
    for pid in PANEL:
        model, _ = load(pid)
        ch = vp.best_chain(model)
        if ch is None:
            continue
        c1, c2 = ca(ch, *REG["Hel1"]), ca(ch, *REG["Hel2"])
        k1 = sorted(set(r1) & set(c1)); k2 = sorted(set(r2) & set(c2))
        sup = Superimposer(); sup.set_atoms([r1[k] for k in k1], [c1[k] for k in k1])
        rot, tran = sup.rotran
        moved = np.array([c2[k].coord for k in k2]) @ rot + tran
        refc = np.array([r2[k].coord for k in k2])
        rmsd2 = float(np.sqrt(((moved - refc) ** 2).sum(1).mean()))
        res = polymer_residues(ch)
        d = float(res[270][1]["CA"] - res[730][1]["CA"]) if 270 in res and 730 in res else float("nan")
        ligs = sorted({r.get_resname() for c in model for r in c if r.id[0].startswith("H_")} - {"ZN", "GOL", "SO4", "CL", "BU3", "ETF"})
        has_rna = any(r.get_resname() in ("A", "C", "G", "U") for c in model for r in c)
        rows.append(dict(pdb=pid, chain=ch.id, residue268=res[268][0] if 268 in res else "-", residue373=res[373][0] if 373 in res else "-",
                         ligands=",".join(ligs), rna=has_rna, hel1_fit_rmsd_A=round(sup.rms, 2), n_hel1=len(k1),
                         hel2_rmsd_after_hel1_fit_A=round(rmsd2, 2), K270CA_R730CA_A=round(d, 2)))
    with open(RES / "helicase_closure.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter="\t"); w.writeheader(); w.writerows(rows)
    for r in rows:
        print(r)
    # (2) AlphaFold CARD contacts
    model, _ = load("AF", DATA / "alphafold_model.cif")
    ch = next(iter(model))
    atoms = [a for r in ch for a in r if a.element != "H"]
    ns = NeighborSearch(atoms)
    pairs = set()
    for a, b in ns.search_all(4.5):
        p, q = a.get_parent().id[1], b.get_parent().id[1]
        rp, rq = vp.region_of(p), vp.region_of(q)
        if rp.startswith("CARD") and rq in ("Hel1", "Hel2i_region", "Hel2", "pincer_region", "CTD"):
            pairs.add((p, seq1(a.get_parent().get_resname()), rp, round(a.get_parent()["CA"].get_bfactor(), 1), q, seq1(b.get_parent().get_resname()), rq, round(b.get_parent()["CA"].get_bfactor(), 1)))
        elif rq.startswith("CARD") and rp in ("Hel1", "Hel2i_region", "Hel2", "pincer_region", "CTD"):
            pairs.add((q, seq1(b.get_parent().get_resname()), rq, round(b.get_parent()["CA"].get_bfactor(), 1), p, seq1(a.get_parent().get_resname()), rp, round(a.get_parent()["CA"].get_bfactor(), 1)))
    with open(RES / "alphafold_card_contacts.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["card_pos", "card_aa", "card_region", "card_pLDDT", "partner_pos", "partner_aa", "partner_region", "partner_pLDDT"])
        w.writerows(sorted(pairs))
    print("AlphaFold CARD-helicase/CTD residue pairs:", len(pairs))

if __name__ == "__main__":
    main()
