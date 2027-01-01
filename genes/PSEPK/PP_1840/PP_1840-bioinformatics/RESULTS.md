# PP_1840 and the experimentally characterized E. coli RraB

The [UniProtKB query](https://rest.uniprot.org/uniprotkb/search?query=%28%28proteome%3AUP000000556%29+OR+%28proteome%3AUP000000625%29%29+AND+%28xref%3Apfam-PF06877%29&fields=accession%2Corganism_id%2Clength%2Cxref_interpro%2Cxref_hamap%2Cxref_orthodb%2Csequence&format=tsv) returned one PF06877 protein in each reference proteome. The [original export](PF06877.tsv) includes both full sequences and the database assignments. Both proteins match the PF06877 domain. Only E. coli P0AF90 matches the HAMAP RraB family profile MF_01888. OrthoDB assigns the two proteins to different bacterial orthogroups. Q88LT7 is 110 residues (OrthoDB 6058276at2), and P0AF90 is 138 residues (7065464at2). The separate assignments limit transfer of inhibitor activity. Absence of a HAMAP match alone would not exclude it.

Run `python compare_rraB.py` with Biopython 1.85. The script computes a global BLOSUM62 alignment with gap opening −10 and extension −0.5. The denominator counts only positions occupied in both sequences.

```text
23/97 paired residues identical (23.7%)
Q88LT7 MSS-----QNDDISSNVLRQMKAGGFDFTQIHPIEFYAVFPD-EAGARRAAGQFR--GESLNAQVKELGDG------------AWHLELSKVMYATHGGIGDFEEAFEQLVT---PYGGEVEGWGV------------------KQERLTA
P0AF90 MANPEQLEEQREETRLIIEELLEDGSDPDALYTIEHHLSADDLETLEKAAVEAFKLGYEVTDPEELEVEDGDIVICCDILSECALNADL-------------IDAQVEQLMTLAEKFDVEYDGWGTYFEDPNGEDGDDEDFVDEDDDGVRH
```

The [source ribosome-profiling table](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) gives three replicate counts for PP_1840. The [archived row](RS-counts.csv) preserves the authors’ column names and locus alias. Its product description is a database label. The measurements establish translation of the locus. “P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/)
