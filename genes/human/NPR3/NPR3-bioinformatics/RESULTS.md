# NPR3 bioinformatics: residue-level feature map

Protein: human NPR3 / NPR-C, UniProtKB P17342, canonical isoform 1 (P17342-1), 541 residues,
sequence version 2. All positions are UniProt precursor numbering (signal peptide included).

## How to reproduce

```
uv run feature_map.py                    # fetches into data/, writes results/
uv run feature_map.py --residue 148 363  # print the rows for chosen positions
```

`feature_map.py` declares its dependencies inline (gemmi, biopython, pyyaml). It fetches the
UniProt record (P17342, rat P41740, mouse P70180), InterPro matches, the four PDB entries from
RCSB and the AlphaFold DB model, and computes everything below. Inputs that are not computed
are listed in the `INPUTS` block of the script: accessions, PDB ids, distance cutoffs, the rat
cytoplasmic peptides tested in the literature, and literature mutagenesis positions (each is
checked against the fetched sequence and the run fails on a mismatch). `data/` is not committed.

Outputs:

- `results/feature_map.yaml`: regions, sites, per-structure coverage and interface sets, AlphaFold summary.
- `results/residue_table.tsv`: one row per residue with topology, domains, PDB coverage,
  secondary structure, hormone contact, dimer interface, chloride contact, UniProt binding
  site, glycosylation, disulfide, cytoplasmic motif, literature site, isoform difference,
  UniProt variant and AlphaFold pLDDT.

## Topology and domains

| Segment | Residues | Source |
|---|---|---|
| Signal peptide | 1-26 | UniProt |
| Extracellular | 27-481 | UniProt |
| Transmembrane helix | 482-504 | UniProt |
| Cytoplasmic tail | 505-541 | UniProt |
| ANF_receptor ligand-binding region (PF01094 / IPR001828) | 73-422 | InterPro |
| Periplasmic binding protein-like I superfamily (IPR028082) | 49-436 | InterPro |
| PANTHER PTHR44755 / IPR052612 | 42-407 | InterPro |
| Natriuretic peptide receptor signature (PS00458) | 133-150 | InterPro |

Sites from UniProt: N-glycans at Asn86, Asn293, Asn394; disulfides 108-136 and 213-261;
interchain disulfide at Cys473. Isoform 2 replaces Ser476-Gly477 with Cys; isoform 3
replaces 1-40 and lacks 41-256.

## Experimental structures

All four entries are X-ray structures of the extracellular domain only.

| PDB | Ligand | Resolution (Å) | Receptor chains | Observed residues |
|---|---|---|---|---|
| 1JDN | none | 2.9 | A | 50-85, 93-463 |
| 1JDP | CNP | 2.0 | A, B | 46-85, 91-446 |
| 1YK0 | ANP | 2.4 | A, B | 47-85, 92-446 |
| 1YK1 | BNP | 2.9 | A, B | 47-85, 92-446 |

Residues 1-45, 86-90 and 464-541 are not observed in any structure. That includes the
juxtamembrane stalk with Cys473, the transmembrane helix and the cytoplasmic tail.

Author residue numbering in all four entries is UniProt numbering minus 45 (computed by
aligning each deposited chain to the canonical sequence). Residue numbers quoted in the
structure papers must be shifted by 45 before they are compared with this map.

Contacts are heavy-atom distances within one asymmetric unit, so crystal-packing neighbours
are excluded.

- Hormone contact (≤ 4.0 Å), union of the three complexes: 109, 110, 137, 138, 141, 142, 145,
  161-164, 166, 170, 171, 204, 206, 208, 211, 214, 215, 217, 218, 221, 222, 225, 233-237, 240, 250.
- Hormone contact in all three complexes: 110, 138, 141, 145, 163, 164, 166, 170, 171, 204,
  208, 211, 214, 215, 218, 221, 222, 233.
- The two chains contact the single bound peptide through overlapping but unequal sets; the
  per-chain lists are in `feature_map.yaml`.
- Dimer interface (≤ 4.0 Å, liganded structures): 110, 114, 117, 118, 120, 121, 123, 124, 125,
  145, 146, 149, 150, 170. All lie in the membrane-distal lobe.
- Chloride is within 3.6 Å of residues 106, 134, 135 and 136 in every structure in which the
  ion is modelled with a liganded dimer, and of 67, 106, 135, 136 and 149 in the unliganded
  entry 1JDN. UniProt lists 106, 135 and 136 as the binding site.
- N-glycans are modelled on Asn293 and Asn394 in all four entries.

## Cytoplasmic tail

The tail has no experimental structure. Positions come from alignment and from the literature.

| Feature | Human residues | Human sequence | Basis |
|---|---|---|---|
| Gi-activating 17-mer ("peptide 4") | 514-530 | RRTQQEESNLGKHRELR | rat RRNHQEESNIGKHRELR located in rat P41740 (508-524) and aligned; 14 of 17 identical. PMID:10364194, PMID:12676657 |
| Peptide 1 | 506-517 | KKYRITIERRTQ | 10 of 12 identical to the rat peptide. PMID:11303026 |
| Peptide 3 | 526-537 | HRELREDSIRSH | 12 of 12 identical. PMID:11303026 |
| Endocytosis determinant | Tyr508 | | Tyr508Ala lowers endocytosis and ligand hydrolysis by 40-50% (human receptor, PMID:8621671) |
| Tested with Tyr508 | Phe538 | | PMID:8621671 |
| Interchain disulfide | Cys473 (extracellular stalk) | | Cys473Ala prevents constitutive dimers and halves uptake (PMID:8621671) |

The rat papers number the 17-mer R469-R485 in their own scheme, which is not the precursor numbering; the script reports where the
peptide string lies in the rat precursor and in the human sequence, and does not rely on that
numbering.

Mouse Tyr209, the residue changed in the Tyr209Asn allele (PMID:27959934), aligns to human
Tyr214. Tyr214 is a hormone-contact residue in all three complexes, but the defect shown for
the mouse allele is a new N-glycosylation sequon with retention in the endoplasmic reticulum,
so it should not be read as a binding-site allele.

## AlphaFold model

AF-P17342-F1 (version 6) covers 1-541. Mean pLDDT is 84.1: 88.0 for the extracellular region,
84.3 for the transmembrane helix, 69.1 for the cytoplasmic tail and 36.0 for the signal
peptide. Residues seen in a crystal structure average 92.7; residues never seen average 56.2.
pLDDT is below 70 at 1-47, 86-90, 351, 449-457, 460, 462-484, 517-527, 529-530 and 533-541.
The model gives no confident structure for the stalk or for most of the tail.

## Placing the two UniProt disease variants

- Ser148 (p.Ser148Pro): helix 137-150 of the membrane-distal lobe, pLDDT 98.6. The helix
  carries hormone-contact residues 138, 141, 142 and 145, dimer-interface residues 145, 146,
  149 and 150, and chloride-contact residue 149 (unliganded structure). Residue 148 itself is
  in none of the contact sets.
- Asp363 (p.Asp363Val): helix 356-377 of the membrane-proximal lobe, pLDDT 97.3; in no contact
  set.

Both positions are well-ordered and buried in the fold and neither is a hormone-contact
residue, which fits the reported loss of surface expression (PMID:30032985) better than a
selective loss of binding. This is a structural observation; no stability calculation was run.

## Limits

- No structure of the full-length receptor exists; the relation of the extracellular dimer to
  the membrane and tail is not determined here.
- Contact sets depend on the 4.0 Å cutoff and on the deposited models (2.0-2.9 Å resolution).
- The Gi-activating segment is located by sequence only. The analysis says nothing about
  whether the human tail activates G proteins.
