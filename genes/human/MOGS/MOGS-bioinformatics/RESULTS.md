# Human MOGS and the PTHR10412 family

## Substrate specificity across the family

The PANTHER 19.0 tree and alignment contain 150 representatives from seven subfamilies. Human MOGS (Q13724) and budding yeast Cwh41p (P53008) align at the two acidic positions listed below. The yeast residues have mutagenesis evidence. The residues in the human record are assigned by similarity. [Yeast structural and activity study](https://pubmed.ncbi.nlm.nih.gov/23536181/)

| Human MOGS | Yeast Cwh41p | Alignment column (one-based) |
| --- | --- | --- |
| Asp583 | Asp601 | 537 |
| Glu807 | Glu804 | 748 |

SF11 contains both human MOGS and a pair of 488-residue spikemoss proteins at PTN007440062. D8QTR2 hydrolyzed mannosylglycerate and glucosylglycerate in the substrate assay. Its sister D8T3S4 matches it at 484 positions and carries a similarity-based functional assignment. Both carry proline at the human Asp583 column. Two longer spikemoss proteins, D8RUL9 and D8QXV8, fall in SF20 and retain both acidic residues. These observations distinguish the short MGH branch within SF11. The acidic pair by itself does not identify a protein's substrate. [Spikemoss enzyme study](https://pubmed.ncbi.nlm.nih.gov/23179444/) · [Release measurements](family.tsv)

Three subfamilies match a single release-19.0 clade exactly. These are SF16 (PTN002234617), SF19 (PTN007440083), and SF21 (PTN008499345). For SF10, SF11, SF17, and SF20, the lowest common ancestor also contains representatives assigned to other subfamilies. The `subfamily_ancestor` rows report both counts for each case. [Release measurements](family.tsv)

## Proteomics records

| Study and original data | Protein record | Measurement |
| --- | --- | --- |
| [Human parotid saliva, Table S2](https://ndownloader.figshare.com/files/4571341) | IPI00328170.9, GCS1 | 13 peptide sequences, 31 spectra |
| [Human urinary exosomes, study 2](https://esbl.nhlbi.nih.gov/UrinaryExosomes/) | NP_006293, GCS1 | 1 peptide |

The records support detection in each preparation. Neither study measured MOGS activity in the vesicles. [Parotid study](https://pubmed.ncbi.nlm.nih.gov/19199708/) · [Urinary study](https://pubmed.ncbi.nlm.nih.gov/19056867/)

## Reproducing the tables

Run the scripts from the repository root in the project Python environment. Each writes the TSV next to its source. The survey script additionally requires Beautiful Soup and xlrd 2.0.2 for the original XLS workbook.

```sh
python genes/human/MOGS/MOGS-bioinformatics/family.py
python genes/human/MOGS/MOGS-bioinformatics/mappings.py
python genes/human/MOGS/MOGS-bioinformatics/surveys.py
```

The family script reads the project's pinned PANTHER 19.0 release. It maps positions in the full human and yeast sequences to alignment columns, counts their states across all represented leaves, and compares the two full-length spikemoss MGH sequences. The mapping script extracts the InterPro, EC, Rhea and UniProt subcellular-location mappings and evaluates the two ARBA rules against Q13724. The survey script reads the accession row in the parotid workbook and matches the urinary entry to the authors' bibliography. URLs in the output tables identify the live database sources. [Mapping records](mappings.tsv) · [Proteomics records](surveys.tsv)
