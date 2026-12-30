# Human MSL3 evidence records

From the repository root, run `uv run python genes/human/MSL3/MSL3-bioinformatics/records.py` to regenerate [records.tsv](records.tsv). The table records each source URL and the observation used in the review.

- **Histone recognition.** PDBe identifies human MSL3 in chains A and B of 3OA6, duplex DNA in chains C–F, and an H4 peptide monomethylated at lysine 20 in chain G. The structure identifies the molecules in contact. The comparison of histone marks comes from the binding assays in the associated paper. [PDBe 3OA6](https://www.ebi.ac.uk/pdbe/entry/pdb/3oa6) · [Kim et al.](https://pubmed.ncbi.nlm.nih.gov/20657587/)
- **Human MSL complex.** Complex Portal lists MSL3, MSL1, MSL2 and KAT8 in CPX-815. Reactome places the complex's H4 acetylation reaction in the nucleoplasm. [Complex Portal](https://www.ebi.ac.uk/complexportal/complex/CPX-815) · [Reactome](https://reactome.org/content/detail/R-HSA-3321883)
- **Nucleoplasm.** Antibody HPA034536 stained the nucleoplasm in A-431, U-251MG and U2OS cells. These observations use one antibody, with a gene-level immunofluorescence reliability grade of Approved. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000005302-MSL3/subcellular)
- **WFS1 interaction.** IntAct records three two-hybrid observations for the human MSL3–WFS1 pair from PMID:32814053. These are three observations within one screen. The study does not establish a physiological role for the pair. [Interaction screen](https://pubmed.ncbi.nlm.nih.gov/32814053/)
- **Electronic annotation sources.** The InterPro2GO and UniProt subcellular-location entries reproduce the mapping lines. The two ARBA entries identify the input conditions matched by Q8N5Y2. [Gene Ontology mappings](https://geneontology.org/docs/download-mappings/)
