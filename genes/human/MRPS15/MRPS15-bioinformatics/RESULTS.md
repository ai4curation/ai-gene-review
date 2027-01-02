# Human uS15m in the small mitoribosomal subunit

The human uS15m chain contacts mitochondrial 12S rRNA in all three deposited models. The interface contains 85 distinct protein–nucleotide residue pairs within 4.0 Å in 3J9M, 90 in 7QI4 and 85 in 6ZM5. PDBe maps UniProt P82914 to author chain AL in each structure. The 12S molecule is author chain AA in each model. The two models that contain mRNA place it more than 40 Å from uS15m. The 3J9M deposition contains no modeled mRNA. These observations concern assembled mitochondrial particles.

In 7QI4 the Tyr155 hydroxyl of human uS15m lies 2.35 Å from the ribose O2′ of 12S rRNA C1038. The corresponding distances are 2.70 Å in 3J9M and 2.37 Å in 6ZM5. C1038 uses the deposited author numbering. Its polymer sequence number is 391 in 3J9M and 390 in the other two entries. The models establish a recurring contact, but give no measurement of the energetic contribution of the tyrosine hydroxyl.

Run `python contacts.py` to reproduce the measurements from model 1, or pass `--cif-dir` with cached lowercase mmCIF gzip files. The script resolves both molecule identities from PDBe, excludes hydrogen and deuterium, and counts a residue pair once if any two heavy atoms satisfy the cutoff. The table gives the atom names, both numbering systems and checksums of the uncompressed coordinate files. The associated structure reports are PMID:25838379, PMID:38769321 and PMID:33602856.

## Protein inventories

```yaml
transcribed_mitocarta:
  publication: PMID:33174596
  sheet: A Human MitoCarta3.0
  row: 50
  symbol: MRPS15
  accession: P82914
  subcompartment: Matrix
transcribed_mitocop:
  publication: PMID:34800366
  all_protein_groups_row: 689
  mitocop_1134_genes_row: 610
  symbol: MRPS15
  accession: P82914
  group: 5473
```

The MitoCarta workbook assigns a subcompartment. Inclusion in the MitoCoP inventory independently supports mitochondrial localization. Run `python mitocarta.py <human MitoCarta3.0 workbook>` and `python mitocop.py <MitoCoP Table S1 workbook>` to extract the source rows and report the workbook checksums.

## RNA interactome capture

The RBPbase human workbook identifies MRPS15 in the Castello HeLa RNA interactome capture experiment. The corresponding Baltz HEK293 result is negative. The positive experiment supports RNA association under the UV crosslinking and poly(A) selection conditions. It does not identify the nucleotide in contact with MRPS15 or assign the signal to a particular ribosomal particle.

```yaml
transcribed_rbpbase:
  human_workbook_sha256: 59822792d71641b1b5baccf0cf572f4752c599ce1baa0288431264f5a1b1bd46
  ENSG00000116898:
    RBPBASE000000009.1: {cell: F23404, experiment: Hs_HeLa-RIC, value: "YES"}
    RBPBASE000000007.1: {cell: D23404, experiment: Hs_HEK293-RIC, value: "no"}
```

The workbook inputs are [human MitoCarta3.0](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls), [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) and the [human RBPbase study matrix](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx). Run `python rbpbase.py <human RBPbase workbook>` to reproduce the two RNA capture calls above.
