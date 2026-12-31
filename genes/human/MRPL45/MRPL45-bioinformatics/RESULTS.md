# Human mL45 at the mitochondrial inner membrane

PDB 6ZM6 model 1 contains human mL45 on author chain d (label LA). The nearest 16S rRNA heavy atom to Thr37 OG1 is C2928 OP2 at 2.60 Å. The nearest to Lys49 NZ is C1786 OP1 at 2.82 Å. Distances describe the deposited OXA1L-unbound model. The experiments do not measure the contribution of either side chain individually. [Itoh et al., PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/)

PANTHER 19.0 places the two human residues at alignment columns 52 and 73. Among 96 sequences, column 52 has 23 threonines and 14 gaps. Column 73 has 22 lysines and 12 gaps. All leaves are in SF1. The human and Arabidopsis proteins lie on opposite sides of the root split. [Alignment and placement](alignment.txt)

The Reactome output follows each of the 13 annotated events through its participants to human MRPL45. The IntAct extraction retains the experiment identifier, partners, method and originating publication for each reported interaction. MitoCoP Table S1 reports Q9BRJ2 as the leading accession in group 201. RBPbase reports different scores for the same identifier group in the two capture datasets. Its calls are secondary evidence about the respective screens. [MitoCoP](tables.tsv) · [RBPbase](rbpbase.tsv) · [Reactome](participants.tsv) · [IntAct](intact.tsv)

## Reproduce

Run from this directory using the repository environment. The structure script checks PDBe's canonical mapping against mmCIF author numbering before measuring distances. It uses model 1, polymer heavy atoms and the primary alternate position. The SHA-256 of the uncompressed 6ZM6 mmCIF was `aa342a2f7a23425350e2188cac24638736e0c51d0c9e0846fb1dae4ef72914be`. The other five structural entries contribute accession-to-chain mappings only. The class 4 assembly intermediate from MRM2-depleted cells (7QH7) contains Q9BRJ2 on author chain d. [Rebelo-Guiomar et al., PMID:35177605](https://pubmed.ncbi.nlm.nih.gov/35177605/) · [Deposited assembly intermediate](https://www.rcsb.org/structure/7QH7)

```sh
python structure.py > structure.txt
python family.py ../../../../.cache/panther_release/PANTHER19.0.sqlite > alignment.txt
for dataset in tables rbpbase participants intact location
do
    python records.py "$dataset" > "$dataset.tsv"
done
```

The scripts read PDBe, wwPDB, Reactome, IntAct, the GO Consortium's UniProt subcellular-location mapping, the EMBL RBPbase human DescriptiveID workbook and the published MitoCoP supplement. Each tabular record identifies its originating dataset. The RBPbase search also checks the historical Ensembl identifier ENSG00000174100.
