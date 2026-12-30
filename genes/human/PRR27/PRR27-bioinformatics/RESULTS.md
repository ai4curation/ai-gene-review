# PRR27 in the human parotid exosome proteome

The published protein-group summary uses the clone name DKFZp686N12252. The peptide sequences in the corresponding group match the reviewed human PRR27 record. Positions below are one-based. This comparison establishes sequence compatibility and does not test uniqueness against the complete human proteome.

Download [Table S1](https://doi.org/10.1021/pr800658c.s001) and [Table S2](https://doi.org/10.1021/pr800658c.s002) from the supplements to PMID:19199708. Run `python match_peptides.py /path/to/tables` with xlrd 2.0.2. The script checks each file against the publisher’s checksum and reads the two original worksheets.

Table S1, row 3380: IPI00414884.3 | R.FPFIGEDDNDDGHPLHPSLNIPYGIR.N | 4 spectra | Q6MZM9 20–45

Table S1, row 3381: IPI00414884.3 | R.GFPFVPPSR.F | 2 spectra | Q6MZM9 108–116

Table S2, row 90: IPI00414884.3 | Hypothetical protein DKFZp686N12252 | 2 peptides | 6 spectra | 16% coverage | 219 residues

## Comparison with four salivary proteins

The two PRR27 peptides were also compared with the canonical human sequences for OPRPN (PROL1), SMR3A, SMR3B and MUC7. The search treats leucine and isoleucine as indistinguishable. Neither peptide occurs in any of these four sequences. Other proteins and isoforms were outside the comparison.

Download the [UniProt sequence table](https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AQ99935%20OR%20accession%3AQ99954%20OR%20accession%3AP02814%20OR%20accession%3AQ8TAX7%29&fields=accession%2Cgene_primary%2Csequence_version%2Csequence&format=tsv) as comparators.tsv and run `python match_peptides.py /path/to/tables --comparators comparators.tsv`. Results on 2026-12-27 were

```text
OPRPN Q99935 (sequence v2): 0/2 peptide matches
SMR3A Q99954 (sequence v2): 0/2 peptide matches
SMR3B P02814 (sequence v2): 0/2 peptide matches
MUC7 Q8TAX7 (sequence v2): 0/2 peptide matches
```
