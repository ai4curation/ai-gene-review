# MED16 evidence notes

Tail module; contacts MED14 and the head module.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## MED16-specific evidence

- [source: PMID:33707221 "A concave surface on Med16 makes contact with both this site and Med14."]
- [source: PMID:33707221 "The rest of MedTail is formed by subunits Med16, Med23, Med24, and Med25."]
- [source: PMID:40081376 "Immunofluorescence assays demonstrated protein mislocalization from the nucleus to the cytoplasm for 16 of the 17 variants studied."]

## UniProt curated statements

- [source: file:human/MED16/MED16-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]
- [source: file:human/MED16/MED16-uniprot.txt "It is uncertain whether Met-1 or Met-13 is the initiator."]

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
