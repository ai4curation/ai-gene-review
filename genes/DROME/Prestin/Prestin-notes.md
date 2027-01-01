# Prestin (DROME) curation notes

Curated 2026-12-25 as part of a review of prestin across species and of PANTHER family PTHR11814.

## What the protein does

Fly Prestin is an SLC26 anion exchanger of the gut and the Malpighian (renal) tubules, where it carries oxalate across the apical membrane into the lumen and its knockdown reduces
calcium oxalate crystal formation. Functionally it is the counterpart of mammalian SLC26A6, not of the mammalian motor whose name it carries: flies lacking it hear normally
[source: PMID:25412730 "However, dpres mutant flies show normal auditory nerve responses, and intact non-linear amplification"].

## Evidence read

- Exchange modes in oocytes: [source: PMID:22321763 "dPrestin and AgPrestinB show electrogenic anion exchange (Cl(-)/nHCO(3)(-), Cl(-)/SO(4)(2-) and Cl(-)/oxalate(2-)) in an oocyte expression system"].
- Patch-clamp confirmation and the hearing test: PMID:25412730. Renal role: PMID:22993075 (knockdown reduces microliths) and PMID:40356774 (apical localization, basolateral partner Neat).
- The FlyBase curated gene description was fetched and checked; its claims on exchange modes, midgut pH and oxalate excretion are consistent with these papers.

## Decisions on existing annotations

- The generic antiporter rows are modified to the specific coupled terms the recordings identify, and the genus-level cargo rows likewise.
- Oxalic acid secretion is proposed as a new process row: Prestin itself performs the apical step, and the mammalian counterpart SLC26A6 carries this term. Apical plasma membrane
  is proposed as a location, which the existing plasma membrane rows do not specify.
- The two calcium-transport rows are left undecided and raised as a query: the available text of the cited paper describes oxalate transport in a study of calcium oxalate crystals,
  and no SLC26 protein is known to carry calcium. The full text could not be read, so the rows are neither accepted nor removed.

## Open questions and upstream reports

- A query to FlyBase on the two calcium rows (GO:0015085, GO:0070588) from PMID:22993075.
- The antennal expression of the protein has no known function; this is recorded as a knowledge gap with a suggested experiment.
