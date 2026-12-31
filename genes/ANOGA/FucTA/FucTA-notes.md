# FucTA review notes

Automated deep research was not available in this checkout: Falcon and the
perplexity-lite fallback both exited immediately because the installed
`deep-research-client` exposed only `claude_code`. This note records the manual
database and literature review for `A0A1S4GHV7`, the UniProtKB/Swiss-Prot
`FUTA_ANOGA` entry.

## Evidence reviewed

- `just fetch-gene ANOGA A0A1S4GHV7 --alias FucTA` created the UniProt, GOA
  and seeded review files for the six electronic GOA rows. The GOA set has no
  IBA row. `just paint-losses ANOGA FucTA` reported no IRD or IKR loss on the
  FucTA lineage.
- PMID:26617287 is the defining biochemical paper for AgFucTA. Kurz et al.
  detected core alpha-1,3, core alpha-1,6 and antennal alpha-1,3 fucose on
  An. gambiae N-glycans and cloned three Anopheles fucosyltransferase genes
  whose in vitro activities match those glycan structures.
- Recombinant AgFucTA used GDP-Fuc and a dabsylated GnGn N-glycopeptide,
  preferred that core N-glycan substrate, and formed the core-alpha-1,3 GnGnF3
  product. AgFucTA could also add a second core fucose after AgFucT6 had
  created the core alpha-1,6-fucosylated GnGnF6 acceptor, yielding
  difucosylated GnGnF3F6, whereas AgFucT6 did not use the AgFucTA-generated
  GnGnF3 product.
- PubMed E-utilities queries on 2026-12-12 for
  `(Anopheles gambiae[Title/Abstract] OR An. gambiae[Title/Abstract]) AND
  (FucTA OR AgFucTA OR fucosyltransferase)` found PMID:26617287 and a honey bee
  genome carbohydrate-metabolism paper, PMID:17069632. Queries for
  `AGAP003191`, `A0A1S4GHV7`, `FUTA_ANOGA`, and `AgFucTA` returned no
  additional gene-specific records.

## GOA row decisions

- GO:0018392 glycoprotein 3-alpha-L-fucosyltransferase activity:
  ACCEPT. This is the EC 2.4.1.214 reaction supported by the recombinant
  AgFucTA N-glycopeptide assay and the UniProt/Rhea catalytic-activity block.
- GO:0008417 fucosyltransferase activity: TOO_GENERAL. FucTA has the exact
  core-alpha-1,3 glycoprotein transferase row, so the generic GT10
  fucosyltransferase prediction adds no separate molecular function.
- GO:0006491 N-glycan processing: ACCEPT. The paper connects in vitro AgFucTA
  activity to core-alpha-1,3-fucosylated Anopheles N-glycans in vivo.
- GO:0009101 glycoprotein biosynthetic process: TOO_GENERAL. The supported
  biological role is N-glycan processing rather than a separate generic
  glycoprotein-biosynthesis step.
- GO:0032580 Golgi cisterna membrane: ACCEPT. UniProt predicts the canonical
  short cytosolic N terminus, a single N-terminal transmembrane segment, and a
  lumenal GT10 catalytic region, consistent with a type II Golgi
  glycosyltransferase.
- GO:0016020 membrane: TOO_GENERAL. The Golgi cisterna membrane row captures
  the specific inferred membrane.
- The 2026 UniProt entry has PMID:26617287 experimental evidence on the
  FUNCTION, CATALYTIC ACTIVITY, COFACTOR, ACTIVITY REGULATION,
  BIOPHYSICOCHEMICAL PROPERTIES and PATHWAY blocks, but the 2026-07-27 GOA
  rows are still electronic only. This leaves a straightforward upstream
  curation request for an IDA `GO:0018392 glycoprotein
  3-alpha-L-fucosyltransferase activity` row from Kurz et al.

## PANTHER triage

FucTA maps to PTHR48438, `ALPHA-(1,3)-FUCOSYLTRANSFERASE C-RELATED`, and
subfamily `PTHR48438:SF1` in its reviewed UniProt entry. No FucTA row in the
seeded 2026-07-27 GOA file used IBA. A transient `just fetch-gene ANOGA
A0A1S4GHV7 --alias FucTA` PANTHER extract placed AgFucTA, AgFucTC, Apis
mellifera FucTA/FucTB/FucTC, Drosophila FucTA/FucTB/FucTC/FucTD, and four C.
elegans FUT enzymes in the single PTHR48438:SF1 subfamily.

Kurz et al. cite Drosophila FucTA as a defined core alpha-1,3-fucosyltransferase
and summarize the insect paralog boundary as honeybee FucTA and FucTC having
detectable biochemical function, while Drosophila FucTB, FucTC and FucTD had not
yet been proven to encode active enzymes [source: PMID:26617287 "Interestingly, three fruit fly α1,3-fucosyltransferase genes (FucTB, FucTC and FucTD) have not yet been proven to encode active enzymes, whereas only two of three α1,3-fucosyltransferase homologues from the honeybee (the core-modifying FucTA and the Lewis-like FucTC) have detectable biochemical function"]. A future PAINT
request should ask whether the family tree can separate core FucTA homologs from
Lewis-type FucTC branches and Drosophila FucTB/FucTC/FucTD paralogs not yet
proven to be active before any exact core-alpha-1,3 fucosyltransferase IBD is
added.
