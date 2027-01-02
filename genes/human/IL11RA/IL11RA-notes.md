# IL11RA (human, UniProt Q14626) — review notes

Reviewed 2026-12-23. Status DRAFT. All 22 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

The ligand-binding alpha chain of the IL-11 receptor, a single-pass type I membrane protein of the
type I cytokine receptor family. Alone it binds IL-11; with gp130 it forms high-affinity sites and
signals [source: PMID:8637716 "Introduction of human gp130 into these cells resulted in high-affinity IL-11 binding sites and IL-11 dependent cellular proliferation."].
A shed or spliced soluble form drives trans-signalling
[source: PMID:26876177 "The resulting soluble IL-11R (sIL-11R) is biologically active and binds IL-11 to activate cells."].
Loss of function causes craniosynostosis and dental anomalies
[source: PMID:21741611 "IL11 signaling is essential for the normal development of craniofacial bones and teeth and that its function is to restrict suture fusion and tooth number"].

## Sources and limits

- `IL11RA-uniprot.txt`; all five GOA PMIDs cached (full text for PMID:21741611 and 32296183; others
  abstract-only).
- Reactome R-HSA-449976 read with `git show` (outside the sparse checkout, not quoted, title
  filled); R-HSA-449829 not cached, title left as placeholder.
- QuickGO label checks for GO:0004921, GO:0019970, GO:0009897, GO:0060322, GO:0007566, GO:0004896,
  GO:0004888.
- No PubMed searches beyond the cached papers were needed. No PANTHER tree; no deep research.
- The embryo implantation row (Ensembl Compara from rodent) rests on the known mouse Il11ra1
  decidualization phenotype; MGI is unreachable, so it was not re-read.

## Decisions

- Core: IL-11 receptor activity and IL-11 binding, at the plasma membrane (external side), in the
  IL-11 signalling pathway, as part of the signalling receptor complex.
- GO:0004888 (TAS) MODIFY to GO:0004921: the cloning paper identifies the IL-11 receptor.
- Membrane (EXP, IEA) and developmental process (IMP) TOO_GENERAL.
- Soluble-form extracellular region, embryo implantation, proliferation and head development
  KEEP_AS_NON_CORE. One OLFM4 protein-binding row REMOVE.
- No source defects.
