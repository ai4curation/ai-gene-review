# Human and mouse mL51 in the mitochondrial large ribosomal subunit

In human 7QI4 and 6ZM5, mL51 forms 92 and 87 residue–nucleotide contacts, respectively, with mitochondrial 16S rRNA, using a 4 Å cutoff between heavy atoms. The modelled N-terminal segment at residues 32–52 contributes 22 and 21 of these pairs; it also contacts uL4m in each model. The mouse 9HCG particle has 71 mL51–16S pairs. In human 7QI4 the PDB author number U1766 corresponds to polymer position 96. The output gives both numbering systems, the PDBe molecule and chain assignments, and checks the author residue numbering of mL51 against its UniProt sequence. [Coordinates and contacts](structure.tsv)

The Haque et al. OXA1L study used bovine ribosomes. “Bovine mitochondria, mitochondrial 55 S ribosomes and ribosomal subunits (28 S and 39 S) were prepared as described previously (18).” The single peptide assigned to mL51 matches the bovine sequence through Ile104. Human Q4U2R6 has Ala at the same position. [PMID:20601428, Materials and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/#T1) · [UniProt sequences and PDBe mappings](orthologs.tsv)

MitoCarta records matrix-directed APEX labeling for Q4U2R6. MitoCoP distinguishes canonical group 6601 from group 44 containing two shorter protein products. Group 6601 has ambiguous membrane behavior; group 44 has no valid extraction ratios. The gene-level sheet merges the groups. Each Reactome reaction links to a 39S complex annotated to the inner membrane, and then to constituent Q4U2R6. The 39S term entails matrix localization through the mitochondrial ribosome. [Inventory rows](inventories.tsv) · [Reactome participant paths](participants.tsv) · [QuickGO relations](matrix_location.tsv)

Run from the repository root with requests, Biopython, NumPy, SciPy, openpyxl and xlrd. The contact script selects model 1, primary alternate locations, and polymer heavy atoms. It counts distinct residue pairs with at least one contact within 4 Å. Download the [MitoCarta 3.0 human workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) for the inventory step.

```sh
d=genes/human/MRPL51/MRPL51-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
for name in matrix_location orthologs participants structure; do
    python "$d/$name.py" > "$d/$name.tsv"
done
```

The accession and localization script retrieves PDBe chain assignments, the Human Protein Atlas antibody observations, UniProt accessions and gene identifiers, both external2go mappings, and the alignment of each shorter sequence to the canonical protein. Run `python genes/human/MRPL51/MRPL51-bioinformatics/records.py` from the repository root to regenerate [records.tsv](records.tsv).
