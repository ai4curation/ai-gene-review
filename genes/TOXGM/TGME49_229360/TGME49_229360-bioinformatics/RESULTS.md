# TAL sequence comparison

ME49 S8F088 (550 aa) and RH-88 A0A7J6K441 (543 aa) have 539 identical residues in 550 alignment columns, with 4 substitutions and 7 gap columns.

Yeast P15019 K144 aligns to ME49 S8F088 K353. The lysine is required for activity in the yeast enzyme.

Run `python compare_records.py` from this directory. The script uses complete UniProtKB protein sequences, global BLOSUM62 alignment and affine gap costs. The RH-88 entry derives from genomic record KAF4641599.1. It serves as an RH reference for the tagged RHΔku80 protein. The authors did not sequence their fusion in the localization experiment.

[Yeast transaldolase, PMID 8109173](https://pubmed.ncbi.nlm.nih.gov/8109173/) · [RH-88 UniProt entry 18](https://rest.uniprot.org/unisave/A0A7J6K441?format=txt&versions=18)
