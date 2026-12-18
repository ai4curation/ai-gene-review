# TCP17 / O96876 - Trypanosoma cruzi - curation notes

## Inputs

- `just fetch-gene TRYCR TCP17` seeded two existing annotations, both to
  `GO:0005737` cytoplasm: a direct `EXP` row from PMID:9767076 and an `IEA`
  row from `GO_REF:0000044` using `UniProtKB-SubCell:SL-0086`.
- `just fetch-gene-pmids TRYCR TCP17` found PMID:9767076 already cached and did
  not re-download it.
- Automatic deep research through the local provider stack was unavailable in
  this environment, so `TCP17-deep-research-manual.md` records the manual
  fallback used for this review.

## Literature

The only cached primary paper is Robello et al. 1998 (PMID:9767076), and the
local cache contains only the PubMed abstract. The abstract is still enough for
the seeded cytoplasm rows: it reports that a polyclonal antibody against
recombinant TCP17 detected the protein only in epimastigotes by western blot,
and that immunofluorescence plus immunoelectron microscopy suggested a wide
cellular distribution with higher signal on the external side of the plasma
membrane, Golgi complex, and cytoplasmic vacuoles.

The same abstract explicitly left the physiology dark. It described TCP17 as a
160-residue member of the conserved prokaryotic and eukaryotic YER057c family,
then noted that the family function was uncharacterized. I did not find a
full-text cache or later TCP17-specific papers establishing an activity.

## Annotation decisions

- Both existing `GO:0005737` rows were kept as non-core. The experimental paper
  really did localize the protein in the cell, and the UniProtKB-SubCell row is
  a faithful mapping of UniProt's experimentally supported `SUBCELLULAR
  LOCATION: Cytoplasm` statement. Under the eukaryotic cytoplasm policy,
  however, cytoplasm is never a core location, and the abstract-only paper is
  not enough to add or modify the row to a cytosol, Golgi, vacuole, or external
  plasma-membrane term.
- No molecular-function or biological-process `NEW` row was added. TCP17 has
  `PTHR43760:SF1`, Pfam `PF14588`, CDD `cd02199`, and InterPro `IPR013813`
  plus fold-level `IPR035959` signatures. That is a different signature set
  from the curated *E. coli* RidA deaminase, which carries `PTHR11803:SF39`,
  Pfam `PF01042`, CDD `cd00448`, InterPro `IPR006056`, InterPro `IPR006175`,
  and a UniProt BINDING/SITE feature pair at positions 105 and 120. The
  RidA-like reactive-imine deaminase activity therefore remains only a
  testable hypothesis for TCP17.

## PANTHER and PAINT

UniProt places O96876 in `PTHR43760:SF1`. GOA has no IBA row for TCP17, and the
PANTHER family metadata fetched as a side effect of `just fetch-gene` contained
no `go_terms` list; the fetched entries slice contained only O96876. No
candidate PAINT request is recorded for this gene: the UniProt record places
O96876 in PTHR43760:SF1, but GOA has no IBA row, the fetched PTHR43760 member
slice contained only TCP17 itself, and the lone primary publication does not
define a transferable molecular activity or biological process for this family.
