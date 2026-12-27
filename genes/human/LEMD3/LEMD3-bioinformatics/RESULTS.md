# MAN1 interaction and localization records

From this directory, run `python interactions.py` to regenerate `../LEMD3-intact-records.tsv`. It selects positive IntAct records with the PMID and partner listed in a LEMD3 IPI row. The output keeps accession suffixes, both taxon IDs, the detection method, complex expansion and the interaction accession. The O15198-2 observations identify the SMAD9 isoform. The interaction with Q9ULZ3 was observed by co-complex recovery with spoke expansion.

Run `python records.py` to regenerate `../LEMD3-source-records.tsv`. HPA076986 gives nuclear membrane staining in RT-4, SiHa, U2OS and KOLF2.1J. HPA reports a Supported gene-level reliability grade. The export also gives the InterPro2GO line for IPR035979, the GO cross-reference on UniProt location SL-0179, and the two ARBA condition sets matching human MAN1.
