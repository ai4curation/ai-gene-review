# ZDHHC5 (Q9C0B5) review notes

Reviewed 2026-12-23 as part of the inflammasome batch (ZDHHC5 palmitoylates NLRP3 and gasdermin D).
No provider deep-research file was present; these notes are my own reading of the cached publications
and the UniProt record. PANTHER was unreachable, so no `GENE-phylo.yaml` could be generated and no
PAINT node placement is asserted anywhere in the review.

## What the gene is

A 715-residue multi-pass DHHC protein S-acyltransferase (EC 2.3.1.225) whose steady-state pool, unusually
for the family, is the plasma membrane rather than the ER/Golgi
[source: PMID:31402609 "DHHC5 is a PAT that is mainly localised at the plasma membrane"] [source: PMID:38599239 "Most human ZDHHCs have been shown to localize to the early biosynthetic pathway (endoplasmic reticulum and Golgi), but ZDHHC5 is also localized to the plasma membrane"]. It is held there by S-acylated GOLGA7B and by
Fyn phosphorylation of an endocytic motif in its long cytosolic tail [PMID:31402609; PMID:26334723].

## Substrates used in the review

- NOD1/NOD2 — [source: PMID:31649195 "ZDHHC5 was identified as the palmitoyltransferase responsible for this critical posttranslational modification"]; also NOD2 stability against p62-dependent autophagy [PMID:35066577].
- NLRP3 — LRR-domain palmitoylation promoting NLRP3-NEK7 and assembly [PMID:38092000].
- Gasdermin D — [PMID:38530158; PMID:38599239]; ZDHHC5 and ZDHHC9 together are the main GSDMD PATs.
- CD36 [PMID:30605677; PMID:32958780], S1PR1 [PMID:29185452], delta-catenin/GRIP1b [PMID:24562000; PMID:22325201],
  GOLGA7B/DSG2 [PMID:31402609], SARS-CoV-2 spike [PMID:34117209].

## Calls that needed a judgement

- **Eight bare `GO:0005515` rows removed**, each naming its partner (GOLGA7B x2, SARS-CoV-2 spike x6), per the
  protein-binding policy. Removal does not dispute the interactions.
- **`GO:0016409` palmitoyltransferase activity (5 rows) marked TOO_GENERAL**: the acceptor is unspecified, and
  `GO:0019706` (a descendant) is accepted on seven rows with direct substrate assays behind it.
- **`GO:0016020` membrane (2 rows) TOO_GENERAL** against the accepted plasma-membrane rows.
- **Golgi rows kept as non-core.** A Golgi pool is real (mouse round spermatids, PMID:41182177) but the human rows
  are a Reactome event plus transfers from mouse, and every characterised human substrate is acylated at the surface.
  Mouse row 4 has direct IF and is ACCEPTed there; the difference between the two reviews is evidence, not verdict.
- **Synaptic/dendritic CC and the postsynaptic-receptor process kept as non-core**: genuine, but rodent-derived and
  cell-type-specific contexts of the same plasma-membrane activity.
- **Phagocytic vesicle kept as non-core**: a real, stimulus-dependent pool derived from the plasma membrane.
- **Spermatogenesis (IEA/ISS from mouse) kept as non-core**: mouse-knockout evidence, untested in human.
- IBA rows (plasma membrane PTN008536667; palmitoyltransferase activity PTN000525808; PRR signalling PTN002643662)
  all agree with direct human evidence and are kept, so no tree evidence was needed; PANTHER being down is recorded
  on `GO_REF:0000033`.

## Human/mouse consistency

Shared verdicts with `genes/mouse/Zdhhc5`: plasma membrane ACCEPT, protein-cysteine S-palmitoyltransferase ACCEPT,
`GO:0016409` TOO_GENERAL, membrane TOO_GENERAL, bare protein binding REMOVE, NOD/NLRP3/GSDMD process rows ACCEPT,
synaptic and phagosomal rows non-core. Differences are only where the evidence differs (Golgi, spermatogenesis).

## Source defects

None recorded for human ZDHHC5. PMID:34293401 is cached title-only, so no quote could be taken from it; the NOD2
claim is carried by PMID:31649195 and the UniProt FUNCTION text, and the reference is marked UNVERIFIED.
