# Anopheles gambiae WSCD family member AGAP003962

## Evidence in the mosquito

The [Q7Q297 record](AGAP003962-uniprot.txt) predicts a single transmembrane helix at residues 8–28 of the 319-residue reference isoform. Isoform B has an insertion at position 100, downstream of the predicted helix. InterPro also places residues 102–316 in the sialate O-sulfotransferase family IPR051589. Only the generic IPR000863 signature has an InterPro2GO mapping. [Protein-specific InterPro match](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051589/protein/uniprot/Q7Q297/)

The two [GOA rows](AGAP003962-goa.tsv) derive from the following mappings.

- [InterPro2GO](../../../rules/arba/_interpro2go.txt): `InterPro:IPR000863 Sulfotransferase domain > GO:sulfotransferase activity ; GO:0008146`
- [UniProt subcellular locations to GO, 6 July 2026](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go): `UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020`

Europe PMC returned no full-text hits for AGAP003962 or Q7Q297 on 25 December 2026. A title/abstract query including the fly homolog CG9164 also returned zero hits. I checked the primary vertebrate WSCD study manually after the automated research providers were unavailable.

## What the mouse experiments establish

The authors cloned both mouse coding sequences and expressed them in CHO cells. “Wscd1 and Wscd2 full-length cDNA was cloned by RT-PCR using total RNA from the E14.5 mouse embryonic brain (Supp_FigS2a).” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/) “To determine whether Wscd1 and Wscd2 were actually the SulT-Sias, the open reading frames of mWscd1 and mWscd2 were cloned into the pcDNA3.1-V5/His plasmid and used to transfect CHO cells.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/)

The enzymatic assays distinguished two acceptors. “These results indicate that mWscd1 shows SulT-Sia activity on Neu5Ac residue on GM1, while mWscd2 has no activity against GM1.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/) “These results indicate that Wscd2 shows SulT-Sia activity on TF, whereas Wscd1 has no effect on TF.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/)

The tagged proteins localized to the Golgi in the heterologous host. “V5-tagged mWscd1 and mWscd2 were expressed in CHO cells. They were co-immunostained with GM130 but not KDEL (Fig. 4). Thus, they were Golgi-localized, as predicted.” [PMID:35864127](https://pubmed.ncbi.nlm.nih.gov/35864127/)

The assayed enzymes sulfate glycan-bound sialic acid at O-8. The authors report, “In contrast, 8-O-sulfation occurs at the Sia-glycan level using 3′-phosphoadenosine 5′-phosphosulfate (PAPS) as a donor, forming 8-O-sulfated Sia (Sia8S)-glycans.” Free Neu5Ac and CMP-Neu5Ac gave no detectable sulfated product under the assay conditions. “For Neu5Ac and CMP-Neu5Ac, no SiaS derivative was detected by the fluorometric HPLC analysis of the reaction mixture with Wscd1 or Wscd2 (data not shown).” [PMID:35864127, Figures 5 and 7](https://pubmed.ncbi.nlm.nih.gov/35864127/)

## GO term specificity

On 25 December 2026, the QuickGO is_a descendant query returned GO:0008146 and 48 distinct live descendants. I checked their names, synonyms and definitions. GO:0001733 specifies galactosylceramide as the acceptor, GO:0050694 specifies galactose at O-3, and GO:0050698 specifies a proteoglycan. None describes sulfation of glycan-bound sialate at O-8. The term proposed in the review describes the reaction shared by the two mouse enzymes. IPR051589 makes a sialylated glycan the leading candidate in the mosquito. The evidence leaves both its physiological carrier and the position of sulfation open. [QuickGO descendants of GO:0008146](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008146/descendants?relations=is_a)

## Candidate PAINT request

The release 19.0 tree puts the mosquito and fly in SF5 and the mouse enzymes in SF8 and SF7. The pinned GAF had zero rows across all 145 PTHR45964 nodes. The same lookup on PTHR32295 recovered 34 rows, including IBD for GO:0009834 on PTN002087665. The script and results give the inputs, leaf identifiers and common ancestors. [Tree and PAINT evidence](AGAP003962-bioinformatics/RESULTS.md)

QuickGO records experimental sulfotransferase activity and Golgi membrane annotations for both mouse proteins from the study cited above. The fly record has an electronic membrane annotation and three ND roots. A PAINT curator could evaluate whether the enzymatic evidence and the conserved catalytic domain warrant a gain of GO:0008146 before the duplication. Acceptor specificity and Golgi residence lack corresponding insect evidence. [Mouse Wscd1](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q80XH4) · [Mouse Wscd2](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=D4PHA7) · [Fly CG9164](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9VXV9)
