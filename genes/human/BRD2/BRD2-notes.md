# BRD2 (human, UniProt P25440) — review notes

Reviewed 2026-12-23. Status DRAFT. All 42 GOA rows reviewed; rows sharing a term share a verdict
(the two bare protein-binding rows split by partner).

## What the gene is

A BET-family double-bromodomain chromatin reader of acetylated histone H4
[source: PMID:20048151 "The BRD2-BD1 recognizes the H4 tail acetylated at Lys-12 (H4K12ac), whereas the side chain of hypoacetylated Lys-8 of H4 binds at the cavity of the dimer interface of BRD2-BD1."],
[source: PMID:20709061 "To our surprise, a single K5ac/K12ac peptide interacts with two BRD2-BD2 molecules simultaneously: the K5ac residue binds to one BRD2-BD2 molecule while the K12ac residue binds to another."],
that lets Pol II transcribe through acetylated nucleosomes
[source: PMID:18406326 "Both Brd2 and Brd3 allowed RNA polymerase II to transcribe through nucleosomes in a defined transcription system."],
reads acetylated STAT3 (mouse, PMID:28262505) and compartmentalises active chromatin
[source: PMID:35410381 "Here, we show that the bromodomain and extraterminal (BET) family scaffold protein BRD2 promotes spatial mixing and compartmentalization of active chromatin after cohesin loss."].

## Sources and limits

- `BRD2-uniprot.txt`; all 10 GOA PMIDs cached (full text for PMID:17848202, 20709061, 28262505,
  35410381; the rest abstract-only, including PMID:18406326, whose H3K14ac claim is therefore kept
  as non-core without seeing the full data).
- Reactome R-HSA-8951977, 8952058, 8952062, 8952069 read with `git show` (outside the sparse
  checkout; not quoted, titles filled). R-HSA-8951977 states the RUNX3 binding is
  acetylation-dependent, which the cached abstract of PMID:24229708 does not say.
- QuickGO label checks for GO:0140588, GO:0140673, GO:0140033, GO:0071168, GO:0140011, GO:0140012,
  GO:0140015.
- No PANTHER tree; no provider deep research; no extra PubMed searches.

## Decisions

- Core: H4K12ac and H4K5ac reader activities on chromatin, in regulation of Pol II transcription
  and transcription elongation-coupled chromatin remodeling.
- Serine/threonine kinase activity (IDA 1996) MARK_AS_OVER_ANNOTATED: no kinase domain; activity
  in immunoprecipitates; UniProt lists no catalytic activity.
- The BET-node IBA for the same term (PTN002914388) UNDECIDED: same caveats on the seeds, but the
  PANTHER tree could not be read and an IBA is not overruled without it; needs a `just phylo` run.
- Spermatogenesis (TAS, mouse expression study) MARK_AS_OVER_ANNOTATED.
- Chromatin remodeling (IBA) and regulation of DNA-templated transcription (ARBA) TOO_GENERAL.
- Protein binding: histone H4 row MODIFY to the H4K12ac/H4K5ac reader terms; RUNX3 row REMOVE.
- H3K14ac reader, acetylation-dependent protein binding (STAT3), protein localization to
  chromatin, chromatin looping (compartmentalisation), Th17 commitment and nuclear speck
  KEEP_AS_NON_CORE. Several of these rest on a mouse Th17 study assigned to the human gene.

## Source defects

- None recorded. The kinase rows rest on an early report that has not been confirmed as intrinsic
  activity; a candidate for a GO/PAINT query.
