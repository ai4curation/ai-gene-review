# lpxC (PP_1162, Q88N71) — Pseudomonas putida KT2440

## Identity and typing

UniProt Q88N71 is a reviewed (Swiss-Prot) 303-residue entry
[file:PSEPK/lpxC/lpxC-uniprot.txt "ID   LPXC_PSEPK              Reviewed;         303 AA."],
typed by the LpxC-specific HAMAP rule MF_00388
[file:PSEPK/lpxC/lpxC-uniprot.txt "DR   HAMAP; MF_00388; LpxC; 1."] with the matching
NCBIfam equivalog
[file:PSEPK/lpxC/lpxC-uniprot.txt "DR   NCBIfam; TIGR00325; lpxC; 1."] and the
family-specific InterPro signature
[file:PSEPK/lpxC/lpxC-uniprot.txt "DR   InterPro; IPR004463; UDP-acyl_GlcNac_deAcase."].

## Reaction and pathway position

EC 3.5.1.108
[file:PSEPK/lpxC/lpxC-uniprot.txt "ChEBI:CHEBI:137740, ChEBI:CHEBI:173225; EC=3.5.1.108;"],
the deacetylation that commits UDP-GlcNAc to lipid A
[file:PSEPK/lpxC/lpxC-uniprot.txt "CC   -!- FUNCTION: Catalyzes the hydrolysis of UDP-3-O-myristoyl-N-"].
UniProt places it at
[file:PSEPK/lpxC/lpxC-uniprot.txt "step 2/6."]
of lipid IV(A) biosynthesis — i.e. immediately after LpxA and before LpxD. This
is the committed and rate-determining step of the Raetz pathway, which is why
LpxC is the pathway's principal antibacterial target.

## Zinc dependence

The record carries an explicit zinc cofactor
[file:PSEPK/lpxC/lpxC-uniprot.txt "Name=Zn(2+); Xref=ChEBI:CHEBI:29105; Evidence={ECO:0000255|HAMAP-"],
plus `KW   Metal-binding` and `KW   Zinc` and three HAMAP-derived `FT BINDING`
sites. LpxC is a zinc-dependent amidohydrolase, not a serine or cysteine
hydrolase, and the metal is catalytic rather than structural.

GOA carries no `GO:0008270` zinc ion binding row for this gene. That is a real
annotation gap: the sibling metalloenzyme in this same batch, `lpxH`, does carry
its metal term (`GO:0030145` manganese ion binding) and the review ACCEPTs it.
Whether to file the zinc term as a `NEW` row was raised in review as a
suggestion; it is recorded here so the asymmetry between the two metalloenzymes
is documented rather than silent.

## Provenance of the review calls

Both existing rows are ACCEPTed and both are consequents of the LpxC HAMAP rule:
`GO:0103117` (the exact deacetylase activity) and `GO:0009245` (lipid A
biosynthetic process). There is no non-ACCEPT call on this gene.

## Caveats

- No experimental literature on *P. putida* LpxC was found; typing rests on the
  HAMAP rule and the NCBIfam equivalog, both curated systems.
- No deep-research file exists for this gene; the batch TSV still records
  `openscientist_research_status = RUNNING`.
