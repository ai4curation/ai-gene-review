# PRM3 source records

## UniProt controlled-location mappings

[SL-0191 Nucleus](https://rest.uniprot.org/locations/SL-0191.json), field `geneOntologies`

    [{"goId":"GO:0005634","name":"nucleus"}]

[SL-0468 Chromosome](https://rest.uniprot.org/locations/SL-0468.json), field `geneOntologies`

    [{"goId":"GO:0005694","name":"chromosome"}]

## Human–mouse orthology

[Ensembl Compara](https://rest.ensembl.org/homology/id/human/ENSG00000178257?target_species=mouse;type=orthologues;content-type=application/json). Fields are source species, gene and protein, target species, gene and protein, orthology type and taxonomic level.

    homo_sapiens | ENSG00000178257 | ENSP00000325638 | mus_musculus | ENSMUSG00000050058 | ENSMUSP00000059630 | ortholog_one2one | Euarchontoglires

## Human expression

[Human Protein Atlas](https://www.proteinatlas.org/ENSG00000178257.json), RNA tissue-specific nTPM. The entry has no subcellular imaging location or IF reliability grade.

    PRM3 | testis | 80.6
