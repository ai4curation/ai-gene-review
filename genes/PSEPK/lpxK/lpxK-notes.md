# lpxK (PP_2005, Q88LM9) — Pseudomonas putida KT2440

## Identity and typing

UniProt Q88LM9 is a reviewed (Swiss-Prot) 333-residue entry
[file:PSEPK/lpxK/lpxK-uniprot.txt "ID   LPXK_PSEPK              Reviewed;         333 AA."],
typed by the LpxK-specific HAMAP rule MF_00409
[file:PSEPK/lpxK/lpxK-uniprot.txt "DR   HAMAP; MF_00409; LpxK; 1."], with the
LpxK-specific NCBIfam equivalog
[file:PSEPK/lpxK/lpxK-uniprot.txt "DR   NCBIfam; TIGR00682; lpxK; 1."]. It is a P-loop NTPase
[file:PSEPK/lpxK/lpxK-uniprot.txt "DR   InterPro; IPR027417; P-loop_NTPase."],
which grounds the ACCEPTed `GO:0005524` ATP binding row.

## Reaction and pathway position

EC 2.7.1.130
[file:PSEPK/lpxK/lpxK-uniprot.txt "ChEBI:CHEBI:176343, ChEBI:CHEBI:176425, ChEBI:CHEBI:456216;"]
— the gamma-phosphate of ATP to the 4'-position of the tetraacyldisaccharide
1-phosphate intermediate, yielding lipid IV(A)
[file:PSEPK/lpxK/lpxK-uniprot.txt "CC   -!- FUNCTION: Transfers the gamma-phosphate of ATP to the 4'-position of a"].
UniProt places it at
[file:PSEPK/lpxK/lpxK-uniprot.txt "step 6/6."]
of lipid IV(A) biosynthesis — the last step of the pathway, acting on the LpxB
product.

## Provenance of the non-ACCEPT call

`GO:0009244` lipopolysaccharide core region biosynthetic process -> `REMOVE`.
This is the one substantive removal in the batch and the reasoning is
pathway-ordering, not evidence strength. LpxK's product is lipid IV(A), the
4'-phosphorylated tetraacyl disaccharide. Core assembly begins *downstream*,
when WaaA transfers the first Kdo onto lipid IV(A) — the step for which
`GO:0009244` is annotated on `waaA` in this same batch and ACCEPTed there. LpxK
acts entirely before any core sugar is present, so it cannot be involved in core
region biosynthesis; the annotation confuses the lipid A anchor with the core
oligosaccharide attached to it.

The gene retains `GO:0009245` lipid A biosynthetic process (ACCEPT), which is the
correct pathway term, so the `REMOVE` loses no true process claim.

## Caveats

- No experimental literature on *P. putida* LpxK was found; typing rests on the
  HAMAP rule plus the NCBIfam equivalog, both curated systems.
- No deep-research file exists for this gene; the batch TSV still records
  `openscientist_research_status = RUNNING`.
- The removed term's source is `GO_REF:0000118` (TreeGrafter), so the correction
  is a phylogenetic-mapping over-propagation rather than a curator judgement, and
  is recorded as such in the review. The LpxK family and the Kdo/core enzymes sit
  in the same broad "LPS biosynthesis" neighbourhood, which is the likely route
  by which a core-region term reached a lipid A kinase.
