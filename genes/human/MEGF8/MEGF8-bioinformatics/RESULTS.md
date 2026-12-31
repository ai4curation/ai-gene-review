# MEGF8 source mappings and interaction assays

Run `python mappings.py > mappings.tsv` and `python partners.py > partners.tsv` from this directory using the project environment. The mapping script retrieves the Gene Ontology external mappings and tests current UniProt ARBA input conditions against human Q7Z7M0. Each of the five rules matches the same three FunFam signatures. The lineage requirements differ. These inputs explain how the predictions were generated.

IntAct records a yeast two-hybrid screen and a HEK293T pull-down for each of the two human protein pairs in PMID:21078624. The experiment accessions in `partners.tsv` distinguish ataxin-7 from CACNA1A. Neither pair establishes the mechanism of SMO recruitment to MGRN1.

Run `python urine.py > urine.tsv` for the Gonzales laboratory's MEGF8 peptide count. Run `python prostatic.py > prostatic.tsv` for the independent accession and gene identification in row 504 of the Principe supplementary workbook. Both are identifications in extracellular vesicle preparations.

Run `python contexts.py > contexts.tsv` to retrieve the source annotations and look up the identifiers in OLS and UniProt. The nested groups preserve each source conjunction and each alternative. In particular, the four alternative axon-extension sites belong to a single ISS submission. The ISS sensory-axon fasciculation record carries UBERON:0011191 (ophthalmic vein), whereas the BMP signaling ISS row uses UBERON:0000348 (ophthalmic nerve).

Run `python structure.py > structure.tsv` to identify the polypeptides in the 9QRU composite reconstruction and the native interval of MEGF8 chain B. It contains human MOSMO, a MEGF8 fragment and MGRN1 plus a nanobody. The deposited complex has no SMO chain. Substrate recognition therefore requires the biochemical and functional evidence reported alongside the structure.
