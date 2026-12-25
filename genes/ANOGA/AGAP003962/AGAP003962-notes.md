# Anopheles gambiae WSCD family member AGAP003962

## Evidence in the mosquito

The [Q7Q297 record](AGAP003962-uniprot.txt) predicts a single transmembrane helix at residues 8–28 of the 319-residue reference isoform. Isoform B has an insertion at position 100, downstream of the predicted helix. The two [GOA rows](AGAP003962-goa.tsv) derive from the following mappings.

- [InterPro2GO](../../../rules/arba/_interpro2go.txt): `InterPro:IPR000863 Sulfotransferase domain > GO:sulfotransferase activity ; GO:0008146`
- [UniProt subcellular locations to GO, 6 July 2026](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go): `UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020`

Europe PMC returned no full-text hits for AGAP003962 or Q7Q297 on 25 December 2026. A title/abstract query including the fly homolog CG9164 also returned zero hits. I checked the primary vertebrate WSCD study manually after the automated research providers were unavailable.

## What the mouse experiments establish

The authors cloned both mouse coding sequences and expressed them in CHO cells. “Wscd1 and Wscd2 full-length cDNA was cloned by RT-PCR using total RNA from the E14.5 mouse embryonic brain (Supp_FigS2a).” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/) “To determine whether Wscd1 and Wscd2 were actually the SulT-Sias, the open reading frames of mWscd1 and mWscd2 were cloned into the pcDNA3.1-V5/His plasmid and used to transfect CHO cells.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/)

The enzymatic assays distinguished two acceptors. “These results indicate that mWscd1 shows SulT-Sia activity on Neu5Ac residue on GM1, while mWscd2 has no activity against GM1.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/) “These results indicate that Wscd2 shows SulT-Sia activity on TF, whereas Wscd1 has no effect on TF.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/)

The tagged proteins localized to the Golgi in the heterologous host. “V5-tagged mWscd1 and mWscd2 were expressed in CHO cells. They were co-immunostained with GM130 but not KDEL (Fig. 4). Thus, they were Golgi-localized, as predicted.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/)

## Candidate PAINT request

Mosquito Q7Q297 and fly Q9VXV9 meet at the Diptera speciation node PTN001830838 in PTHR45964:SF5. Their common ancestor with either assayed mouse protein is the duplication node PTN002319451. The release 19.0 leaves are PTN002319468 for mosquito and PTN001830839 for fly. Mouse Wscd1 (Q80XH4, PTN000446481) and Wscd2 (D4PHA7, PTN000792149) occupy subfamilies SF8 and SF7. The pinned PAINT file has no annotation on any PTHR45964 node. [PANTHER 19.0 release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/) · [PAINT snapshot, 28 August 2026](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

QuickGO records experimental sulfotransferase activity and Golgi membrane annotations for both mouse proteins from the study cited above. The fly record has an electronic membrane annotation and three ND roots. A PAINT curator could evaluate whether the enzymatic evidence and the conserved catalytic domain warrant a gain of GO:0008146 before the duplication. Acceptor specificity and Golgi residence lack corresponding insect evidence. [Mouse Wscd1](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q80XH4) · [Mouse Wscd2](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=D4PHA7) · [Fly CG9164](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9VXV9)
