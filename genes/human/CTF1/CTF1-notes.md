# CTF1 (human, UniProt Q16619) — review notes

Reviewed 2026-12-23. Status DRAFT. All 22 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Cardiotrophin-1, an IL-6-family cytokine without a classical signal peptide (UniProt CHAIN 1..201)
that binds LIFR directly [source: PMID:7738033 "In addition, CT-1 binds directly to a purified, soluble form of the LIF receptor in solution (Kd approximately 2 nM)."]
and signals via gp130/LIFR, JAKs and STAT3 [source: PMID:9030543 "Analysis of the subsequent activation events revealed that CT-1 induces and utilizes Jak1-, Jak2-, and Tyk2-associated tyrosine kinases, which are in turn relayed by STAT-3 transcription factor."].
Cardiac myocyte hypertrophy and survival factor (PMID:7862649, PMID:8833032); neuronal activities
(PMID:7738033).

## Sources and limits

- `CTF1-uniprot.txt`; all 6 GOA PMIDs cached (full text for PMID:21912637 and 25416956; the four
  CT-1 papers abstract-only).
- Reactome R-HSA-5696482 and R-HSA-6783524 read with `git show` (outside the sparse checkout; not
  quoted, titles filled).
- QuickGO label checks for GO:0010667, GO:0005146, GO:0038165, GO:0010659, GO:0003300.
- No PANTHER tree; no provider deep research; no extra PubMed searches.

## Decisions

- Core: LIF receptor binding and cytokine activity, extracellular, in JAK-STAT signalling.
- GO:0038165 oncostatin-M-mediated signalling (IDA, PMID:9030543) MODIFY to GO:0007259: the paper
  is about CT-1, which does not bind the OSM-specific receptor (PMID:8833032).
- GO:0010659 cardiac muscle cell apoptotic process (IEA from mouse) MODIFY to GO:0010667 negative
  regulation (CT-1 is a cardiac survival factor; UniProt FUNCTION).
- GO:0007517 muscle organ development (TAS x2) MARK_AS_OVER_ANNOTATED: the papers show hypertrophy
  and expression, not development.
- MAGEA6 protein binding REMOVE. Cell-cell signalling, hypertrophy, nervous system development,
  neuron differentiation, proliferation, STAT phosphorylation KEEP_AS_NON_CORE.

## Source defects

- GO:0038165 on CTF1 from PMID:9030543 names the wrong ligand's pathway (candidate correction:
  GO:0007259).
