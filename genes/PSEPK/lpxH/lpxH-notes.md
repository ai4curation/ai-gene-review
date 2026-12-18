# lpxH (PP_4467, Q88IU7) — Pseudomonas putida KT2440

## Identity and typing

UniProt Q88IU7 is a reviewed (Swiss-Prot) 240-residue entry
[file:PSEPK/lpxH/lpxH-uniprot.txt "ID   LPXH_PSEPK              Reviewed;         240 AA."],
typed by the LpxH-specific HAMAP rule MF_00575
[file:PSEPK/lpxH/lpxH-uniprot.txt "DR   HAMAP; MF_00575; LpxH; 1."], with the
LpxH-specific NCBIfam equivalog
[file:PSEPK/lpxH/lpxH-uniprot.txt "DR   NCBIfam; TIGR01854; lipid_A_lpxH; 1."]. The fold is
calcineurin-like metallophosphoesterase
[file:PSEPK/lpxH/lpxH-uniprot.txt "DR   InterPro; IPR004843; Calcineurin-like_PHP."].

## Reaction and pathway position

EC 3.6.1.54
[file:PSEPK/lpxH/lpxH-uniprot.txt "ChEBI:CHEBI:57957, ChEBI:CHEBI:78847; EC=3.6.1.54;"],
hydrolysing the pyrophosphate bond of UDP-2,3-diacylglucosamine to lipid X plus UMP
[file:PSEPK/lpxH/lpxH-uniprot.txt "CC   -!- FUNCTION: Hydrolyzes the pyrophosphate bond of UDP-2,3-"].
UniProt places it at
[file:PSEPK/lpxH/lpxH-uniprot.txt "step 4/6."]
of lipid IV(A) biosynthesis — after LpxD, producing the lipid X that LpxB
condenses.

## Metal centre and topology

Two manganese ions per subunit
[file:PSEPK/lpxH/lpxH-uniprot.txt "Name=Mn(2+); Xref=ChEBI:CHEBI:29035; Evidence={ECO:0000255|HAMAP-"],
explicitly a binuclear centre
[file:PSEPK/lpxH/lpxH-uniprot.txt "Note=Binds 2 Mn(2+) ions per subunit in a binuclear metal center."].
This grounds the ACCEPTed `GO:0030145` manganese ion binding row.

Topology is peripheral, not integral, and on the cytoplasmic face
[file:PSEPK/lpxH/lpxH-uniprot.txt "CC   -!- SUBCELLULAR LOCATION: Cell inner membrane {ECO:0000255|HAMAP-"],
continuing "Peripheral membrane protein ... Cytoplasmic side". That is why both
`GO:0005886` plasma membrane and `GO:0019897` extrinsic component of plasma
membrane are ACCEPTed and are jointly more informative than either alone.

## Provenance of the non-ACCEPT calls

- `GO:0005737` cytoplasm -> `MARK_AS_OVER_ANNOTATED`. The record places the
  protein on the cytoplasmic *side of the inner membrane* as a peripheral
  protein, which `GO:0019897` captures exactly; a bare cytoplasm row works
  against that resolution. (Note this is a bacterium, so the CLAUDE.md
  cytoplasm policy's eukaryote-only `TOO_GENERAL` relabel does not apply, and
  cytoplasm is in principle an informative contrast here — the objection is the
  conflict with the membrane-association evidence, not generality as such.)
- `GO:0016462` pyrophosphatase activity -> `MARK_AS_OVER_ANNOTATED`, and
  `GO:0016787` hydrolase activity -> `MARK_AS_OVER_ANNOTATED`. Both are generic
  parents of the exact `GO:0008758` UDP-2,3-diacylglucosamine hydrolase activity
  asserted on the same gene. Neither is a `MODIFY`: the rows are electronic
  mappings from generic signatures and carry no row-level evidence for the
  substrate-defined child.

## Caveats

- No experimental literature on *P. putida* LpxH was found; typing rests on the
  HAMAP rule plus the NCBIfam equivalog, both curated systems.
- No deep-research file exists for this gene; the batch TSV still records
  `openscientist_research_status = RUNNING`.
