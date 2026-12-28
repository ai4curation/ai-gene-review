# DHCH1 identity in the Friedlin reference genome

KEGG maps LMJF_26_0320 to NCBI Gene 5652762 and RefSeq XP_001684039. UniParc UPI0000539310 lists the active RefSeq as version 1, with the gene name LMJF_26_0320 and organism *Leishmania major* strain Friedlin.

RCSB polymer entity 1 of 4A26 (author chains A and B) names Q4Q9F9 and lists EC 1.5.1.5 and 3.5.4.9. Those fields identify the deposited protein. Murta et al. measured the two activities of purified DHCH1 independently. [Primary study](https://pubmed.ncbi.nlm.nih.gov/19183277/)

On 2026-12-28 the UniParc databases endpoint returned eight cross-references in one page. Both UniProtKB entries, Q4Q9F9 and A0A8J9XBH6, have `active: false`. A UniProtKB search for the Friedlin locus aliases or RefSeq accession across the species and strain taxon IDs returned a header and zero records. The module therefore uses the NCBI Gene selector. [UniProtKB status for Q4Q9F9](https://rest.uniprot.org/uniprotkb/Q4Q9F9.json)

## Source records

The following files contain the unedited response bodies. The RCSB query selects the entity, organism, chains, EC field and source accessions. The UniParc query selects database cross-references.

- [kegg-geneid.tsv](kegg-geneid.tsv) · [source query](https://rest.kegg.jp/conv/ncbi-geneid/lma:LMJF_26_0320)
- [kegg-proteinid.tsv](kegg-proteinid.tsv) · [source query](https://rest.kegg.jp/conv/ncbi-proteinid/lma:LMJF_26_0320)
- [4A26-entity-1.json](4A26-entity-1.json) · [source query](https://data.rcsb.org/graphql?query=%7Bpolymer_entity%28entry_id%3A%224A26%22%2Centity_id%3A%221%22%29%7Brcsb_id+rcsb_polymer_entity%7Bpdbx_ec+pdbx_description%7D+rcsb_polymer_entity_container_identifiers%7Buniprot_ids+auth_asym_ids+reference_sequence_identifiers%7Bdatabase_accession+database_name+provenance_source%7D%7D+rcsb_entity_source_organism%7Bncbi_taxonomy_id+scientific_name%7D%7D%7D)
- [UPI0000539310-databases.json](UPI0000539310-databases.json) · [source query](https://rest.uniprot.org/uniparc/UPI0000539310/databases?format=json&size=100)
- [friedlin-locus-uniprotkb.tsv](friedlin-locus-uniprotkb.tsv) · [source query](https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A5664+OR+organism_id%3A347515%29+AND+%28gene%3ALMJF_26_0320+OR+gene%3ALmjF.26.0320+OR+xref%3AXP_001684039.1%29&format=tsv&fields=accession%2Cgene_names%2Corganism_id%2Cprotein_name)
