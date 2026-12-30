# Contacts between human RRP15 and precursor 28S rRNA

Human pre-60S state A2 contains 7 distinct RRP15 (NG)–28S rRNA (L3) residue pairs with heavy atoms within 4.0 Å.
The interface includes 5 RRP15 residues and 6 28S nucleotides.

The nucleolar state A2 reconstruction places human RRP15 against the 28S region of the precursor. A coordinate contact supports binding within this particle. It does not measure affinity, RNA cleavage or binding to free RNA. [8FKQ coordinates](https://files.rcsb.org/download/8FKQ.cif.gz) · [Primary study, PMID:37410842](https://pubmed.ncbi.nlm.nih.gov/37410842/)

Run `python check_contacts.py 8FKQ.cif.gz` with Biopython and SciPy. The script checks the deposited chain and entity names, selects heavy atoms in model 1 and counts distinct residue pairs for protein label chain X and RNA label chain C. Input gzip SHA-256 is `5868cfce1826452f197c294de3a53f217fdeac817e6514b7cb2e8b0031db0ff1`.
