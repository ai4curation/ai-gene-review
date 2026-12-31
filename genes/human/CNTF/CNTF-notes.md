# CNTF (human, UniProt P26441) — review notes

Reviewed 2026-12-23. Status DRAFT. All 69 GOA rows reviewed; rows sharing a term share a verdict
(bare protein-binding rows split by partner).

## What the gene is

Ciliary neurotrophic factor, a cytosolic IL-6-family cytokine with no signal peptide
[source: PMID:1861138 "like these homologues, lacks an apparent secretion signal sequence"], acting through
CNTFR, gp130 and LIFR [source: PMID:36930708 "CNTF binds to CNTF receptor subunit alpha (CNTFRα) first and then assembles into a 1:1:1:1 quaternary signaling complex with gp130 and LIFR"]
or soluble CNTFR (PMID:7681218), and in human also IL-6R (PMID:12643274). Neuronal survival
[source: PMID:1883844 "High-purified recombinant human CNTF supported the survival of chick embryo parasympathetic, sympathetic and sensory neurons in culture at low picomolar concentrations."].

## Sources and limits

- `CNTF-uniprot.txt`; all 19 GOA PMIDs cached (full text for PMID:18775332, 21912637, 24129709,
  25416956, 32296183, 36930708; the rest abstract-only).
- Reactome R-HSA-6783530 and R-HSA-6783556 read with `git show` (not quoted; titles filled);
  R-HSA-5696491 not cached (placeholder title).
- QuickGO label checks for GO:0005126, GO:0005127, GO:0070119.
- No PANTHER tree; no provider deep research; no extra PubMed searches. The statement in the
  description about human CNTF-null homozygotes and late motor neuron loss is general knowledge
  from the CNTFR literature (PMID:7585948 abstract: "CNTF gene mutations in mice or human do not
  result in notable abnormalities of the developing nervous system").

## Decisions

- Core: CNTF receptor binding and cytokine activity, extracellular, in CNTF-mediated signalling;
  neuron survival (negative regulation of neuron apoptotic process) accepted.
- Protein-binding rows with CNTFR, gp130 or LIFR partners MODIFY to GO:0005127 CNTF receptor
  binding; sortilin and nine yeast two-hybrid partners REMOVE.
- GO:0044877 protein-containing complex binding (IPI, WITH GO:0097058, PMID:10966616) UNDECIDED:
  the abstract does not describe CNTF binding the CRLF1-CLCF1 complex; full text not cached.
- Cytoplasm (SubCell IEA) KEEP_AS_NON_CORE: genuinely cytosolic precursor, never core by policy.
- IBA nervous-tissue locations (axon, neuronal cell body, glial cell projection), astrocyte
  activation, axon regeneration KEEP_AS_NON_CORE; not overruled.
- Signal transduction and regulation of programmed cell death TOO_GENERAL.

## Source defects

- Possible: GO:0044877 IPI from PMID:10966616 (CNTF with the CRLF1-CLCF1 complex) is not supported
  by the abstract; a CHECK query at most.
