# lpxD (PP_0138, Q88MH0) — Pseudomonas putida KT2440

## Identity and typing

UniProt Q88MH0 is a reviewed (Swiss-Prot) 351-residue entry
[file:PSEPK/lpxD/lpxD-uniprot.txt "ID   LPXD_PSEPK              Reviewed;         351 AA."],
typed by the LpxD-specific HAMAP rule MF_00523
[file:PSEPK/lpxD/lpxD-uniprot.txt "DR   HAMAP; MF_00523; LpxD; 1."], with the
LpxD-specific NCBIfam equivalog
[file:PSEPK/lpxD/lpxD-uniprot.txt "DR   NCBIfam; TIGR01853; lipid_A_lpxD; 1."] and the
family InterPro entry
[file:PSEPK/lpxD/lpxD-uniprot.txt "DR   InterPro; IPR007691; LpxD."].
It is a homotrimer
[file:PSEPK/lpxD/lpxD-uniprot.txt "CC   -!- SUBUNIT: Homotrimer. {ECO:0000255|HAMAP-Rule:MF_00523}."],
consistent with the left-handed parallel beta-helix fold it shares with LpxA
[file:PSEPK/lpxD/lpxD-uniprot.txt "DR   InterPro; IPR011004; Trimer_LpxA-like_sf."].

## Reaction and pathway position

EC 2.3.1.191
[file:PSEPK/lpxD/lpxD-uniprot.txt "EC=2.3.1.191; Evidence={ECO:0000255|HAMAP-Rule:MF_00523};"],
N-acylating UDP-3-O-acylglucosamine with a (3R)-hydroxyacyl group donated by ACP
[file:PSEPK/lpxD/lpxD-uniprot.txt "CC   -!- FUNCTION: Catalyzes the N-acylation of UDP-3-O-acylglucosamine using 3-"].
UniProt places it in
[file:PSEPK/lpxD/lpxD-uniprot.txt "Bacterial outer membrane biogenesis; LPS lipid A biosynthesis."].
It is the third Raetz step, acting on the LpxC product and feeding LpxH.

## Provenance of the non-ACCEPT calls

Two generic molecular-function parents were marked over-annotated, both because
the exact substrate-defined activity `GO:0103118` is asserted on the same gene
and is strictly more informative:

- `GO:0016740` transferase activity -> `MARK_AS_OVER_ANNOTATED`. An InterPro2GO
  mapping (`GO_REF:0000002`) to a top-level MF parent.
- `GO:0016747` acyltransferase activity, transferring groups other than
  amino-acyl groups -> `MARK_AS_OVER_ANNOTATED`. One notch more specific than
  `GO:0016740` but still substrate-agnostic; it does not distinguish LpxD's
  N-acylation of a UDP-sugar from any other non-amino-acyl acyl transfer.

Neither is a `MODIFY`: both rows are electronic mappings from generic signatures,
so neither carries row-level evidence for the deeper term, and the deeper term is
already annotated independently.

## Caveats

- No experimental literature on *P. putida* LpxD was found; typing rests on the
  HAMAP rule plus the NCBIfam equivalog, both curated systems.
- No deep-research file exists for this gene; the batch TSV still records
  `openscientist_research_status = RUNNING`.
