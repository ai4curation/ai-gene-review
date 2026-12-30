# Human MPI evidence records

Run the following from the repository root with the project environment and the PANTHER 19.0 release database available.

```bash
uv run python genes/human/MPI/MPI-bioinformatics/records.py
```

The script writes [records.tsv](records.tsv). If the EBI file server is unavailable, download the original **Supplemental Table 2** workbook from the study deposit and pass its path with `--workbook`. The script checks the workbook's SHA-256 before reading it. [BioStudies S-EPMC3773505](https://www.ebi.ac.uk/biostudies/studies/S-EPMC3773505)

- **Human vesicle preparation.** Row 685 of sheet `SI Table 2` identifies P34949. The two measurements for the cancer pool have one and zero unique peptides. Both measurements for the non-cancer pool have two. These counts establish detection in the preparation. [Principe et al.](https://pubmed.ncbi.nlm.nih.gov/23533145/)
- **Cytosol.** HPA007200 gives cytosolic staining in A-431, HUVEC/TERT2 and U-251MG, with additional plasma-membrane staining in HUVEC/TERT2. All three cell lines were tested with the same antibody. The atlas lists its immunofluorescence reliability as Approved. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000178802-MPI/subcellular)
- **Zinc.** BRENDA's human entry attributes a measurement of just under one zinc per recombinant human MPI molecule to Proudfoot and colleagues. The four zinc ligands annotated on fungal P34948 align to Gln110, His112, Glu137 and His276 of human P34949. The script checks the UniProt sequences against the PANTHER release and reports one-based alignment columns with both sets of residue numbers. [BRENDA literature record 2828](https://brenda.dsmz.de/literature.php?r=2828) · [Fungal crystal structure](https://pubmed.ncbi.nlm.nih.gov/8612079/)
- **Electronic annotation sources.** The table gives the original GO mapping lines for applicable InterPro entries, EC 5.3.1.8, the Rhea reaction and UniProt's cytoplasm term. The two ARBA entries record the rule conditions that the human protein matches. [GO mapping files](https://current.geneontology.org/products/pages/downloads.html)
