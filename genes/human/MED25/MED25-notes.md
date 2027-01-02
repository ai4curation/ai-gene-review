# MED25 evidence notes

Tail module (ARC92/ACID1); a dedicated activator-binding surface.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## MED25-specific evidence

- [source: PMID:17641689 "We isolated MED25, which associates with retinoic acid (RA)-bound retinoic acid receptor (RAR) through the C-terminal nuclear hormone receptor (NR) box/LxxLL motif, and increases RAR/RXR-mediated transcription."]
- [source: PMID:17641689 "Recruitment of CBP and TRAP220 was diminished by the overexpression of a MED25 NR box deletion mutant, and by treatment with MED25 siRNA."]
- [source: PMID:17641689 "When tethered to a promoter, MED25 showed intrinsic transcriptional activity in its PTOV domain, which is likely accomplished by direct association with CBP."]
- [source: PMID:21378963 "A hydrophobic furrow, formed by a beta-barrel and two alpha-helices in MED25 VBD, interacts tightly with VP16 TADn."]
- [source: PMID:28728983 "The AD binds to a single site on MED25 and the DBD interacts with three MED25 sites, allowing for simultaneous binding of both domains in full-length ETV4."]
- [source: PMID:33707221 "We could only identify a single domain of Med25, the von Willebrand factor type A (vWA) domain, wedged in a pocket formed by Med16 and Med23"]
- [source: PMID:25792360 "co-immunoprecipitation experiment demonstrated that this mutation dramatically impairs MED25 interaction with the Mediator complex in mammalian cells"]

## UniProt curated statements

- [source: file:human/MED25/MED25-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]
- [source: file:human/MED25/MED25-uniprot.txt "Required for RARA/RXRA-mediated transcription."]
- [source: file:human/MED25/MED25-uniprot.txt "Interacts with CREBBP."]
- [source: file:human/MED25/MED25-uniprot.txt "Binds the Herpes simplex virus activator VP16."]

## Review decisions taken here

- **Coactivator and coregulator activity is complex-level.** Every human assay behind these
  rows used a purified multisubunit preparation (ARC, CRSP, DRIP, PC2, SMCC or TRAP), so the rows
  are accepted and the core function records `contributes_to_molecular_function`, not a function
  of the isolated subunit.
- **`GO:0005515` protein binding rows are removed** as uninformative, per the project's
  protein-binding policy, except where the partner identifies a specific activator-binding
  function; those are `MODIFY`. Removal does not dispute the interaction.
- **Nucleus rows are `TOO_GENERAL`** because this review accepts `located_in` nucleoplasm for the
  same protein, which entails them.
- **`GO:0032968` positive regulation of elongation** (NAS from the Mediator-depletion paper) is
  marked over-annotated for every subunit without elongation-specific evidence; MED26 is the
  exception and is accepted.
