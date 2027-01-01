# PTHR11092 sources

[PANTHER 19.0 reference tree](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz), SHA256 f39290bbcf84c0ef0aeac04dbc8ef2266db7621247313247fd11520aef5f5e25. Counts are for the reference tree. Selected leaves give node, organism code, accession and subfamily.

    PTN000120192 (LUCA) | 187 nodes | 99 leaves | 88 species | PTHR11092:SF0: 96 leaves, PTHR11092:SF2: 3 leaves
    PTN002476473 | HUMAN | Q9NRG7 | PTHR11092:SF0
    PTN007486692 | BRANA | A0A078J7S7 | PTHR11092:SF2
    PTN007486693 | BRANA | A0A078GTD3 | PTHR11092:SF2
    PTN004230171 | BRACM | M4DF49 | PTHR11092:SF2
    PTN002595200 | ARATH | Q9SJU9 | PTHR11092:SF0
    PTN000120242 | ECOLI | P77775 | PTHR11092:SF0

[3OH8 deposited molecules](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/3oh8) and [UniProt mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/3oh8). Structure, accession and deposited molecule types.

    3OH8 | A0A0F6WQT5 | polypeptide(L), water

## Dinucleotide-binding signatures and experimental evidence

UniProtKB cross-references retrieved on 2026-12-28 for four SF0 proteins and all three SF2 leaves. Each row is reproducible from the accession's UniProtKB JSON record, for example [YfcH](https://rest.uniprot.org/uniprotkb/P77775.json) and [Brassica M4DF49](https://rest.uniprot.org/uniprotkb/M4DF49.json). A dash denotes an unlisted cross-reference. The three structural classifications describe the same Rossmann-like domain.

Accession | PANTHER subfamily | Gene3D | InterPro | SUPFAM | Pfam | NCBIfam
--- | --- | --- | --- | --- | --- | ---
Q9NRG7 | PTHR11092:SF0 | 3.40.50.720 | IPR036291 | SSF51735 | PF01370 | TIGR01777
P77775 | PTHR11092:SF0 | 3.40.50.720 | IPR036291 | SSF51735 | PF01370 | TIGR01777
Q9SJU9 | PTHR11092:SF0 | 3.40.50.720 | IPR036291 | SSF51735 | PF01370 | TIGR01777
A0A0F6WQT5 | PTHR11092:SF0 | 3.40.50.720 | IPR036291 | SSF51735 | PF01370 | TIGR01777
A0A078J7S7 | PTHR11092:SF2 | 3.40.50.720 | IPR036291 | SSF51735 | — | —
A0A078GTD3 | PTHR11092:SF2 | 3.40.50.720 | IPR036291 | SSF51735 | — | —
M4DF49 | PTHR11092:SF2 | 3.40.50.720 | IPR036291 | SSF51735 | PF01370 | —

[Reviewed UniProtKB family members](https://rest.uniprot.org/uniprotkb/search?query=xref%3Apanther-PTHR11092%20AND%20reviewed%3Atrue&fields=accession%2Cft_binding&size=500&format=json), retrieved 2026-12-28. The query returned 26 entries. Four contained NADP(+) binding-site features. The evidence fields distinguish the human structure from the three transfers by similarity.

    Q9NRG7 (human) | NADP(+) | ECO:0000269 Ref.8 / ECO:0007744 PDB:4B4O
    Q9SJU9 (Arabidopsis GC1), Q17QH8 (cow), Q5M8N4 (mouse) | NADP(+) | ECO:0000250 UniProtKB:Q9NRG7
