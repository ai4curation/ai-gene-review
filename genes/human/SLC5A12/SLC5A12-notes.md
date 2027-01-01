# SLC5A12 (SMCT2) — curation notes

UniProt: Q1EHB4 · HGNC: SLC5A12 · SLC5 / sodium:solute symporter (SSS) family ·
PANTHER PTHR11819. Sodium-coupled monocarboxylate transporter 2 (SMCT2).

## Deep research provenance

Provider deep research unavailable in this container (perplexity provider not
installed). Research below is manual, grounded in the curated UniProt record
(Q1EHB4) and the cited primary papers (PubMed:17692818 human cloning/function).

## Core biology — electroneutral, low-affinity Na+/monocarboxylate cotransporter

- "Acts as an electroneutral and low-affinity sodium Na(+)-dependent
  sodium-coupled solute transporter"; "Catalyzes the transport across the plasma
  membrane of many monocarboxylates such as lactate, pyruvate, nicotinate,
  propionate, butyrate and beta-D-hydroxybutyrate"
  [file:human/SLC5A12/SLC5A12-uniprot.txt CC:FUNCTION], human data
  ECO:0000269|PubMed:17692818, substrate range By similarity
  (ECO:0000250|UniProtKB:Q7T384 rat Smct2).
- Catalytic activities (all By similarity, Na+-coupled symport): (S)-lactate
  RHEA:75791, nicotinate RHEA:75795, pyruvate RHEA:75799, propanoate RHEA:75807,
  butanoate RHEA:75803, acetoacetate RHEA:75811.
- Distinguished from SMCT1 (SLC5A8) by being **electroneutral and low-affinity**
  (SMCT1 is electrogenic, higher affinity). PubMed:17692818 cloned and
  functionally characterised human SMCT2.
- Physiology: first step of monocarboxylate reabsorption from the lumen of the
  renal proximal tubule and small intestine; also retina (Mueller cells);
  probably part of D-serine reabsorption systems at the renal brush border.
- Inhibited by ibuprofen, fenoprofen, ketoprofen (NSAIDs)
  [file:human/SLC5A12/SLC5A12-uniprot.txt CC:ACTIVITY REGULATION], PubMed:17692818.
- Location: apical cell membrane / brush border, multi-pass (PubMed:17692818, IDA).

## PDZ-scaffold interactions (the 19 protein-binding rows)

The 19 GO:0005515 IPI rows (PMID:36115835) are all PDZ-domain scaffold proteins
(DLG1-4, MAGI1/2, PDZK1, SCRIB, TJP1, MPDZ, PATJ, GRIP1/2, LNX1/2, NHERF4,
FRMPD2, IL16, APBA2, WHRN), from a proteome-wide PDZ–PDZ-binding-motif (PBM)
affinity screen. This indicates SLC5A12 has a **C-terminal PDZ-binding motif** and
binds PDZ domains — the informative MF is GO:0030165 PDZ domain binding (apical
anchoring / scaffolding), added as a NEW row. The bare GO:0005515 rows are
removed under the protein-binding policy; the informative PDZ-binding function
replaces them. PDZK1/NHERF-family scaffolds are the physiologically relevant ones
for apical brush-border transporters. The NEW GO:0030165 row is grounded on the
dedicated study PMID:30604288 (Srivastava et al. 2019), which shows SMCT2 (and
SMCT1) have a C-terminal PDZ-binding motif that binds the apical scaffold PDZK1
("PDZ-motif at their C-terminus"); the PMID:36115835 fragmentomics screen is
corroboration, not the primary citation (its cached text does not name SLC5A12).

## Annotation decisions (21 distinct rows)

- **GO:0140161 monocarboxylate:sodium symporter activity (ISS) — ACCEPT (core MF).**
- **GO:0015129 lactate transmembrane transporter activity (IBA, IEA) — ACCEPT.**
  Substrate-resolved MF; lactate is the prototypical substrate.
- **GO:0015718 monocarboxylic acid transport (ISS) / GO:0035873 lactate
  transmembrane transport (IEA) — ACCEPT (core BP).**
- **GO:0016324 apical plasma membrane (IDA PMID:17692818, IEA) — ACCEPT (core
  location).**
- **GO:0005886 plasma membrane (IBA, IDA, TAS) — ACCEPT.** Correct, informative
  parent location; apical PM is the refinement (added as its own rows).
- **GO:0006814 sodium ion transport (IBA) / GO:0035725 sodium ion transmembrane
  transport (IEA) — KEEP_AS_NON_CORE.** Na+ is the co-transported driving ion;
  genuine but not the defining substrate.
- **GO:0005343 organic acid:sodium symporter activity (IBA, TAS) — TOO_GENERAL.**
  Ancestor of GO:0140161 (confirmed via OLS); the monocarboxylate-specific term is
  asserted.
- **GO:0016020 membrane / GO:0022857 transmembrane transporter activity /
  GO:0055085 transmembrane transport (IEA, TAS) — TOO_GENERAL.** Root terms.
- **GO:0070062 extracellular exosome (HDA PMID:19056867) — KEEP_AS_NON_CORE.**
  Urinary-exosome proteomics; membrane transporters routinely appear; peripheral.
- **GO:0005515 protein binding (IPI ×19, PMID:36115835) — REMOVE.** Bare
  protein-binding; replaced by NEW GO:0030165 PDZ domain binding (see above).
- **GO:0030165 PDZ domain binding — NEW.** C-terminal PBM binding PDZ scaffolds.

## Ontology checks (OLS, 2026-12-21)

- GO:0140161 monocarboxylate:sodium symporter activity — live; ancestors include
  GO:0005343 organic acid:sodium symporter activity, GO:0015370 solute:sodium
  symporter, GO:0022857.
- GO:0015129 lactate transmembrane transporter activity sits on the
  carboxylic-acid-transporter branch (GO:0008028/GO:0046943), not under GO:0140161
  — a distinct substrate-resolved MF, not redundant with the symporter term.
- GO:0030165 PDZ domain binding — live.
