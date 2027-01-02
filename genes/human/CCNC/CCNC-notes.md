# CCNC evidence notes

Cyclin C, the activating cyclin of both Mediator kinases.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## CCNC-specific evidence

- [source: PMID:25344755 "Cyclin C activates an 'orphan' CDK19 kinase, as well as CDK8 and CDK3."]
- [source: PMID:25344755 "These cyclin-C-CDK complexes phosphorylate the Notch1 intracellular domain (ICN1) and promote ICN1 degradation."]
- [source: PMID:25344755 "Genetic ablation of cyclin C blocks ICN1 phosphorylation in vivo, thereby elevating ICN1 levels in cyclin-C-knockout mice."]
- [source: PMID:21806996 "The CDK8 structure reveals a unique CycC recognition helix that explains the specificity of the CDK8/CycC pair and discrimination among the highly promiscuous binding in the CDK/cyclin family."]
- [source: PMID:15084261 "Here we show that a non-cdk8-associated cellular pool of cyclin C combines with cdk3 to stimulate pRb phosphorylation at S807/811 during the G0/G1 transition, and that this phosphorylation is required for cells to exit G0 efficiently."]
- [source: PMID:25609094 "Second, the addition of purified cyclin C to nonstressed permeabilized cultures rapidly induces mitochondrial fragmentation."]
- [source: PMID:25609094 "To regulate fission, a portion of cyclin C translocates from the nucleus to the cytoplasm, where it associates with Drp1 and is required for its enhanced mitochondrial activity in oxidatively stressed cells."]

## UniProt curated statements

- [source: file:human/CCNC/CCNC-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]
- [source: file:human/CCNC/CCNC-uniprot.txt "Binds to and activates cyclin- dependent kinases CDK8 and CDK19 that phosphorylate the CTD (C-terminal domain) of the large subunit of RNA polymerase II (RNAp II), which may inhibit the formation of a transcription initiation complex."]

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
