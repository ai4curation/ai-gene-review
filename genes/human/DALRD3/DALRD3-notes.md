# DALRD3 curation notes

## Substrate recognition

Human DALRD3 associates with METTL2A and METTL2B and enriches the arginine isoacceptors with CCU and UCU anticodons. The methyltransferase supplies the catalytic activity and DALRD3 supplies substrate specificity. In HEK293T purifications, adding DALRD3 increased recovery of those tRNAs with METTL2. Deleting DALRD3 in HAP1 cells depleted the m3C modification. Removing either the N-terminal region or the DALR domain prevented complementation. The biochemical studies distinguish RNA binding from ATP-dependent charging of tRNA with arginine. [Lentini et al., Figures 2–5](https://doi.org/10.1038/s41467-020-16321-6)

Fibroblasts homozygous for R517C retain roughly a quarter of the normal arginine-tRNA modification. The variant also lowers protein abundance and reduces co-purification of METTL2 and tRNA. The experiments establish a functional requirement for the residue in the normal protein but do not distinguish a direct RNA contact from an effect on folding or complex assembly. [Missense-variant study, Figures 2 and 3](https://doi.org/10.1016/j.xhgg.2024.100377)

## InterPro domain mappings

IPR008909 and IPR009080 describe anticodon-binding domains. Their GO mappings include activities of intact class I aminoacyl-tRNA synthetases. DALRD3 has the RNA-recognition domain but lacks the synthetase catalytic motif. Its transfer-RNA substrate is a polymer and is distinct from a free nucleotide or ATP. The human protein therefore provides a counterexample to transfer of charging and nucleotide-binding annotations from these signatures alone. [IPR008909](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR008909/) · [IPR009080](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR009080/) · [Human catalytic-domain comparison](https://doi.org/10.1038/s41467-020-16321-6)

## PANTHER scope

PTHR16043 release 19.0 has 26 leaves, one per species, all in SF1. PTN000411466 splits into 22 deuterostomes and four arthropods. Human Q5D0E6 is the experimental seed for both root annotations. In the family alignment, human Arg517 maps to column 510 (one-based) and all 26 leaves have arginine in that column. Fly CG8097 (Q9VXT0) and beetle A0A139WM81 each carry the DALR anticodon-binding domain and the DALRD3 family signature. This supports general tRNA recognition, while neither the motif nor domain membership identifies a particular methyltransferase partner or tRNA modification in insects. The two IBA rows in the fly GOA record trace back to the human seed. The vertebrate distribution described in the 2020 paper predates this release tree. [Fly protein](https://www.uniprot.org/uniprotkb/Q9VXT0/entry) · [Beetle protein](https://www.uniprot.org/uniprotkb/A0A139WM81/entry) · [Human Arg517 experiment](https://doi.org/10.1016/j.xhgg.2024.100377)

The source export includes independent IntAct and UniProt submissions for each of the METTL2A and METTL2B interactions. Each submission is retained in the review. I checked the primary literature directly after the configured deep-research providers were unavailable.
