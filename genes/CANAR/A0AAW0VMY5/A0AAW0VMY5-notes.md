# CANAR A0AAW0VMY5/MDR1 notes

## Scope

The review was seeded with `just fetch-gene CANAR A0AAW0VMY5`. UniProt does
not yet assign a curated gene symbol to the entry and lists only ORF
`B9J08_01838`, so the folder is accession-named rather than `MDR1`-named.

A0AAW0VMY5 is the C. auris UniProt entry that the fetched GOA and UniProt
record place in PANTHER subfamily `PTHR23502:SF23`, FLUCONAZOLE RESISTANCE
PROTEIN 1. The same local PANTHER member table places C. albicans `MDR1` and
S. cerevisiae `FLR1` in `PTHR23502:SF23`, matching the Mdr1/Flr1 clade of MFS
drug exporters. The review therefore treats A0AAW0VMY5 as the UniProt
Mdr1-like counterpart and keeps the identifier caveat explicit rather than
claiming UniProt has curated the `MDR1` symbol.

C. auris is absent from the current PAINT leaf-GAF inventory, so there are no
GO_REF:0000033 IBA rows to review for this gene. `just paint-losses CANAR
A0AAW0VMY5` reports that A0AAW0VMY5 is not a leaf of the cached PTHR23502
tree, so IRD/IKR losses cannot be assessed on this lineage.

## Automated research

`just deep-research CANAR A0AAW0VMY5 --provider perplexity` failed because the
installed provider list only exposed `claude_code`. No provider-authored
deep-research file was created; the review is based on cached primary papers,
the local UniProt record, and the local PANTHER subfamily member table.

## Literature

- Toepfer et al. cloned C. auris `CauMDR1` from clade II strain B11220 and
  functionally expressed hexahistidine-tagged CauMdr1 from the S. cerevisiae
  `PDR5` locus in a sensitized strain lacking seven ABC transporters
  [PMID:36836283, "CauMDR1-6×His"].
- The recombinant CauMdr1 protein exported Nile Red in whole cells
  [PMID:36836283, "CauMdr1-6×His and CauCdr1-6×His function were confirmed by
  measuring glucose-induced efflux pump activity using Nile Red as a
  substrate"].
- CauMdr1-mediated Nile Red efflux was inhibited by the C. albicans Mdr1
  inhibitor MCC1189, consistent with an Mdr1-family drug efflux function
  [PMID:36836283, "The activity of CauMdr1-6×His was inhibited by 5 µM
  MCC1189"].
- CauMdr1 overexpression conferred resistance to the short-tailed azoles
  fluconazole and voriconazole, weak resistance to VT-1161, and no resistance
  to itraconazole or posaconazole in the S. cerevisiae expression platform
  [PMID:36836283, "The overexpression of CauMdr1 confers strong resistance to
  FLC and VRC, and weaker resistance to VT-1161, but not to ITC or POS"].
- Rybak et al. reported that C. auris `CDR1` and `MDR1` were both more highly
  expressed in triazole-resistant clinical isolates, but their abstract
  identifies CDR1 as the main clinical triazole-resistance determinant
  [PMID:30718246, "C. aurisCDR1 and MDR1 are more highly expressed among
  triazole-resistant clinical isolates of C. auris"].

## Review decisions

- Keep plasma membrane based on the TreeGrafter source, the multipass MFS
  architecture, and the surface efflux role inferred from recombinant
  whole-cell efflux by the C. auris CauMdr1 ortholog.
- Keep fluconazole transporter activity and fluconazole transport. This C.
  auris entry has no PAINT IBA row, but its PTHR23502:SF23 placement groups it
  with C. albicans MDR1 and the cloned CauMdr1 efflux pump directly confers
  short-tailed azole resistance.
- Mark generic `GO:0016020` membrane as too general because the review retains
  plasma membrane.
- Refine generic `GO:0022857` transmembrane transporter activity to
  `GO:0015244` fluconazole transmembrane transporter activity; the row's own
  TreeGrafter/PANTHER support already supplies that more precise descendant.
- Refine generic `GO:0055085` transmembrane transport to `GO:1990961`
  xenobiotic detoxification by transmembrane export across the plasma membrane,
  which this review also retains.
