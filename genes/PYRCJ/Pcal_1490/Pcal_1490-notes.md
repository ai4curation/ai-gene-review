# Pcal_1490 / PcECN (UniProt A3MW92) — *Pyrobaculum calidifontis* JCM 11548

## Why this gene is curated

It is one of the two archaeal extracellular cytochrome nanowire (ECN) subunits solved by cryo-EM in
PMID:37290436, and until now it had no gene review in this repository despite being a solved filament.
It was reached through the nanowire project
([EXTRACELLULAR_CYTOCHROME_NANOWIRES](../../../projects/EXTRACELLULAR_CYTOCHROME_NANOWIRES.md)), where
it is both a positive in the sequence screen and the protein that falsified the screen's heme-count
floor.

## Starting point

- **A3MW92 is unreviewed (TrEMBL)**, 385 aa, with no gene symbol: only the ordered locus
  `Pcal_1490`. The folder therefore uses the locus tag, following the `METJA/MJ0571` precedent.
- The protein name is machine-generated
  [source: file:PYRCJ/Pcal_1490/Pcal_1490-uniprot.txt "Cytochrome c family protein"]
  and carries evidence `ECO:0008006|Google:ProtNLM` —
  a machine-generated name. Accurate as it happens, but per this project's rules a ProtNLM name is an
  unvetted prediction and is **not citable as support**, so nothing here rests on it.
- **GOA is empty** (`Pcal_1490-goa.tsv` has a header and no rows). Every annotation in the review is
  therefore `NEW`.
- Features: **SIGNAL 1..20**, CHAIN 21..385, and BINDING residues at 30, 34, 37, 38, 73, 82 and
  beyond, all with structure-derived evidence from PDB 8E5F. Keywords Heme, Iron, Metal-binding and
  3D-structure likewise come from the deposition. **PE 1: evidence at protein level.**
- Cross-references: **PDB 8E5F** (EM, 3.80 Å, chain A = 1-385), AlphaFoldDB, InterPro `IPR036280`
  (multihaem cytochrome superfamily) and SUPFAM SSF48695. **No PANTHER family** — unlike AvECN and
  OmcE, this protein is unclassified at family level.

## Biology, with provenance

### Identification and structure
- Grown as wild type on thiosulfate, microaerobically
  [source: PMID:37290436 "We grew WT P. calidifontis (DSM 21063)20 using sodium thiosulfate as the electron acceptor under microaerobic conditions"].
  The same conditions also produce TasA-like bundling filaments, type IV pili and conjugation pili, so
  the ECN had to be separated from other appendages during 2D classification.
- Four hemes per subunit in the map
  [source: PMID:37290436 "the map showed that each ECN subunit contains four hemes"], and the subunit was
  identified unambiguously
  [source: PMID:37290436 "A3MW92 was uniquely identified as the ECN protein in P. calidifontis"].
- The mature chain is what polymerises
  [source: PMID:37290436 "The model starts at the position 24 of the predicted protein, suggesting that A3MW92 is N-terminally processed"],
  consistent with a strongly predicted signal peptide and Sec export
  [source: PMID:37290436 "These results suggest that PcECN is externalized using the Sec secretion system"].
- Unlike the *Geobacter* filaments it appears glycosylated
  [source: PMID:37290436 "PcECN appear to be glycosylated"].

### The three-motif, four-heme mismatch
The entry carries only **three** canonical CXXCH motifs but binds four hemes. The one left over is
**heme 3** in both the paper's numbering and UniProt's `ligand_label` grouping — not "the fourth",
which is a different, canonically attached heme (`CFNCH` at 304–308). It is attached by a shorter
`CXCH` at 113–116, and that attachment is **intra-subunit**, through Cys113 and Cys115; what the
assembled polymer supplies is His73 of the neighbour, the heme's other axial ligand. (Which of
His73 and His116 is the distal one is a reading from the motif, not a statement of either source:
the paper uses neither word and the record annotates the two identically.) All four hemes are
resolved in the filament map.

The screen's floor of three motifs is kept as the conservative setting, and with `CXCH` in the
pattern set a floor of four finds this protein too.

> **Corrected 2026-12-31.** This section previously said the heme "is visible only in the assembled
> polymer" and that at a floor of four "the screen returns **nothing at all** from this proteome".
> Both were wrong and both had already been retired in `BASELINE.md`, the project page and the
> screen's own docstring; this file was not swept. The visibility claim overstates the paper — the
> polymer supplies a ligand, not visibility — and the floor-of-four behaviour changed when `CXCH`
> was added to the pattern set.

### What is *not* established
No conductivity, no acceptor, no mutant. The discovering authors say so themselves
[source: PMID:37290436 "While we have not been able to directly measure the conductivity of the PcECN and AvECN"].
The argument offered in its place is the near-identity of heme packing to the *Geobacter* filaments —
and that argument is weaker than it appears. This project measured the deposited coordinates and found
the same nearest-neighbour Fe–Fe spacing in pentaheme nitrite reductases, which are not wires. The
authors make the same observation, though they read it as showing the arrangement is efficient
rather than as a limit on what it can distinguish
[source: PMID:37290436 "Similar four-heme arrays can also be identified in multi-heme enzymes, implying that this arrangement is an optimal path for efficient electron transfer"].
They are explicit that packing is what they infer activity from
[source: PMID:37290436 "given the quaternary structure of the ECNs and the highly conserved heme packing, it is very likely that the two archaeal ECNs function in long-distance electron transfer"],
which is the inference this project measured and rejects.

## Annotation decisions

New (2 rows), both IDA from the structure:
- `GO:0020037` **heme binding** — four hemes resolved per subunit.
- `GO:0051258` **protein polymerization** — the deposition is a helical polymer of this subunit, from
  wild-type cultures, with the processed chain as the polymerising species.

Deliberately **not** added:

- **No `GO:0009055` electron transfer activity.** This is the substantive decision. The Geobacter
  reviews carry it: OmcZ by IDA (measured), OmcS by an accepted IBA, OmcE by `IC` — and even OmcE's IC
  rested on a heme-chain structure *plus* a genetic phenotype that only makes sense if electrons move.
  Here there is neither a measurement nor a phenotype, the authors explicitly decline the claim, and
  this project's own geometry work removes the inference-from-packing shortcut. Recorded as a
  `knowledge_gaps` entry and a suggested experiment instead.
- **No cellular-component row.** The signal peptide and the model's start at residue 24 establish
  export and processing, but nothing in evidence separates a surface-anchored appendage from a released
  filament. `GO:0005576` carries the comment that it is intended for products *not* attached to the
  cell surface, and `GO:0009986` was available to the Geobacter reviews only because shearing intact
  cells recovered the protein. Same reasoning as the OzpA review. Recorded as a question and an
  experiment.
