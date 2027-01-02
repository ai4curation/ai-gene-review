# PTHR12977 substrate pocket and PAINT coverage

Run `python genes/human/KMT5B/KMT5B-bioinformatics/family.py` from the checkout with the PANTHER 19.0 release database. The script maps five positions in canonical human KMT5B (Q4FZB7, sequence version 5) onto the PANTHER alignment and reads the corresponding model column in every tree leaf. The positions are the five sites with experimental mutagenesis features from PMID:24396869. The release sequence file also contains a Pristionchus pacificus sequence absent from the tree. The table counts tree leaves only.

All 21 SF12 leaves and all 17 SF11 leaves retain G229, S251, W264, F281 and F311 in the aligned columns. Human KMT5B and KMT5C have identical residues at these five positions despite differences in their cellular effects. These columns cannot distinguish the methylation products of the two human paralogs.

SF4 comprises 24 leaves distributed across the tree. The Drosophila enzyme Q9W5E0 matches all five human positions. Fission yeast Set9 (Q9USK2) has G, S, F, F and Y, respectively. Its independently measured H4K20 activity shows that exact identity at all five sites is unnecessary for the broad reaction. The Chlamydomonas reinhardtii SF4 sequence A0A2K3DFR2 has Q, Q, Q, V and L at the five columns. Its deep divergence limits interpretation of the individual alignments. This single green-algal leaf sits outside both opisthokont PAINT gains.

PTN008544621 contains all 21 SF12 sequences. PTN009004060 contains all 17 SF11 sequences. The common ancestor of the SF4 sequences is the 62-leaf family root. The two dated IBD rows at PTN000312154 cover 61 opisthokont leaves in 39 species. The H4K20 methyltransferase seeds span Bilateria and Dikarya. All five annotated nuclear seeds map to Bilateria. Published fission yeast Set9 chromatin recruitment supplies independent evidence on the fungal side.

## Human Protein Atlas

`hpa.py` retrieves the native HPA immunofluorescence captions and antibody provenance in `hpa.txt`. Images obtained with HPA038509 in several cell lines are replicates with the same antibody. They identify additional pools, while the nucleosomal binding and catalysis experiments establish the site of the enzyme's core activity.
