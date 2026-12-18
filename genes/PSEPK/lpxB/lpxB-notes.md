# lpxB (PP_0135, Q88MG7) — Pseudomonas putida KT2440

## Identity and typing

UniProt Q88MG7 is a reviewed (Swiss-Prot) 375-residue entry
[file:PSEPK/lpxB/lpxB-uniprot.txt "ID   LPXB_PSEPK              Reviewed;         375 AA."].
It is typed by the LpxB-specific HAMAP rule MF_00392
[file:PSEPK/lpxB/lpxB-uniprot.txt "DR   HAMAP; MF_00392; LpxB; 1."], carries the
LpxB-specific NCBIfam equivalog
[file:PSEPK/lpxB/lpxB-uniprot.txt "DR   NCBIfam; TIGR00215; lpxB; 1."], and is named
lipid-A-disaccharide synthase on that rule's authority
[file:PSEPK/lpxB/lpxB-uniprot.txt "RecName: Full=Lipid-A-disaccharide synthase"].

## Reaction and pathway position

EC 2.4.1.182
[file:PSEPK/lpxB/lpxB-uniprot.txt "EC=2.4.1.182; Evidence={ECO:0000255|HAMAP-Rule:MF_00392};"],
condensing lipid X with UDP-2,3-diacylglucosamine to give the lipid A disaccharide
[file:PSEPK/lpxB/lpxB-uniprot.txt "CC   -!- FUNCTION: Condensation of UDP-2,3-diacylglucosamine and 2,3-"].
UniProt places it in
[file:PSEPK/lpxB/lpxB-uniprot.txt "Bacterial outer membrane biogenesis; LPS lipid A biosynthesis."].
It is step 5 of the Raetz pathway, taking the LpxH product (lipid X) and the LpxD
product and handing the disaccharide to LpxK.

## Provenance of the non-ACCEPT call

`GO:0005543` phospholipid binding -> `MARK_AS_OVER_ANNOTATED`. The row is
TreeGrafter-only (`GO_REF:0000118`) with no LpxB-specific experimental or rule
support. Both LpxB substrates are acylated glucosamine phosphates — lipid X and
UDP-2,3-diacylglucosamine, as named in the reaction above — not the
glycerophospholipids (1,2-diacylglycerol-3-phosphate derivatives) that
`GO:0005543` describes. Nothing in the record asserts a distinct
phospholipid-binding activity separable from substrate engagement by the
catalytic site, so the term is downgraded rather than retained as non-core.

## Caveats

- No experimental literature on *P. putida* LpxB was found; the whole review
  rests on the HAMAP rule plus the family-specific NCBIfam equivalog, both of
  which are curated systems rather than unvetted predictions. The two ACCEPTed
  terms (`GO:0008915`, `GO:0009245`) are the rule's own consequents.
- No deep-research file exists for this gene; the batch TSV still records
  `openscientist_research_status = RUNNING`.
