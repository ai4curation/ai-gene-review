# Which KT2440 locus corresponds to PAO1 Bra?

Run `python compare_bra.py` with Biopython. Each cell reports identical residues divided by aligned residue pairs in a full-length global BLOSUM62 alignment (gap opening −10, extension −0.5). Gaps are excluded from the denominator. The two KT2440 proteins in each row were aligned independently to the same PAO1 sequence.

| PAO1 protein and subfamily | KT2440 reviewed locus | KT2440 Bra locus |
|---|---|---|
| BraG (P21630, PTHR43820:SF4) | PP_0615 (Q88Q80, PTHR43820:SF2): 102/229 (44.5%) | PP_1137 (Q88NR8, PTHR43820:SF4): 204/233 (87.6%) |
| BraF (P21629, PTHR45772:SF11) | PP_0616 (Q88Q79, PTHR45772:SF3): 109/242 (45.0%) | PP_1138 (Q88NR7, PTHR45772:SF11): 221/255 (86.7%) |
| BraE (P21628, PTHR30482:SF20) | PP_0617 (Q88Q78, PTHR30482:SF17): 96/318 (30.2%) | PP_1139 (Q88NR6, PTHR30482:SF20): 304/417 (72.9%) |
| BraD (P21627, PTHR11795:SF371) | PP_0618 (Q88Q77, PTHR11795:SF442): 94/283 (33.2%) | PP_1140 (Q88NR5, PTHR11795:SF371): 255/307 (83.1%) |
| BraC (P21175, PTHR47151:SF3) | PP_0619 (Q88Q76, PTHR30483:SF6): 96/343 (28.0%) | PP_1141 (Q88NR4, PTHR47151:SF3): 258/369 (69.9%) |

PP_1137–PP_1141 match the PAO1 Bra subfamilies at all five positions and have higher sequence identity throughout. Sonawane et al. assign KT2440 BraDEFG to PP_1140–PP_1137. The PP_0615–PP_0619 locus encodes a paralogous importer. Its ATPases and permeases carry Liv-like signatures. PP_0619 and PP_1141 both carry IPR028081, but only PP_1141 carries the BraC-like cd06342 and IPR000709 signatures. PP_0619 also has a predicted Tat export signal and belongs to a different binding-protein family. The measured PAO1 ligand spectrum therefore cannot establish which amino acids PP_0619 recognizes. [KT2440 primary study](https://pubmed.ncbi.nlm.nih.gov/17021207/)

Full-length KT2440 target records and four PAO1 records are read from their gene folders. The FASTA supplies the remaining sequences and PANTHER placements. Each header gives the UniProt entry version for retrieval from UniSave, for example [BraE version 138](https://rest.uniprot.org/unisave/P21628?format=txt&versions=138). No network access is required. PANTHER 19.0 has no IBA rows for these five review targets. The subfamilies in the table are from the UniProt cross-references.

QuickGO lists neither GO:0015803 nor GO:0015807 among the other's is_a/part_of ancestors. The former specifies a branched side chain and the latter L stereochemistry. The two process annotations can therefore record complementary information. [Branched-chain amino acid transport](https://www.ebi.ac.uk/QuickGO/term/GO:0015803) · [L-amino acid transport](https://www.ebi.ac.uk/QuickGO/term/GO:0015807)
