# Human mitochondrial ribosomal protein mL44

## Structures and aligned sites

The human Q9H9J2 chain has 22, 20 and 23 distinct residue pairs within 4 Å of the 16S rRNA in 3J7Y, 7QI4 and 6ZM5. Corresponding counts at the mL43 interface are 54, 58 and 53. The UniProt duplex RNA-binding motif spans residues 236–306. Its nearest residue to the 16S RNA lies 13.85–14.06 Å away across the three assemblies. The full-length protein engages RNA through other residues. The distances in 6ZM5 also place mL44 39.74 Å from the observed OXA1L tether. Yeast 3J6B supplies a separate structural comparison. Author residue identifiers and polymer numbering are printed together in the contact table.

FR3D assigns cis Watson–Crick/Watson–Crick pairs to 4 of 12, 5 of 12 and 6 of 14 rRNA residues at the three mL44 interfaces. This analysis identifies paired nucleotides in the folded rRNA contact patch. It cannot resolve selectivity for an RNA duplex as a substrate.

In the pinned PANTHER 19.0 alignment, the human residues corresponding to E. coli RNase III active sites D45/E117 and Mg-binding residues E41/D114 are T130/F196 and S126/Q193. All four sites have a unique residue mapping. The result supports loss of canonical RNase III chemistry. It is a sequence comparison.

From this directory, with the repository dependencies and PANTHER 19.0 data available, regenerate the tables with these commands. PDBe and RCSB supply the protein identity, coordinates and primary citation. The contact script reports mmCIF hashes. The FR3D script obtains pair assignments from RNA 3D Hub. The alignment script obtains the reviewed bacterial site features from UniProt.

```bash
python chains.py > chains.tsv
python contacts.py > contacts.tsv
python duplex.py > duplex.tsv
python rnase_sites.py > rnase_sites.tsv
python participants.py > participants.tsv
python sources.py > sources.tsv
```

## Source workbooks and annotation provenance

The human MitoCarta workbook calls matrix for Q9H9J2 with APEX_matrix evidence. MitoCoP Table S1 identifies MRPL44 in protein group 10475 and its human mitochondrial inventory. Baltz Table S1 identifies the human accession in the oligo(dT)-captured interactome. Each extractor records the SHA-256 digest of its input. Download the original workbooks and run the indicated commands.

- Run `python mitocarta.py human.mitocarta3.0.xls > mitocarta.tsv` with the [MitoCarta3.0 human workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls).
- Run `python mitocop.py mmc2.xlsx > mitocop.tsv` with the [MitoCoP Table S1 workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).
- Run `python baltz.py mmc1.xls > baltz.tsv` with the [Baltz et al. Table S1 workbook](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1).

The Reactome table verifies the path from each of the 13 translation events through the compartment-labeled 39S complex to the individual MRPL44 entity. The source-mapping table records InterPro2GO, UniProt vocabulary mappings, matched ARBA inputs, mouse ortholog records, and gene-level HPA assay reliability alongside the antibody and cell-line results.
