# BEAN1

## Membrane assignment and splice forms

The single imported human annotation comes from SL-0162. UniProt predicts a canonical helix at positions 36–56. Isoforms 2 and 3 lack residues 1–109. The source does not resolve an organelle. file:genes/human/BEAN1/BEAN1-uniprot.txt — “Membrane {ECO:0000305}; Single-pass membrane protein {ECO:0000305}.” file:genes/human/BEAN1/BEAN1-uniprot.txt — “FT   TRANSMEM        36..56
FT                   /note="Helical"
FT                   /evidence="ECO:0000255"” file:genes/human/BEAN1/BEAN1-uniprot.txt — “FT   VAR_SEQ         1..109
FT                   /note="Missing (in isoform 2 and isoform 3)"”

## Mouse binding assay and the human inference

Jolliffe et al. used a mouse embryonic expression library. PMID:11042109 — “In this study we have used a far-Western screen to identify embryonic proteins that interact with the WW domains in mouse Nedd4. We report here identification of eight Nedd4 WW-domain-interacting proteins from mouse embryonic cDNA expression libraries.” Figure 3A tested mouse Bean PY mutants against Nedd4 WW domains. PMID:11042109 — “When both PY motifs in Bean were mutated, the binding of WW domains was completely abolished.” Mouse UniProt assigns the experiment to isoform 2. file:genes/human/BEAN1/BEAN1-source-observations.md — “RP   NUCLEOTIDE SEQUENCE [MRNA] (ISOFORM 2), INTERACTION WITH NEDD4, AND”

Human isoforms 1 and 2 retain both motif tyrosines. Isoform 3 loses both complete motifs through its alternative tail. Neither human binding nor any ubiquitination of human BEAN1 was assayed in this paper. file:genes/human/BEAN1/BEAN1-source-observations.md — “Q3B7T3 | 259 aa | PPGY 145–148; PPPY 166–169” file:genes/human/BEAN1/BEAN1-source-observations.md — “Q3B7T3-2 | 150 aa | PPGY 36–39; PPPY 57–60” file:genes/human/BEAN1/BEAN1-source-observations.md — “Q3B7T3-3 | 208 aa | no PPxY” The family-wide comparison and script are in the source observations and bioinformatics directory.

## Human disease evidence

The SCA31 expansion is intronic on overlapping transcripts. PMID:19878914 — “The repeat insertion was located in introns of TK2 and BEAN (brain expressed, associated with Nedd4) expressed in the brain and formed RNA foci in the nuclei of patients' Purkinje cells.” Patient RNA foci are evidence of repeat-RNA pathology; they do not localize the wild-type protein or establish a neurodegenerative function for it. PMID:23607545 — “Taking these findings together, we conclude that the RNA foci containing BEAN1-direction transcript (UGGAA)n are associated with PC degeneration in SCA31.”

Rectal adenocarcinoma expression data measure an association and do not establish BEAN1 as a regulator of an immune pathway. PMID:39276259 — “READ tissues exhibited a marked increase in BEAN1 expression compared to normal tissues.”

## Search and comparators

Searched Europe PMC for BEAN1, brain expressed associated with NEDD4, mouse Bean and the SCA31 locus. Checked the available primary texts, UniProt alternative sequences and the PANTHER reference alignment. Human AMOTL1 provides a comparator for PY–WW recognition (GO:0050699); WBP-1 and WBP-2 were independent WW-domain ligands in the original mouse screen. Q3B7T3 has no activity in the production GO-CAM index. No second experimentally positioned human pathway participant justified a human pathway module.
