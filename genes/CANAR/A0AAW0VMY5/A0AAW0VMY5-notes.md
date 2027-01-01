# CANAR A0AAW0VMY5/MDR1 notes

## Scope

The review was seeded with `just fetch-gene CANAR A0AAW0VMY5`. UniProt does
not yet assign a curated gene symbol to the entry and lists only ORF
`B9J08_01838`, so the folder is accession-named rather than `MDR1`-named.

A0AAW0VMY5 is the C. auris UniProt entry that the fetched GOA and UniProt
record place in PANTHER subfamily `PTHR23502:SF23`, FLUCONAZOLE RESISTANCE
PROTEIN 1. The same local PANTHER member table places C. albicans `MDR1` and
S. cerevisiae `FLR1`, C. maltosa `CYHR`, and S. pombe `caf5` and `mfs1` in
`PTHR23502:SF23`, matching an Mdr1/Flr1 clade of MFS drug exporters. The review
therefore treats A0AAW0VMY5 as a UniProt Mdr1-like counterpart and keeps the
identifier caveat explicit rather than claiming UniProt has curated the `MDR1`
symbol.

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
  [source: PMID:36836283 "CauMDR1-6×His"].
- The recombinant CauMdr1 protein exported Nile Red in whole cells
  [source: PMID:36836283 "CauMdr1-6×His and CauCdr1-6×His function were confirmed by measuring glucose-induced efflux pump activity using Nile Red as a substrate"].
- CauMdr1-mediated Nile Red efflux was inhibited by the C. albicans Mdr1
  inhibitor MCC1189, consistent with an Mdr1-family drug efflux function
  [source: PMID:36836283 "The activity of CauMdr1-6×His was inhibited by 5 µM MCC1189"].
- CauMdr1 overexpression conferred resistance to the short-tailed azoles
  fluconazole and voriconazole, weak resistance to VT-1161, and no resistance
  to itraconazole or posaconazole in the S. cerevisiae expression platform
  [source: PMID:36836283 "The overexpression of CauMdr1 confers strong resistance to FLC and VRC, and weaker resistance to VT-1161, but not to ITC or POS"].
- Rybak et al. reported that C. auris `CDR1` and `MDR1` were both more highly
  expressed in triazole-resistant clinical isolates, but their abstract
  identifies CDR1 as the main clinical triazole-resistance determinant
  [source: PMID:30718246 "C. aurisCDR1 and MDR1 are more highly expressed among triazole-resistant clinical isolates of C. auris"].

Toepfer et al. amplified `CauMDR1` from B11220 and the cached full text does
not report a UniProt accession or B9J08 locus for that ORF. A0AAW0VMY5 is a
B8441 WGS entry, so the review uses the B11220 CauMdr1 assays as Mdr1-subfamily
context and not as direct support for `A0AAW0VMY5` rows or core functions.

## Review decisions

- Keep plasma membrane based on the TreeGrafter source, the multipass MFS
  architecture, and Mdr1/Flr1 subfamily placement.
- Keep fluconazole transporter activity and fluconazole transport. This C.
  auris entry has no PAINT IBA row, but its PTHR23502:SF23 placement groups it
  with C. albicans MDR1 and S. cerevisiae FLR1.
- Mark generic `GO:0016020` membrane as too general because the review retains
  plasma membrane.
- Refine generic `GO:0022857` transmembrane transporter activity to
  both `GO:0015244` fluconazole transmembrane transporter activity and
  `GO:0042910` xenobiotic transmembrane transporter activity; the row's own
  TreeGrafter/PANTHER support already supplies the fluconazole descendant, and
  the Mdr1/Flr1 subfamily supports the broader xenobiotic activity.
- Refine generic `GO:0055085` transmembrane transport to `GO:1990961`
  xenobiotic detoxification by transmembrane export across the plasma membrane,
  which this review also retains.
