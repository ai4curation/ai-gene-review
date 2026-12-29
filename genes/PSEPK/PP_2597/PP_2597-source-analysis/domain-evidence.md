# PP_2597: InterPro match inspection

Retrieved: 2026-12-13T22:07:39.083558+00:00

Protein: Q88JQ2; taxon 160488; length 203

Sequence SHA256: 3caf6a208bd21a66c8af30bc0afe21e458ae5ef89c9f074fbe70dbf45722920f

The live InterPro sequence exactly matches the retained UniProt sequence.

| Entry | Type | Matched residues | Signature database |
| --- | --- | --- | --- |
| IPR009057 | homologous_superfamily | 10–71 | ssf |
| IPR015893 | homologous_superfamily | 7–202 | cathgene3d |
| IPR036271 | homologous_superfamily | 85–201 | ssf |
| IPR050109 | family | 4–133 | panther |

Sources:
- https://www.ebi.ac.uk/interpro/api/protein/uniprot/Q88JQ2/
- https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/Q88JQ2/
- https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050109/

## Functional interpretation

InterPro assigns Q88JQ2 to the TetR-like family IPR050109 at residues 4–133, with an N-terminal homeodomain-like match at 10–71 and a C-terminal TetR-like superfamily match at 85–201. The accession, taxon and full sequence were checked against the retained UniProt record, not merely joined by a name.

The IPR050109 family description states: "The homeobox-like domain binds DNA through a helix-turn-helix (HTH) structure". Its characterized members include multiple transcriptional regulators, but also SlmA, a DNA-associated cell-division inhibitor. Therefore the architecture supports a computational TetR-like transcription-factor assignment but does not prove regulatory activity or identify a specific physiological role. The 4–133 family match is partial, and no score is reported in this API response. The CATH-Gene3D 7–202 match is reported as returned, not interpreted as an experimentally delimited C-terminal domain.

The conserved architecture supports a generic, explicitly inferred DNA-binding transcriptional-regulator role for PP_2597. It does not establish a target promoter, activation or repression, a ligand, or a regulated pathway. No antibiotic-resistance, pyrimidine-catabolism or cell-division claim is transferred from individual family members. The absence of a canonical TetR_N Pfam or PROSITE DNA-binding feature in the retained UniProt record remains a limitation. The InterPro GO mapping was inspected but is not counted as independent evidence.

## Reproduction

Run `python genes/PSEPK/PP_2597/PP_2597-source-analysis/inspect_interpro.py` from any directory. It checks the live sequence against the retained local record and prints the compact match table and the live IPR050109 family description used above. It does not overwrite this retained report or save full API payloads. Live database changes can change the result; this document records the retrieval above.
