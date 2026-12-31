# Alternative starts at PP_3234

Run `python compare_starts.py` to retrieve the CDS features from the versioned GenBank and RefSeq chromosome records, translate their annotated DNA, and compare the nested coding regions. Coordinates are one-based and inclusive.

```text
AE015451.2 PP_3234 3671196..3671891 AAN68841.1 231 aa
NC_002947.4 PP_RS16860 3671331..3671891 WP_049587895.1 186 aa
The RefSeq start is 135 nucleotides (45 codons) downstream of the GenBank start.
The downstream start codon is ATG. The remaining 185 residues are identical.
```

The annotated UniProt SHSP domain spans residues 116–230 of Q88HW9, corresponding to residues 71–185 of the shorter RefSeq model. The two records establish alternative annotated starts. The native initiation site remains unresolved. [GenBank AAN68841.1](https://www.ncbi.nlm.nih.gov/protein/AAN68841.1) · [RefSeq WP_049587895.1](https://www.ncbi.nlm.nih.gov/protein/WP_049587895.1) · [UniProt Q88HW9](https://www.uniprot.org/uniprotkb/Q88HW9/entry)

## Translation evidence

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The [PP_3234 footprint row](RS-counts.csv) is the header and single matching locus from the [authors’ count matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). It records reads in all three samples against PP_RS16860 (561 coding nucleotides including the stop). The counts are summed by gene and cannot distinguish the two starts.
