# PTHR13428 family evidence

The PANTHER 19.0 tree has 48 leaves in 31 species. Its SF15 contains Q9N368, A8XIX5 and A0A2A6BYD3. All three now map to PTHR48036 in UniProt. The historical PAINT records also refer to nodes in more than one release tree. PTN005357033 resolves to PTHR47808 (59 leaves), while PTN000755902 resolves to PTHR48036 (138 leaves). The accession-level table distinguishes amoebal Src1 (Q54C61) on the first tree from Q54QQ7 on the PTHR13428 tree. [Release and accession records](family.tsv)

Human MAN1 binds receptor-regulated SMADs. “In this study, we determined the crystal structures of the SMAD2–MAN1 and SMAD1–MAN1 complexes and analyzed the structural basis for the R-SMAD recognition mechanism by MAN1.” [PMID:30321401](https://pubmed.ncbi.nlm.nih.gov/30321401/)

The primary reference sequence is Q9Y2U8. The local alignment of residues 741–905 tests W765, Q766, Y835, V836, W855 and L860. Mouse, chicken and zebrafish preserve all six. Fly MAN1 carries Ile at the position of human Val836. Across all 19 SF10 release sequences, 17 preserve all six residues. The Asp substitution in A0A8J1MNV7 and missing alignment coverage in A0A9L0TEQ7 leave their binding competence open. [Alignment results](family.tsv)

Fission yeast Rsd1 supplies the U1-binding experiment. “The U1 snRNP core protein U1A binds to a novel SR-like protein, Rsd1, which has homologs implicated in transcription.” [PMID:22064476](https://pubmed.ncbi.nlm.nih.gov/22064476/)

Run `python interpro/panther/PTHR13428/family.py` from the repository root to regenerate the tab-separated results. The script reads the pinned PANTHER 19.0 SQLite database, queries UniProt accessions and uses a local BLOSUM62 alignment with gap opening −10 and extension −0.5. The last two columns of each UniProt interface row are paired positions and identities. A dash in the release interface field denotes a reference site outside the paired alignment.
