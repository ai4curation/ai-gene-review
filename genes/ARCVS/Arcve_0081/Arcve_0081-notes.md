# Arcve_0081 / AvECN (UniProt F2KMU8) — *Archaeoglobus veneficus* SNP6

## Why this gene is curated

The second of the two archaeal extracellular cytochrome nanowire (ECN) subunits solved by cryo-EM in
PMID:37290436, with no gene review here until now despite being a solved filament. Reached through the
nanowire project
([EXTRACELLULAR_CYTOCHROME_NANOWIRES](../../../projects/EXTRACELLULAR_CYTOCHROME_NANOWIRES.md)).

## Starting point

- **F2KMU8 is unreviewed (TrEMBL)**, 262 aa, no gene symbol, only the ordered locus `Arcve_0081`.
  UniProt has it as a `SubName` imported from the EMBL CDS
  [source: file:ARCVS/Arcve_0081/Arcve_0081-uniprot.txt "Uncharacterized protein"], which is
  now stale: the protein has a deposited structure and a published role.
- **GOA is empty.** Every annotation in the review is `NEW`.
- Features: **SIGNAL 1..26**, CHAIN 27..262, BINDING at 32, 43, 46, 49, 50, 64 and beyond, with
  structure-derived evidence from PDB 8E5G; keywords Heme, Iron, Metal-binding, 3D-structure from the
  same deposition. **PE 1: evidence at protein level.**
- Cross-references: **PDB 8E5G** (EM, 3.90 Å, chain A = 1-262), AlphaFoldDB, InterPro `IPR036280`,
  SUPFAM SSF48695, and **PANTHER `PTHR35038`** — see the family note below.

## Biology, with provenance

### Identification and structure
- Grown as wild type on sulfite
  [source: PMID:37290436 "we grew wt A. veneficus cells (DSM 11195) 29 with sodium sulfite as the electron acceptor"].
- Four hemes per subunit
  [source: PMID:37290436 "it was apparent that each AvECN subunit also contains four heme molecules"].
- Identification was by elimination, which makes it stronger than a bare fold match: of seventeen
  proteins in the proteome with three or more CXXCH motifs, three had folds compatible with the chain
  trace, and two were excluded on specific structural grounds, leaving
  [source: PMID:37290436 "F2KMU8 can be fully built into the cryo-EM map and was therefore uniquely identified as the AvECN protein in A. veneficus"].
- Exported by Sec, cleaved between Ser26 and Leu27
  [source: PMID:37290436 "is thus also likely transported across the membrane through the Sec secretion system"].
- The most regular ECN subunit solved
  [source: PMID:37290436 "The AvECN has an even higher percentage of secondary structure content than PcECN, with 29% α-helices and 15% β-strands"],
  against the *Geobacter* subunits, which are largely loop. Filament morphology is strongly sinusoidal,
  pitch about 350 Å, and N-linked glycosylation is more abundant than in PcECN.

### The family note: PTHR35038 may be the one real ECN family
This is worth recording carefully, because it cuts against the project's general finding that the
resources cannot classify this class.

- F2KMU8 carries **PTHR35038**, and so does *Geobacter* **OmcE** (`Q74FJ0`, as `PTHR35038:SF6`). If
  that grouping is sound it is the only family-level classification found so far that spans ECN
  subunits in both prokaryotic domains — against OmcS, which sits in a NapC/NirT-like subfamily
  (see `interpro/panther/PTHR30333/PTHR30333-review.yaml`), and OmcZ, which has no family at all.
  PcECN, the other archaeal filament, is also unclassified.
- Two **names** on top of it are misleading, and this is a naming problem rather than evidence the
  grouping is wrong — PANTHER family names are frequently dominated by a single member.
  - The name carried on UniProt's `DR PANTHER` line
    [source: file:ARCVS/Arcve_0081/Arcve_0081-uniprot.txt "DISSIMILATORY SULFITE REDUCTASE SIRA"]
    which is a poor fit for a filament subunit and is actively hazardous here, because *A. veneficus*
    respires sulfite: a reader could take the label as a functional assignment that happens to match
    the organism's physiology.
  - InterPro's own name for the same family, cached in this repository, is
    **"Multiheme Cytochrome Electron Transporters"** (`interpro/panther/PTHR35038/PTHR35038-metadata.yaml`),
    which describes it well. So the better name already exists upstream; the UniProt cross-reference
    shows a stale one.
  - OmcE's subfamily name, "surface localized decaheme cytochrome c lipoprotein", does not describe a
    tetraheme protein with no lipid anchor either.
- **No `source_defects` entry is asserted** on this. The claim that would need making — that the
  placement is wrong — is not supported; the grouping looks right and only the labels are off. A
  family review of PTHR35038 is where this belongs, and the metadata, entries and PAINT files are
  already cached for it.

### What is *not* established
No conductivity, no acceptor, no mutant
[source: PMID:37290436 "While we have not been able to directly measure the conductivity of the PcECN and AvECN"],
and the heme-packing argument offered in its place is undercut by the authors' own observation
[source: PMID:37290436 "Similar four-heme arrays can also be identified in multi-heme enzymes"],
which this project's geometry measurement independently confirmed against three nitrite reductases.

## Annotation decisions

New (2 rows), both IDA from the structure: `GO:0020037` **heme binding** and `GO:0051258`
**protein polymerization**, on the same basis and with the same reasoning as the PcECN review.

Deliberately **not** added: `GO:0009055` electron transfer activity, and any cellular-component row.
Both declined for exactly the reasons set out in the PcECN notes — no measurement and no phenotype for
the first, no evidence separating a surface-anchored appendage from a released filament for the second.
A. veneficus reducing sulfite and sulfate does suggest a concrete physiological test, which is recorded
as a suggested experiment: vary the electron acceptor and look for acceptor-dependent filament
production and current.
