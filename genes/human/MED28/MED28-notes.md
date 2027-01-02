# MED28 evidence notes

Proximal tail (magicin/EG-1), with a separate cytoskeletal role.

## Mediator complex context

- [source: PMID:9989412 "Here we describe a new human factor, CRSP, that is required together with the TAF(II)s for transcriptional activation by Sp1."]
- [source: PMID:11559591 "The removal of human Mediator abolished transcription by RNA polymerase II."]
- [source: PMID:16595664 "TFIIB recruitment is Mediator-dependent, whereas Mediator recruitment is TFIIB-independent"]
- [source: PMID:33958484 "The 26-subunit Mediator stimulates transcription and cyclin-dependent kinase 7 (CDK7)-mediated phosphorylation of the Pol II C-terminal domain (CTD)."]

## MED28-specific evidence

- [source: PMID:15467741 "Magicin, similar to merlin, associates with the actin cytoskeleton as determined by cofractionation, immunofluorescence and electron microscopy."]
- [source: PMID:15467741 "We report a novel protein as a merlin-specific binding partner that we have named magicin (merlin and Grb2 interacting cytoskeletal protein) and show that the two proteins interact in vitro and in vivo as well as colocalize beneath the plasma membrane."]
- [source: PMID:34506481 "In particular, subunits MED27, MED29 and metazoan specific subunits MED28 and MED30, were observed to form the proximal part of the Tail module"]

## UniProt curated statements

- [source: file:human/MED28/MED28-uniprot.txt "Component of the Mediator complex, which is composed of MED1, MED4, MED6, MED7, MED8, MED9, MED10, MED11, MED12, MED13, MED13L, MED14, MED15, MED16, MED17, MED18, MED19, MED20, MED21, MED22, MED23, MED24, MED25, MED26, MED27, MED29, MED30, MED31, CCNC, CDK8 and CDC2L6/CDK11."]
- [source: file:human/MED28/MED28-uniprot.txt "May be part of a complex containing NF2/merlin that participates in cellular signaling to the actin cytoskeleton downstream of tyrosine kinase signaling pathways."]
- [source: file:human/MED28/MED28-uniprot.txt "Forms a ternary complex with NF2/merlin and GRB2. Binds to actin."]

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
