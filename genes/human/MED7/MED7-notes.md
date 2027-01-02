# MED7 evidence notes

Middle module; CRSP33 of purified CRSP, and the docking site for phosphorylated MED1.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## MED7-specific evidence

- [source: PMID:9989412 "Cloning of genes encoding CRSP subunits reveals that CRSP33 is a homologue of the yeast mediator subunit Med7, whereas CRSP150 contains a domain conserved in yeast mediator subunit Rgr1."]
- [source: PMID:25383669 "Sequential affinity chromatography (Supplementary Fig. 1a,b) yielded a MED4--MED7--MED10--MED21--MED31 complex containing all essential subunits of the middle module"]
- [source: PMID:18391015 "We show that MED1 directly binds to the MED7 subunit and that ERK phosphorylation of MED1 enhances this interaction."]

## UniProt curated statements

- [source: file:human/MED7/MED7-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]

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
