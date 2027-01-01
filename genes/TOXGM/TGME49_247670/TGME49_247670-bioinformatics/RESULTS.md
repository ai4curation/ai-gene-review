# Which ME49 protein was crystallized?

The CDS features of both versioned RefSeq records carry NCBI Gene ID 7899303. Both records describe conceptual translations. Lykins et al. identify the historical ME49 sequence by GI 237835673 and report residues 1–230 for the recombinant protein. RCSB's sequence cross-reference at the species level does not identify the current ME49 translation.

GeneID 7899303 links TGME49_047670 (XP_002367134.1, 230 aa) and TGME49_247670 (XP_018634973.1, 409 aa).
All 230 residues of XP_002367134.1 match the beginning of 4NU7 entity 1 (246 residues).
All 409 residues of XP_018634973.1 match S8G0B9.
The uninterrupted identical C-terminal segment spans XP_002367134.1 44–230 and S8G0B9 223–409 (187 residues).
4NU7 H37 lies outside the identical segment.
4NU7 D39 lies outside the identical segment.
4NU7 H71 maps to S8G0B9 H250.
4NU7 D182 maps to S8G0B9 D361.

The N-terminal sequences differ before the identical segment. This comparison transfers two of the four crystal ligand positions to S8G0B9. It does not establish equivalent sites for the other two. The sequence comparison cannot determine which translation occurs in ME49 parasites.

Run `python compare_models.py` from this directory in the project environment. The script reads both accession-version records and the RCSB polymer entity, checks them against the committed UniProt record and reports one-based inclusive coordinates.

[Historical ME49 record](https://www.ncbi.nlm.nih.gov/protein/XP_002367134.1) · [Later ME49 record](https://www.ncbi.nlm.nih.gov/protein/XP_018634973.1) · [RCSB structure](https://www.rcsb.org/structure/4NU7) · [Structural study](https://pubmed.ncbi.nlm.nih.gov/30345257/)
