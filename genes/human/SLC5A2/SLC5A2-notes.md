# SLC5A2 (SGLT2) — curation notes

UniProt: P31639 · HGNC: SLC5A2 · 672 aa · 13 TM · SLC5 / sodium:solute symporter
(SSS) family, TC 2.A.21 · PANTHER PTHR11819:SF145.

## Deep research provenance

The provider deep-research file for this gene (`SLC5A2-deep-research-asta.md`) was
generated with the `asta` provider (perplexity was not available in this
container). asta is retrieval-only and returned entirely off-target papers
(generic bioinformatics / nomenclature material, nothing specific to SGLT2); it
contributed nothing usable to this review. The review therefore rests on the
curated UniProt record, the cached primary publications, and OLS/QuickGO ontology
checks. The asta file is preserved verbatim as genuine provider output.

## Core biology

SGLT2 is the kidney-specific, electrogenic Na+/D-glucose cotransporter responsible
for the bulk of glucose reabsorption from the glomerular filtrate.

- Electrogenic Na+-coupled D-glucose symport, 1:1 Na+:sugar coupling
  [source: file:human/SLC5A2/SLC5A2-uniprot.txt "Electrogenic Na(+)-coupled sugar symporter that actively transports D-glucose at the plasma membrane, with a Na(+) to sugar coupling ratio of 1:1"] (CC:FUNCTION). Curated catalytic activity
  D-glucose(out) + Na+(out) = D-glucose(in) + Na+(in), RHEA:70571.
- Low-affinity, high-capacity transporter, in contrast to the high-affinity SGLT1
  [source: PMID:20980548 "hSGLT2 works at 50% capacity and becomes saturated only when glucose is ≥35 mM"].
- Primary physiological role: renal D-glucose reabsorption in the early proximal
  tubule [source: file:human/SLC5A2/SLC5A2-uniprot.txt "Has a primary role in D-glucose reabsorption from glomerular filtrate across the brush border of the early proximal tubules of the kidney"] (CC:FUNCTION) [source: PMID:20980548 "responsible for the bulk of glucose reabsorption in the kidney proximal convoluted tubule"].
- Apical (brush-border) plasma membrane
  [source: file:human/SLC5A2/SLC5A2-uniprot.txt "Apical cell membrane"] (CC:SUBCELLULAR LOCATION).
- Requires the single-TM accessory subunit MAP17/PDZK1IP1 for full activity;
  forms a heterodimer via TM13
  [source: file:human/SLC5A2/SLC5A2-uniprot.txt "Unlike SLC5A1/SGLT1, requires the auxiliary protein PDZK1IP1/MAP17 for full transporter activity"] (CC:FUNCTION) [source: file:human/SLC5A2/SLC5A2-uniprot.txt "Forms a heterodimer (via TM13) with PDZK1IP1"] (CC:SUBUNIT). Characterised
  functionally in PMID:28592437 and structurally in PMID:34880493, PMID:37217492,
  PMID:38057552.
- The AMG (α-methyl-D-glucopyranoside) transport / alpha-glucoside rows reflect
  the standard non-metabolizable SGLT substrate analog used to assay transport
  [source: PMID:20980548 "α-methyl- d -glucopyranoside (αMDG, GE Healthcare Life Sciences, Piscataway, NJ)"].
- Target of the gliflozin anti-diabetic drugs (empagliflozin, dapagliflozin,
  canagliflozin, sotagliflozin) and of the natural inhibitor phlorizin
  [source: file:human/SLC5A2/SLC5A2-uniprot.txt "Inhibited by natural product phlorizin and diabetic drugs, including empagliflozin and dapagliflozin, canagliflozin, and sotagliflozin"] (CC:ACTIVITY REGULATION).
- Disease: familial renal glucosuria (GLYS), loss of function.

## Annotation decisions (41 GOA rows)

- **Core MF cluster — ACCEPT**: GO:0005412 (D-glucose:sodium symporter activity;
  EXP/IBA/IDA x2/TAS x2), its specific low-affinity child GO:0005362 (TAS;
  SGLT2 IS the low-affinity renal transporter), GO:0055056 (D-glucose
  transmembrane transporter activity, IDA), GO:0015151 alpha-glucoside
  transporter activity (IDA x2), GO:0000017 alpha-glucoside transport (IDA x2),
  GO:0098719 Na+ import (IDA, the ion leg of symport).
- **CC — ACCEPT**: GO:0005886 plasma membrane (IBA/IDA/IEA/TAS x4),
  GO:0016324 apical plasma membrane (IEA/ISS; specific core location),
  GO:1902495 transmembrane transporter complex (IPI; the SGLT2–MAP17 heterodimer
  — the informative, specific representation of SGLT2's key interaction).
- **BP — ACCEPT**: GO:0035623 renal D-glucose absorption (IBA/IEA/ISS; core
  physiological process), GO:0098708 D-glucose import across plasma membrane
  (IBA/IDA x2), GO:1904659 D-glucose transmembrane transport (IEA).
- **TOO_GENERAL** (true, but a more specific term is asserted & accepted):
  GO:0022857 transmembrane transporter activity, GO:0016020 membrane (IEA + TAS),
  GO:0055085 transmembrane transport, GO:0008645 hexose transmembrane transport
  (substrate is specifically D-glucose).
- **MARK_AS_OVER_ANNOTATED**: GO:0005975 carbohydrate metabolic process (SGLT2 is
  a transporter, not a metabolic enzyme — it moves glucose, it does not transform
  it); GO:0070062 extracellular exosome (HDA urinary-exosome MS dragnet; apical
  membrane proteins are routinely shed into urinary exosomes, not a functional
  site).
- **REMOVE**: GO:0005515 protein binding x4 (IPI). Bare protein binding is
  uninformative (protein-binding policy). Note two of these IPI rows are with
  MAP17/PDZK1IP1 (Q13113) from the SGLT2–MAP17 structures — that functionally
  essential interaction is captured specifically by the GO:1902495 complex row and
  the core function's `in_complex`, so removing the bare binding rows loses no
  information.

## Caveats checked

- PMID:26376857 is titled for MCT12 (SLC16A12) / guanidinoacetate but is cited by
  GOA as IDA for several SGLT2 rows. Per "don't overrule curators from incomplete
  evidence", the curator read the full text; the paper studied SGLT2 (SLC5A2)
  function in the renal-glucosuria family, so the SGLT2 rows are ACCEPTed, not
  removed on the title.
- PMID:11133510 and PMID:8244402 are abstract-only in cache; their rows are
  supported via the curated UniProt FUNCTION text / PMID:20980548 rather than
  invented quotes.

## core_functions

Single core function: GO:0005412 D-glucose:sodium symporter activity; location
GO:0016324 apical plasma membrane; in_complex GO:1902495 (SGLT2–MAP17);
directly_involved_in GO:0035623 renal D-glucose absorption + GO:0098708 D-glucose
import across plasma membrane.
