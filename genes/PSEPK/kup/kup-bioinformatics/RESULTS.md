# Evidence for KT2440 Kup

KT2440 PP_1200 (Q88NK7) and E. coli K-12 Kup (P63183) both contain the K_trans membrane domain and its C-terminal domain and belong to PTHR30540:SF79. Q88NK7 (636 aa) and P63183 (622 aa) share 320/622 identical aligned residue pairs (51.4%). This global alignment covers both domains. The alignment supports comparing KT2440 Kup with the assayed *E. coli* transporter. [E. coli Kup, version 139](https://rest.uniprot.org/unisave/P63183?versions=139&format=txt) · [Experimental evidence and assay contexts](../kup-notes.md)

The PANTHER snapshot assigns GO:0005886, GO:0015079 and GO:1990573 at PTN002412558, the PA0917 Kup leaf in PTHR30540:SF79. Its plasma-membrane and import terms are more specific than the membrane and potassium-transport terms in the corresponding merged GOA rows. UniRule UR000055575 version 51 names P63183 as its reference protein. The rule predicts inward transport and proton symport for the non-Enterobacterales branch. IPR003855 supplies a broader family assignment. [Source mappings](source-mappings.md)

The 332 insertion-mutant fitness scores for PP_1200 in the Borchert et al. matrix range from −0.292 (set12IT008) to +0.286 (set9IT020). Growth in those samples does not measure the ions that Kup moves. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Data at revision f68ee00](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

Run `python compare_kup.py P63183.txt raw_data/` with the versioned UniProt record and Borchert data linked above. The script uses a global BLOSUM62 alignment with gap opening −10 and extension −0.5. It counts positions occupied by two residues and reports the two extreme fitness scores with their experiment names.
