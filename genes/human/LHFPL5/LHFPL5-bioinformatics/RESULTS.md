# LHFPL5 interaction and transfer records

Run `python records.py` in this directory. It reads the adjacent human LHFPL5 GOA table and retrieves records from IntAct PSICQUIC, Ensembl Compara and UniProt. The output contains one row per publication and human partner accession in the imported protein-binding annotations, followed by the orthology and location mappings. It retains all interaction methods and IntAct accessions matched to each exact pair and publication. Both proteins must have taxonomy identifier 9606. Isoform suffixes are preserved.

On 2026-12-29, all 129 pairs by publication matched an IntAct record, covering 122 distinct partner accessions. HuRI accounts for 121 rows. PMID:25416956 accounts for two, PMID:25910212 for three, PMID:31515488 for two and PMID:33961781 for one. The final paper used affinity purification, which can recover indirect associations. The count is restricted to pairs annotated in the imported human LHFPL5 record.

Ensembl Compara returned a one-to-one ortholog relationship between human ENSP00000353346 and mouse ENSMUSP00000079598 with 98.1735% identity. The UniProt location entry for SL-0039 (cell membrane) maps to GO:0005886 (plasma membrane). The gene review separately cites the experimental localization evidence.

[IntAct PSICQUIC](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/) · [Ensembl Compara LHFPL5 orthology](https://rest.ensembl.org/homology/symbol/homo_sapiens/LHFPL5?target_species=mus_musculus;type=orthologues;sequence=none;content-type=application/json) · [UniProt SL-0039](https://www.uniprot.org/locations/SL-0039)
