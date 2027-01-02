# Human mitochondrial uS5m RNA contacts

Human uS5m forms 107 residue pairs within 4.0 Å of 12S rRNA in 3J9M, 136 in 7QI4 and 136 in 6ZM5. In 7QI4 and 6ZM5, the Lys260 side-chain nitrogen contacts a phosphate oxygen of 12S rRNA A1287 at 2.21 Å and 2.31 Å, respectively (author numbering). In 3J9M, Thr230 contacts the phosphate of the same nucleotide.

In 7QI4 human uS5m forms 22 residue pairs within 4.0 Å of messenger RNA, including Arg264 NH1 to U13 O2 at 2.55 Å. In 6ZM5 there are 15 such pairs, including Ser197 backbone O to A26 N6 at 2.35 Å. Both models place uS5m directly against the message. The closest modeled tRNA atom in each of these structures is farther than 7 Å from uS5m. No mRNA is modeled in 3J9M.

Run `python contacts.py` to reproduce `contacts.tsv`. The script uses the PDBe mapping for P82675 to identify the protein entity in each deposit. It reads RNA entity names from PDBe and measures model 1 heavy atoms in the original coordinates. The table gives the structure checksum, deposited chain and entity IDs, author and polymer residue numbers, and nearest atom pair. The 4.0 Å threshold counts each residue pair once. Contact geometry alone does not measure RNA affinity or the effect of an amino acid substitution.

## Mitochondrial inventories

MitoCarta3.0 assigns human MRPS5 (P82675) to the matrix in row 328 of its human inventory. MitoCoP Table S1, worksheet B row 635, identifies MRPS5 in the mitochondrial high-confidence proteome. The four consecutive original cells are preserved in `mitocop.tsv`. Run `python mitocarta.py human.mitocarta3.0.xls` and `python mitocop.py mmc2.xlsx` to verify the rows and workbook hashes. [MitoCarta workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

## uS5 family assignments and sequence comparisons

PANTHER 19.0 places human MRPS5 (P82675) at PTN002492420 in PTHR13718:SF90 and human cytosolic RPS2 (P15880) at PTN002492411 in SF93. Mouse Q99N87, bovine Q2KID9, budding yeast P33759, Arabidopsis chloroplast P93014 and E. coli P0A7W1 all carry SF61. Thus SF61 spans proteins in three ribosome compartments. The Arabidopsis reference protein Q6GKU7 (At1g64880, SF110) and P93014 (At2g33800, SF61) descend from opposite children of the flowering-plant duplication PTN000749988. The corresponding daughter nodes are PTN001416608 (27 leaves) and PTN000346917 (39 leaves).

The PTHR13718 alignment maps human Lys260, Arg264, Gly313 and Val336 to columns 233, 237, 285 and 311, respectively. Mouse and bovine uS5m share all four amino acids. Yeast Mrps5 has methionine at the Arg264 column and Arabidopsis chloroplast RPS5 has valine there. The residue at a single contact cannot establish the cellular compartment.

In the separate ten-leaf PTHR48277 sequence tree, horse F6TA96 aligns across all 430 human positions with 365 identities. Xenopus tropicalis F6R468 aligns over 367 residue pairs with 256 identities. Marchantia A0A2R6WF49 and Klebsormidium A0A1Y1I0T2 align over 154 and 168 pairs, with 50 identities each. Both plant matches include the conserved uS5 region. Their shorter matches provide less evidence about organelle targeting or the extended human messenger-RNA interface.

Run `python families.py > families.tsv` from this directory in the repository environment with the PANTHER 19.0 release installed. Each row gives the actual sequence-tree leaf and root branch. Pairwise local alignments use full sequences, BLOSUM62 and gap penalties of 11 for opening and 1 for extension. The four site columns come from the PTHR13718 release alignment, with human positions matched unambiguously to its full sequence. Dots indicate a different alignment. Coordinates and column numbers are one-based. The [InterPro protein match](https://www.ebi.ac.uk/interpro/api/entry/panther/protein/uniprot/P82675/) spans human residues 57–427 under PTHR48277:SF1. That model assignment and the release-19 sequence-tree placement describe different classifications.
