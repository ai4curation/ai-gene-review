# Evidence for Aedes aegypti 15a-1

## Identification in the eggshell proteome

Marinotti et al. identified Q16KE2 (AAEL013027-PA, vitelline membrane protein 15a-1) in gel slices A, B, C and D from isolated eggshells. Additional file 1 records these identifications in Excel rows 6, 13, 20 and 29. The authors group 15a-1 with the known proteins of the inner vitelline membrane in the Results section. The dissection and mass spectrometry resolve the whole eggshell. The layer assignment also draws on the identity of the protein family. [Primary paper, Results and Additional file 1](https://doi.org/10.1186/1471-213X-14-15)

The adjacent `eggshell_rows.tsv` gives the original row number, gel slice, accession and reported protein description. To reproduce it, read worksheet “Sheet1 - Table 1” of the published `1471-213X-14-15-S1.xls`, select the exact accession Q16KE2 in column B and read the preceding slice heading in column A. The script checks the workbook SHA-256 and performs this selection with xlrd 2.0.2.

```sh
python eggshell_rows.py 1471-213X-14-15-S1.xls > eggshell_rows.tsv
```

## Comparison with the 15a-2 peptide

Neither the decapeptide reported by Borovsky et al. nor the decapeptide annotated in P19425 occurs in the 108-residue Q16KE2 precursor. The 1990 paper reports YDPAPPPPPP. The UniProt PEPTIDE feature PRO_0000044226 spans residues 20–29 of P19425 and yields DYPAPPPPPP. In Q16KE2 the short DYP and APPPPPP segments occur separately at residues 19–21 and 27–33, respectively. Coordinates are one-based and inclusive. Short shared segments cannot establish the presence of either complete peptide. This comparison tests sequence identity alone. [Borovsky et al.](https://pubmed.ncbi.nlm.nih.gov/2394318/) · [P19425](../../15a-2/15a-2-uniprot.txt) · [Q16KE2](../15a-1-uniprot.txt)

Run `python compare_peptide.py` with Biopython 1.85. It reads both committed UniProt entries and the [cached primary abstract](../../../../publications/PMID_2394318.md), extracts the published sequence and the annotated feature independently, and searches the complete Q16KE2 sequence for each.
