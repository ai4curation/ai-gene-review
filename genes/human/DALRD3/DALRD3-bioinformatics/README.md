# DALRD3 Arg517 conservation

From the repository root, run `just fetch-panther-release` if the release 19.0 database is missing. From this directory, run `just results` to print the report or `just results | diff - RESULTS.md` to compare it with the retained output.

The script maps the full-length human sequence position to a unique PANTHER model column using the repository's `FamilyAlignment.embedding`. It reads that column for every tree leaf, including gaps in the count if present. The database manifest dates the tree/alignment archive to 25 March 2026 and the full-sequence archive to 2 April 2024. [PANTHER 19.0 alignments](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [PANTHER 19.0 sequences](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)

The family review uses the fly and beetle UniProt records for independent domain assignments. Both list IPR008909 (DALR anticodon-binding domain) and IPR037380 (DALRD3). The records are unreviewed, so these signatures provide sequence evidence for transfer. [Fly Q9VXT0, entry version 189](https://www.uniprot.org/uniprotkb/Q9VXT0/entry) · [Beetle A0A139WM81, entry version 31](https://www.uniprot.org/uniprotkb/A0A139WM81/entry)
