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
- The protein name, "Cytochrome c family protein", carries evidence `ECO:0008006|Google:ProtNLM` —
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
  [PMID:37290436 "We grew WT P. calidifontis (DSM 21063)20 using sodium thiosulfate as the electron acceptor under microaerobic conditions"].
  The same conditions also produce TasA-like bundling filaments, type IV pili and conjugation pili, so
  the ECN had to be separated from other appendages during 2D classification.
- Four hemes per subunit in the map
  [PMID:37290436 "the map showed that each ECN subunit contains four hemes"], and the subunit was
  identified unambiguously
  [PMID:37290436 "A3MW92 was uniquely identified as the ECN protein in P. calidifontis"].
- The mature chain is what polymerises
  [PMID:37290436 "The model starts at the position 24 of the predicted protein, suggesting that A3MW92 is N-terminally processed"],
  consistent with a strongly predicted signal peptide and Sec export
  [PMID:37290436 "These results suggest that PcECN is externalized using the Sec secretion system"].
- Unlike the *Geobacter* filaments it appears glycosylated
  [PMID:37290436 "PcECN appear to be glycosylated"].

### The three-motif, four-heme mismatch
The entry carries only **three** canonical CXXCH motifs but binds four hemes; the fourth is completed
across the subunit interface and is visible only in the assembled polymer. This is not a curiosity:
it is why the nanowire project's sequence screen uses a floor of three heme motifs. At a floor of four
the screen returns **nothing at all** from this proteome, which demonstrably contains an ECN; at three
it returns exactly one candidate, and that candidate is this protein.

### What is *not* established
No conductivity, no acceptor, no mutant. The discovering authors say so themselves
[PMID:37290436 "While we have not been able to directly measure the conductivity of the PcECN and AvECN"].
The argument offered in its place is the near-identity of heme packing to the *Geobacter* filaments —
and that argument is weaker than it appears. This project measured the deposited coordinates and found
the same nearest-neighbour Fe–Fe spacing in pentaheme nitrite reductases, which are not wires. The
authors reach the same conclusion from their own data
[PMID:37290436 "Similar four-heme arrays can also be identified in multi-heme enzymes"].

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
