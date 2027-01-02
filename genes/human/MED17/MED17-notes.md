# MED17 evidence notes

Head-module scaffold (TRAP80); a direct target of the p53, VP16 and USF1 activation domains.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## MED17-specific evidence

- [source: PMID:10198638 "In parallel with ligand-dependent interactions of nuclear receptors with the TRAP220 subunit, p53 and VP16 activation domains interact directly with a newly cloned TRAP80 subunit."]
- [source: PMID:33707221 "Med17, a scaffold subunit within MedHead, stabilizes the fixed jaw on one face and interacts with the RM1 and RM2 repeats of Med14 on the other"]
- [source: PMID:28223413 "We showed that USF1, a key transcription factor for FASN activation, directly interacted with the Mediator subunit MED17 at the FASN promoter."]
- [source: PMID:20950787 "A missense mutation in one of them, MED17, segregated with the disease state in the families and was carried by four of 79 anonymous Caucasus Jews."]

## UniProt curated statements

- [source: file:human/MED17/MED17-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]
- [source: file:human/MED17/MED17-uniprot.txt "Interacts with GATA1 and PPARG (By similarity)."]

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
