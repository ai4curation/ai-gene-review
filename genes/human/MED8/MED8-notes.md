# MED8 evidence notes

Head module, and a BC-box protein that reconstitutes a ubiquitin ligase.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## MED8-specific evidence

- [source: PMID:12149480 "In this report we demonstrate (i) that mammalian MED8 is a subunit of the mammalian Mediator complex and (ii) that MED8 can assemble with Elongins B and C, Cul2, and Rbx1 to reconstitute a ubiquitin ligase."]
- [source: PMID:12149480 "Taken together, our findings are consistent with the model that MED8 could function to recruit ubiquitin ligase activity directly to the RNA polymerase II transcriptional machinery."]
- [source: PMID:25383669 "Following purification, we obtained a head module complex (MED6--MED8--MED11--MED17--MED18--MED20--MED22--MED30)"]

## UniProt curated statements

- [source: file:human/MED8/MED8-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]
- [source: file:human/MED8/MED8-uniprot.txt "May play a role as a target recruitment subunit in E3 ubiquitin-protein ligase complexes and thus in ubiquitination and subsequent proteasomal degradation of target proteins."]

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
