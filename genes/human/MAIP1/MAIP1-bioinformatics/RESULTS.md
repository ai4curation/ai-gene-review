# MAIP1 source records

Run each Python script from the repository root. Each prints its same-named TSV to standard output. The scripts query public source records and select Q8WWC4 or reaction participants by accession.

- `records.py` extracts protein group 8704 from sheets 2 and 3 of MitoCoP Table S1 (PMID:34800366), antibody and cell-line data from HPA, the SL-0170 mapping and QuickGO term definitions. HPA064013 gave mitochondrial staining in CACO-2, PC-3 and U2OS. The IF reliability grade applies to the gene.
- `mitocarta.py` retrieves the human MitoCarta3.0 inventory. The MAIP1 row assigns the matrix. The evidence column reports the inventory's source categories.
- `reactome.py` walks input, output and catalyst participants of the three human reactions in the GOA file to the Q8WWC4 entity. Each path identifies the assigned compartment. Catalysis belongs to the named enzyme in the reaction.
- `intact.py` matches the publication and both human partners of imported interaction annotations against IntAct. Nine records cover three HuRI pairs. Published experiments and curated reactions supply the evidence for EMRE and the m-AAA association.
