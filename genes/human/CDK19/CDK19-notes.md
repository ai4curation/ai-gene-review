# CDK19 evidence notes

Paralogous catalytic subunit of the kinase module.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## CDK19-specific evidence

- [source: PMID:25344755 "Cyclin C activates an 'orphan' CDK19 kinase, as well as CDK8 and CDK3."]
- [source: PMID:31495563 "Unexpectedly, CDK8 and CDK19 regulated different gene sets via distinct mechanisms."]
- [source: PMID:37378433 "both enzymes protected their binding partner cyclin C from proteolytic degradation in a kinase-independent manner"]
- [source: PMID:32330417 "These individuals presented with hypotonia, global developmental delay, epileptic encephalopathy, and dysmorphic features."]

## UniProt curated statements

- [source: file:human/CDK19/CDK19-uniprot.txt "Interacts with MED12; this interaction allosterically activates CCNC-CDK19"]
- [source: file:human/CDK19/CDK19-uniprot.txt "Cytoplasm, perinuclear region"]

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
