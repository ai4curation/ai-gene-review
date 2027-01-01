# Evidence for the MCFD2 and CGREF1 family review

The PANTHER 19.0 tree includes 78 leaves in eight subfamilies. SF14 contains 22 leaves, including human MCFD2 and mouse Mcfd2. SF15 contains 19, including human CGREF1 and rat Cgref1. Both Xenopus species have an SF16 locus as well as at least one SF14 locus. The separate InterPro family count covers all matching proteomes. The rat accession P97586 maps to RGD:620801 and the Cgr11 cell-aggregation study.

All 12 Reactome references on the human MCFD2 location rows lead to an explicit compartment-tagged MCFD2 entity. R-HSA-947991 uses a catalyst path. The budding and fusion events have separate input and output paths with distinct compartments. These are modeled physical-entity locations. A receptor-bound protein can associate with the luminal face of a membrane without spanning it.

The IntAct extract matches human target accession, exact partner or submitted isoform, and publication. The 2003 MCFD2 record tests a primate LMAN1 partner. The BioPlex paper returned no matching IntAct row. Its published 293T network contains the MCFD2–LMAN1 edge. A GO location mapping, an EF-hand mapping, or a binary screen hit does not by itself establish a more specific molecular activity.

Regenerate the tables from the repository root with the PANTHER 19.0 SQLite cache available. The interaction tables preserve the database's construct and assay labels.

```sh
dir=interpro/panther/PTHR23104/bioinformatics
python "$dir/family_members.py" > "$dir/family_members.tsv"
python "$dir/ortholog.py" > "$dir/ortholog.tsv"
python "$dir/mappings.py" > "$dir/mappings.txt"
python "$dir/reactome_paths.py" > "$dir/reactome_paths.tsv"
python "$dir/interactions.py" > "$dir/interactions.tsv"
python "$dir/bioplex.py" > "$dir/bioplex.tsv"
```
