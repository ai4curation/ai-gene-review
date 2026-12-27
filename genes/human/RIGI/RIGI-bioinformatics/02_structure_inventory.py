#!/usr/bin/env python
"""Inventory of the experimental RIG-I structures used for variant placement.

For each PDB entry in the panel: title, polymer entities, non-polymer ligands, and a
residue-numbering check of every protein chain against the canonical UniProt O95786
sequence (author numbering == UniProt numbering?). Chains that are not human RIG-I
(e.g. duck RIG-I in 4A2W, RIPLET, ubiquitin) show low identity and are reported as such.
Output: results/structure_inventory.tsv and results/structure_numbering_mismatches.tsv
"""
import csv, sys
from rigi_common import *

# Panel chosen from data/structure_list.tsv (PDBe SIFTS best structures for O95786)
# plus 4A2W, the duck full-length apo structure used for the autoinhibited CARD2-Hel2i interface.
PANEL = ["5E3H", "5F9H", "5F9F", "5F98", "6GPG", "4AY2", "3ZD6", "3ZD7", "4BPB", "2YKG", "4ON9",
         "7TNX", "7TNY", "7TO2", "8DVR", "8DVS", "8G7T", "7JL1", "9KU4", "4A2W", "4A36", "4P4H", "4NQK"]

def main():
    seq = canonical_seq()
    inv, mm = [], []
    for pid in PANEL:
        try:
            model, d = load(pid)
        except Exception as e:  # report, never invent
            inv.append(dict(pdb=pid, error=str(e)[:80]))
            continue
        title = d.get("_struct.title", [""])[0]
        method = d.get("_exptl.method", [""])[0]
        resol = (d.get("_refine.ls_d_res_high") or d.get("_em_3d_reconstruction.resolution") or [""])[0]
        ents = "; ".join(f"{i}:{t}:{n}" for i, t, n in zip(aslist(d.get("_entity.id", [])), aslist(d.get("_entity.type", [])), aslist(d.get("_entity.pdbx_description", []))) if t != "water")
        ligs = sorted({r.get_resname() for ch in model for r in ch if r.id[0].startswith("H_")})
        for ch in model:
            n, ok, mism = numbering_check(ch, seq)
            if n < 30:
                continue
            frac = ok / n
            nums = sorted(polymer_residues(ch))
            inv.append(dict(pdb=pid, method=method, resolution=resol, chain=ch.id, n_res=n, first=nums[0], last=nums[-1],
                            frac_identical_to_O95786_at_same_number=f"{frac:.3f}", ligands=",".join(ligs), title=title, entities=ents))
            if frac > 0.9:
                for num, u, s in mism:
                    mm.append(dict(pdb=pid, chain=ch.id, position=num, uniprot_aa=u, structure_aa=s))
    with open(RES / "structure_inventory.tsv", "w", newline="") as f:
        cols = ["pdb", "method", "resolution", "chain", "n_res", "first", "last", "frac_identical_to_O95786_at_same_number", "ligands", "title", "entities", "error"]
        w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(inv)
    with open(RES / "structure_numbering_mismatches.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, ["pdb", "chain", "position", "uniprot_aa", "structure_aa"], delimiter="\t"); w.writeheader(); w.writerows(mm)
    print(len(inv), "chains;", len(mm), "mismatched positions in human RIG-I chains")

if __name__ == "__main__":
    main()
