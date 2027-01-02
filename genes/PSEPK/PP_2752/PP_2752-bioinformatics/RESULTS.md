# PP_2752 substrate-binding pocket

## Genome and expression

In KT2440, PP_2752 and its adjacent paralog PP_2751 lie between the predicted importer permeases PP_2749/PP_2750 and the ATP-binding subunit PP_2753. PP_2751 ends 59 bases before PP_2752 begins, and PP_2753 begins 116 bases after PP_2752 ends. All five genes are on the forward strand of NC_002947.4. This arrangement supports a periplasmic substrate-delivery role for PP_2752. It leaves open whether the two receptors feed the same importer and whether they recognize the same substrate. KEGG assigns both receptors to K01999. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2749+ppu:PP_2750+ppu:PP_2751+ppu:PP_2752+ppu:PP_2753)

PP_2752 (PP_RS14320) has 55, 40 and 43 ribosome-footprint counts in the three glucose-grown KT2440 samples reported with PMID:40413180. The accompanying RS-counts.csv contains the original header and locus record. Expression under these conditions does not identify the substrate. [Study](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)

## Ligand contacts

For each PTHR47235:SF1 structure, we mapped chain A residues within 4 Å of a ligand heavy atom onto Q88J97 through PF13458.14 match states. Identity counts require the same residue in the aligned target. The last column counts pocket contacts only.

| Protein and deposited complex | Identical / shared profile positions | Ligand contacts | Mapped | Identical |
| --- | ---: | ---: | ---: | ---: |
| T. thermophilus HB8 Q5SL42, 3LKB, valine | 67/327 | 10 | 10 | 0 |
| Ralstonia GMI1000 Q8XUX2, 3LOP, leucine | 56/318 | 11 | 10 | 1 |
| T. curvata DSM 43183 D1A9M1, 4N03, palmitate | 64/326 | 18 | 18 | 5 |
| P. protegens Pf-5 Q4KDF4, 4RU0, P3G (PEG oligomer) | 281/332 | 4 | 4 | 4 |

PP_2752 retains none of the ten reference valine contacts, one of ten mapped leucine contacts and five of eighteen palmitate contacts as identical residues. In the leucine complex, Gly114 aligns with Gly111, Tyr157 with Phe155, and Arg317 with Tyr324. Several substitutions preserve aromatic character. These comparisons weaken a ligand-specific transfer without ruling out amino acid binding. The adjacent PP_2751 shares 245 of 332 profile positions with PP_2752, but has Ser112 and Tyr156 at the equivalents of PP_2752 Gly111 and Phe155. Sequence similarity alone therefore does not establish redundant specificity.

The Pf-5 protein shares 281 of 332 profile positions with PP_2752, including all four residues contacting the PEG oligomer in 4RU0. These are Tyr38, Tyr189, Trp240 and Trp266 in Pf-5 and Tyr39, Tyr190, Trp241 and Trp267 in KT2440. The deposit lists 30% PEG 4000 in the crystallization conditions, with a PEG oligomer and glycerol modeled in chain A. This conservative pocket match establishes a shared physical feature but gives no physiological ligand. Two other available family structures, 4M88 and 4KV7, model glycerol and formate respectively. [4RU0](https://www.rcsb.org/structure/4RU0) · [4M88](https://www.rcsb.org/structure/4M88) · [4KV7](https://www.rcsb.org/structure/4KV7)

The structural deposits identify the constructs. TTHA0451 from T. thermophilus HB8 was expressed from pSGX3(BC) in E. coli BL21(DE3) CodonPlus (RIL). RSc3061 from Ralstonia GMI1000 was expressed from BC-pSGX3(BC) in E. coli BL21(DE3). Tcur_3166 from T. curvata DSM 43183 was expressed from pMCSG68 in E. coli BL21(DE3). PFL_2622 from P. protegens Pf-5 was expressed from MCSG73 in E. coli BL21(DE3)MAGIC. Each ligand identifies occupancy in the deposited structure. [3LKB](https://www.rcsb.org/structure/3LKB) · [3LOP](https://www.rcsb.org/structure/3LOP) · [4N03](https://www.rcsb.org/structure/4N03) · [4RU0](https://www.rcsb.org/structure/4RU0)

## Reproduction

Run from this directory with Biopython and PyHMMER. The script reuses the adjacent PP_2751 analysis for profile columns, PDB residue numbering and heavy-atom selection. Each reference residue is checked against the UniProt sequence. Q88J79 is the additional KT2440 paralog PP_2770 (189 identities in 328 shared positions).

```sh
mkdir -p inputs
curl -fsSL 'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF13458?annotation=hmm' -o inputs/hmm.gz
for a in Q5SL42 Q8XUX2 D1A9M1 Q4KDF4 Q88J98 Q88J79; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/$a.txt" -o "inputs/$a"
done
for s in 3LKB 3LOP 4N03 4RU0; do
    curl -fsSL "https://files.rcsb.org/download/$s.pdb" -o "inputs/$s"
done
python compare_pockets.py inputs
```
