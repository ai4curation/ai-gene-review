# PLAF7 ERC notes

- `just fetch-gene PLAF7 ERC` seeded five GOA rows for Q8IIR7/PF3D7_1108600:
  two `GO:0005509 calcium ion binding` rows, two root `GO:0005783
  endoplasmic reticulum` rows and one `GO:0006886 intracellular protein
  transport` TAS row.
- `just paint-losses PLAF7 ERC` reported no IRD or IKR loss on the PfERC
  lineage.
- PfERC is present in PANTHER family `PTHR10827:SF85`, but the fetched GOA has
  no IBA row for this protein. Candidate PAINT requests from this review:
  seed `GO:0005509 calcium ion binding` on the CREC/EF-hand node containing
  PfERC; seed `GO:0005788 endoplasmic reticulum lumen` only on a narrower branch
  where signal-peptide entry into the secretory pathway and a C-terminal ER
  retrieval motif are conserved.

## Evidence summary

- La Greca et al. 1997 is abstract-only in the local cache. The abstract reports
  a corrected C-terminal `IDEL` motif, an apparent sixth EF-hand, confirmation of
  PfERC by `45Ca2+` blotting and partial protein sequencing, and Pfgrp
  colocalization in asexual-stage parasites. Its protein-trafficking statement
  is explicitly a hypothesis: "may play a role in protein trafficking" [PMID:9364972].
- Hall et al. 2002 (`PMID:12368867`) is abstract-only and covers P. falciparum
  chromosomes 1, 3-9 and 13. ERC/PF3D7_1108600 is on chromosome 11, so the
  GeneDB ISS calcium-binding row is treated as biologically right but not
  directly verified by this blanket genome-annotation citation.
- Fierro et al. 2020 is full text in the local cache. The endogenous HA-tagged
  protein colocalized with the ER chaperone BiP; PfERC knockdown blocked PVM
  rupture and proteolytic maturation of PMX and SUB1; the same knockdown did
  not measurably block ER calcium storage, PMX trafficking to exonemes, MSP1
  trafficking to the merozoite surface, EBA175 trafficking to micronemes or RAP1
  trafficking/processing in rhoptries [PMID:32098818].
- The 2020 model places PfERC upstream of the unknown protease required for PMX
  maturation. No direct PfERC-PMX interaction was detected by anti-HA
  co-immunoprecipitation, so the immediate PfERC client remains open.
- No replacement biological-process row is proposed for the removed
  `intracellular protein transport` row. The P. falciparum GOA set does not show
  a pattern of annotating upstream egress-protease regulators to
  `regulation of proteolysis` or to an egress process term, and the Fierro et al.
  model leaves PfERC's immediate Ca2+-dependent partner upstream of PMX
  unknown.

## Annotation decisions

| Term | Evidence | Decision |
| --- | --- | --- |
| `GO:0005509` calcium ion binding | InterPro IEA, GeneDB ISS | `ACCEPT`: PfERC has multiple EF hands and direct 45Ca2+ blot support. |
| `GO:0005783` endoplasmic reticulum | GeneDB IDA, UniProt SubCell IEA | `ACCEPT`: direct Pfgrp/PfBiP colocalization supports the root ER location. |
| `GO:0006886` intracellular protein transport | GeneDB TAS | `REMOVE`: the original transport role was speculative and later knockdown data argue against bulk secretory trafficking as the PfERC function. |
| `GO:0005788` endoplasmic reticulum lumen | new IC | `NEW`: soluble signal-peptide protein with an ER retrieval motif and ER-marker colocalization. |
