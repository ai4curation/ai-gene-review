# Copper-binding sites in PP_4836

Run `python compare_sites.py` with Biopython. The script reads the Q88DI9 sequence and SIGNAL feature from the committed UniProt record. It extracts chain A residues and copper LINK records from [2K6Z](https://www.rcsb.org/structure/2K6Z) and [6P16](https://www.rcsb.org/structure/6P16), retaining the first coordinate model. It aligns the resolved chain to predicted mature PP_4836 with BLOSUM62, a gap-open score of −10 and a gap-extension score of −0.5. Target residue numbers refer to the full precursor.

```text
2K6Z chain A: 40/117 identical aligned residues.
2K6Z H46 -> PP_4836 H75
2K6Z M61 -> PP_4836 M87
2K6Z H83 -> PP_4836 H109
2K6Z M85 -> PP_4836 M111
6P16 chain A: 45/119 identical aligned residues.
6P16 H33 -> PP_4836 H21
6P16 H44 -> PP_4836 H32
```

The four Cu(I) ligands of Thermus thermophilus PCuAC align to His75, Met87, His109 and Met111 of PP_4836. The *Thermus* study used a soluble domain lacking its signal peptide. The ligand identities above agree with the deposited LINK records and the structure paragraph of the paper. [Abriata et al.](https://pubmed.ncbi.nlm.nih.gov/18758441/)

His33 and His44 of the Methylocystis PmoF1 Cu(II) site align to His21 and His32 of PP_4836. His21 would be the free N terminus if the predicted signal peptide is cleaved after residue 20. The 6P16 deposition identifies the construct as the PCuAC domain of PmoF1 from *Methylocystis* sp. ATCC 49242, expressed in *Escherichia coli* BL21(DE3). Its N-terminal backbone nitrogen and the imidazole nitrogens of both histidines coordinate copper. Both ligand sets are present in the KT2440 alignment. Their occupancy in PP_4836 and the cleavage site have not been measured. [Fisher et al.](https://pubmed.ncbi.nlm.nih.gov/31527086/) · [6P16, entity 1](https://www.rcsb.org/structure/6P16)

## Translation evidence

[RS-counts.csv](RS-counts.csv) contains the header and PP_4836 row from the [authors’ footprint matrix, revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). PP_RS25245 yielded 1,255, 1,236 and 564 reads. The measurements concern expression in glucose-grown KT2440. The product name in the matrix is an annotation. [Tibocha-Bonilla et al.](https://pubmed.ncbi.nlm.nih.gov/40413180/)
