# PP_2751 binding-site comparison

The reviewed question is whether the PF13458 domain of KT2440 PP_2751 identifies its ligand. The following structures occur in the same PANTHER subfamily as the target (PTHR47235:SF1). The contact counts use chain A, a 4 Å heavy-atom cutoff and PF13458.14 profile match states. An identical position has the same amino acid at the aligned position in PP_2751.

| Reference protein | PDB ligand | Shared profile states (identical) | Ligand contacts | Mapped to PP_2751 | Identical |
| --- | --- | ---: | ---: | ---: | ---: |
| T. thermophilus HB8 TTHA0451 (Q5SL42) | 3LKB valine | 327 (69) | 10 | 10 | 2 |
| Ralstonia GMI1000 RSc3061 (Q8XUX2) | 3LOP leucine | 318 (57) | 11 | 10 | 3 |
| T. curvata DSM 43183 Tcur_3166 (D1A9M1) | 4N03 palmitate | 330 (61) | 18 | 18 | 5 |

Only two of ten valine-contacting positions in 3LKB and three of eleven leucine-contacting positions in 3LOP are identical in PP_2751. Five of eighteen palmitate-contacting positions in 4N03 are identical. Arg317 of the leucine-bound protein maps to Tyr325 of PP_2751. The fold supports a binding cleft. A leucine, valine or fatty-acid assignment would require evidence that distinguishes those ligands.

The 3LKB deposit contains T. thermophilus HB8 TTHA0451 expressed from pSGX3(BC) in E. coli BL21(DE3) CodonPlus (RIL). Ralstonia GMI1000 RSc3061 in 3LOP was expressed from BC-pSGX3(BC) in E. coli BL21(DE3). The 4N03 deposit contains T. curvata DSM 43183 Tcur_3166 expressed from pMCSG68 in E. coli BL21(DE3). The ligand identities above refer to crystallographic occupancy. [3LKB](https://www.rcsb.org/structure/3LKB) · [3LOP](https://www.rcsb.org/structure/3LOP) · [4N03](https://www.rcsb.org/structure/4N03)

P. protegens PF-5 PFL_2622 (Q4KDF4) shares 238 identical residues over 332 aligned profile positions with PP_2751. Its 4RU0 chain A contains glycerol and a polyethylene glycol oligomer. The PF-5 protein was expressed from MCSG73 in E. coli BL21(DE3)MAGIC. The modeled small molecules do not identify the physiological substrate. PP_2752 shares 245 identities over 332 profile positions with PP_2751. The more distant KT2440 paralog PP_2770 shares 179 identities over 328 positions. [4RU0](https://www.rcsb.org/structure/4RU0)

## Genome context and native expression

PP_2748, PP_2749 and PP_2750 encode predicted ABC importer ATPase and permease components on the same strand immediately upstream of PP_2751. PP_2752, a second predicted soluble binding protein, begins 59 intervening bases after PP_2751 on the same strand. On NC_002947.4, PP_2750 ends at 3133869, PP_2751 spans 3133948–3135288 and PP_2752 starts at 3135348. Thus either or both substrate-binding proteins could serve the neighboring permease. Gene order does not distinguish their ligands or measure transport. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2748+ppu:PP_2749+ppu:PP_2750+ppu:PP_2751+ppu:PP_2752)

RS-counts.csv preserves the published ribosome-footprint count matrix header and the PP_2751/PP_RS14315 record. The three counts are 157, 177 and 85. Growth on glucose establishes a condition for native expression. It does not identify glucose as the ligand. [Published count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Analysis notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)

## Reproduction

Run from this directory with PyHMMER and Biopython. Residue numbers in the output are canonical UniProt positions. The script checks the identities of contacting residues against the named reference. In 3LKB the PDB-to-UniProt offset is +22 (DBREF). In 3LOP it is +2 across the tested contacts (PDBe/SIFTS). In 4N03 the numbers agree. Only positions in matched profile columns are transferred. [3LOP mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/3lop)

```sh
mkdir -p inputs
curl -fsSL 'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF13458?annotation=hmm' -o inputs/hmm.gz
for a in Q5SL42 Q8XUX2 D1A9M1 Q4KDF4 Q88J97 Q88J79; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/$a.txt" -o "inputs/$a"
done
for s in 3LKB 3LOP 4N03; do
    curl -fsSL "https://files.rcsb.org/download/$s.pdb" -o "inputs/$s"
done
python check_sites.py inputs ../PP_2751-uniprot.txt
```
