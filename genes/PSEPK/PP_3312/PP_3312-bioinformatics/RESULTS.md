# PP_3312 coding boundaries and expression

The KT2440 sequence records assign different translation starts to the same HspZ locus. Both CDSs are on the reverse strand and share a stop. Q88HP1 follows AAN68919.1. Its initiator methionine aligns to an internal valine of WP_049587859.1. The next 128 residues match exactly. [GenBank AE015451.2](https://www.ncbi.nlm.nih.gov/nuccore/AE015451.2) · [RefSeq NC_002947.4](https://www.ncbi.nlm.nih.gov/nuccore/NC_002947.4) · [UniProt Q88HP1](https://www.uniprot.org/uniprotkb/Q88HP1/entry)

Running `python compare_models.py` retrieves the same interval from each versioned record and compares the annotated translations. The output is

```
AE015451.2 PP_3312 complement(3748955..3749344) AAN68919.1 129 aa
NC_002947.4 PP_RS17270 complement(3748955..3749458) WP_049587859.1 167 aa
The longer translation starts 38 residues upstream. At the aligned start, the short form has M and the long form has V. The remaining 128 residues are identical.
```

The [ribosome-footprint counts](RS-counts.csv) are the header and PP_3312 row from the [authors’ data matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). They document translation of the locus in all three samples. Its 504-nt feature matches the longer CDS, including its stop codon. Gene-level counts cannot distinguish translation initiation at the two candidate start sites. “P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/)
