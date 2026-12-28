# bS16m in the human mitochondrial small ribosomal subunit

In two human structures, Asn39 ND2 of bS16m approaches the phosphate oxygen of A841 of 12S rRNA. The minimum distances are 2.54 Å (3J9M) and 2.42 Å (7QI4). At a 4 Å cutoff the same models have 62 and 64 distinct amino-acid/nucleotide pairs at this interface. [Atom-pair results and input hashes](structure.txt)

In 7QI4, Cys26 SG of bS16m lies 2.31 Å from FE1 of FES 201 on author chain AT. The same deposited cluster contacts the sulfurs of mS25 Cys139, Cys141 and Cys149. In 3J9M there is no FES iron modeled within 3 Å of bS16m Cys26. [Coordinate calculation](structure.py)

All eleven Reactome events cited in the GOA inner-membrane rows contain the Q9Y3D3 protein entity (R-HSA-5368229) through the 28S particle (R-HSA-5368239). [Event-by-event participant paths](participants.tsv)

## Reproduction

Run from the repository root with the project environment. The coordinate analysis fetches deposited mmCIF files, selects model 1 primary-conformer heavy atoms and retains author chain and residue numbering. The Reactome analysis follows the specified event participants to the reviewed human protein.

```sh
b=genes/human/MRPS16/MRPS16-bioinformatics
python "$b/structure.py" > structure.txt
python "$b/participants.py" > participants.tsv
```

The [mapping extract](mappings.tsv) includes the three IPR000307 mappings, the SL-0173 location mapping and the FunFam/taxon conditions for each cited ARBA rule. The PDBe rows link the human and bovine accessions to author chains and give the observed human ranges of residues 10–125 in 3J9M and 10–128 in 7QI4. Regenerate it from the repository root with `python genes/human/MRPS16/MRPS16-bioinformatics/mappings.py > mappings.tsv`.

## Family and database records

The [release alignment](family.txt) lists all 207 accessions, with human residues Cys26 and Asn39 mapped to columns 12 and 25. It also lists the PAINT nodes and the number of sampled species. The [source records](records.tsv) identify MitoCoP protein group 11850, the Human Protein Atlas locations and cell lines, and the QuickGO donor or propagated rows used in the review. The MitoCoP workbook digest accompanies the extracted row.

Run the following from the repository root using the project environment and the configured PANTHER 19.0 release.

```sh
b=genes/human/MRPS16/MRPS16-bioinformatics
python "$b/family.py" > family.txt
python "$b/records.py" > records.tsv
```

## Matrix localization

The human MitoCarta3.0 inventory assigns Q9Y3D3 to the matrix. Its evidence column includes matrix-directed APEX. To reproduce the row and workbook hash, run `python genes/human/MRPS16/MRPS16-bioinformatics/mitocarta.py human.mitocarta3.0.xls` with xlrd. [Extracted row](mitocarta.tsv) · [Human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls)
