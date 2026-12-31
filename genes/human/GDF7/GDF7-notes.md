# GDF7 (Q7Z4P5) — curation notes

LIGANDS_IN_SIGNALING campaign, batch 11. Human Growth/differentiation factor 7 (BMP-12), HGNC:4222.
No provider deep-research file available in this environment; research below is from the cached
publications, the UniProt record, and the GOA file.

## Summary of function

GDF7, also called BMP-12, is a secreted, disulfide-linked homodimeric TGF-beta/BMP-family ligand
[source: file:human/GDF7/GDF7-uniprot.txt "Homodimer; disulfide-linked"] (UniProt Q7Z4P5 CC:SUBUNIT) [source: file:human/GDF7/GDF7-uniprot.txt "Secreted"] (CC:SUBCELLULAR LOCATION). Unlike
GDF3 it is a clean BMP-type **agonist**.

Mazerbourg et al. deorphanised GDF7: recombinant GDF7 (with GDF6/BMP10) shows "bioactivities based on
the activation of Smad1/5/8-, but not Smad2/3-, responsive promoter constructs" and "their ability to
induce the phosphorylation of Smad1, but not Smad2" [PMID:16049014]. "overexpression of ALK3 or ALK6
conferred ligand signaling by GDF6, GDF7, and BMP10", and shRNA knockdown of "BMPRII and ActRIIA ...
suppressed the signaling of GDF6, GDF7, and BMP10" [PMID:16049014]. So GDF7 signals through BMP type I
receptors ALK3/BMPR1A and ALK6/BMPR1B with type II receptors BMPRII and ActRIIA/ACVR2A to activate the
SMAD1/5/8 (BMP) branch.

Broader (mouse/orthology) roles: dorsal (commissural) interneuron specification and axon guidance in
the developing spinal cord, and tendon/ligament (tenogenic) differentiation — GDF7/BMP12 is widely used
experimentally to induce tenogenesis. UniProt's own human function statement is only a weak By-similarity
note ("May play an active role in the motor area of the primate neocortex" [UniProt CC:FUNCTION,
ECO:0000250]), so I did not lean on it for support.

## Annotation decisions (highlights)

- Core MF: GO:0005125 cytokine activity (ACCEPT, IBA + PMID:16049014). No GO:0019901/receptor-binding
  row exists; the only binding row is bare GO:0005515 (partner UniProtKB:P37023/ACVRL1).
- GO:0005515 protein binding (IPI): REMOVE (protein-binding policy; bare, uninformative — interaction
  not disputed, captured by cytokine activity + BMP signaling rows).
- GO:0008083 growth factor activity (IEA, generic InterPro): MARK_AS_OVER_ANNOTATED — GDF7 is a
  differentiation/patterning ligand; no mitogenic role is reported (contrast GDF6, whose UniProt record
  states it controls proliferation and was KEEP_AS_NON_CORE).
- GO:0030509 BMP signaling pathway (IBA + IDA): ACCEPT (core BP).
- GO:0060391 positive regulation of SMAD protein signal transduction (IDA): ACCEPT (proximal output).
- GO:0032924 activin receptor signaling pathway (IDA, ActRIIA usage): KEEP_AS_NON_CORE (downstream is
  BMP/SMAD1/5/8).
- GO:0042802 identical protein binding (IEA): KEEP_AS_NON_CORE (disulfide homodimer).
- GO:0045893 positive regulation of DNA-templated transcription (IDA): KEEP_AS_NON_CORE (reporter readout).
- GO:0010628 positive regulation of gene expression (IEA): TOO_GENERAL (entailed by GO:0045893).
- GO:2001051 positive regulation of tendon cell differentiation (IEA from mouse): KEEP_AS_NON_CORE
  (well-established BMP12 tenogenic role; no primary tendon reference in the local cache, so no verbatim
  quote asserted, mirroring the GDF6 metanephros IEA-transfer pattern).
- GO:0090092 regulation of transmembrane receptor S/T kinase signaling (ARBA IEA): KEEP_AS_NON_CORE.
