# Curation Notes for Rat Bank1 (`UniProtKB:A0A8I5ZZK5`, `PANTHER:PTHR16267:SF13`)

## Orthology, Sequence Architecture, and Isoform Note

Rat `Bank1` (`UniProtKB:A0A8I5ZZK5`, `RGD:1562802`, 783 aa in UniProt SV=2; 782 aa in `PANTHER19.0.sqlite` SV=1) is the 1:1 mammalian ortholog of human `BANK1` (`UniProtKB:Q8NDB2`) and mouse `Bank1` (`UniProtKB:Q80VH0`) within vertebrate subfamily `PTHR16267:SF13` (`PTN002701876`).

In our non-circular `PANTHER19.0` sequence survey (`interpro/panther/PTHR16267/PTHR16267-bioinformatics/RESULTS.md`), rat `Bank1` preserves the full `SF13` domain architecture:
- N-terminal cryptic TIR domain (preserving core structural determinants aligned to human `PIK3AP1` `PDB:5FOR` [source: PMID:27909057 "Here, we present the structure of the N-terminal region of human BCAP and show that it possesses a canonical TIR fold."]), DBB domain, and tandem ankyrin repeats (`ANK1-ANK2`).
- Complete absence of canonical `YxxM` class IA PI3K p85 SH2-binding motifs (`279-YSAA-282` at the first DBB window, with `0` `YxxM` motifs anywhere in the 783-aa sequence [source: file:interpro/panther/PTHR16267/PTHR16267-bioinformatics/RESULTS.md "**0/19** `SF13` leaves preserve the four canonical `PIK3AP1` `YxxM` sites, and **12/19 (63.2%)** `SF13` leaves — comprising every therian mammal under `PTN000417774` (**0/12** with any `YxxM` motif) — lack `YxxM` motifs altogether"]).
- Strict conservation of the `BLK`-phosphorylated `PLCG2`-recruitment dyad (`482-YDDLY-486` in `A0A8I5ZZK5`) and the C-terminal extended TRAF6-binding motif (`731-PEDENAY-737` in current UniProt SV=2, `Asp733`/`Tyr737`, aligned to `731-PEEENVY-737` of human `Q8NDB2` and `730-PEDENAY-736` of mouse `Q80VH0`).

## Review of Existing GOA Annotations

Rat `Bank1` currently has no direct species-specific experimental GO annotations; all 8 GOA rows are phylogenetic (`IBA` from `PTN000417769` and `PTN002701876`) or electronic (`IEA` from `InterPro:IPR000157` and `ARBA`). Harmonized with `human/BANK1` and `mouse/Bank1`:
- **`ACCEPT` (core conserved functions)**:
  - `GO:0005102` (`signaling receptor binding`, `IBA` `PTN000417769`): conserved `IP3R` (`PMID:11782428`) and TIR-mediated `MYD88`/TLR signalosome engagement (`PMID:31243359`).
  - `GO:1990782` (`protein tyrosine kinase binding`, `IBA` `PTN002701876`): conserved Src-family kinase (`LYN`, `BLK`, `FYN`) scaffolding (`PMID:11782428`, `PMID:21978998`, `PMID:23555801`).
  - `GO:0051898` (`negative regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction`, `IBA` `PTN002701876` from mouse `MGI:2442120`): conserved restraint of CD40-mediated Akt activation [source: PMID:16546095 "Together, our findings suggest that BANK attenuates CD40-mediated Akt activation, thereby preventing hyperactive B cell responses."].
- **`KEEP_AS_NON_CORE` (true cellular outcomes / unentailed broad conserved regulation)**:
  - `GO:0042113` (`B cell activation`, `IBA` `PTN002701876`) and `GO:0050869` (`negative regulation of B cell activation`, `IBA` `PTN002701876`): valid downstream B-cell physiological phenotypes harmonized as non-core across all three mammalian `BANK1` orthologs.
  - `GO:0051246` (`regulation of protein metabolic process`, `IEA` `ARBA:ARBA00028884`): unlike human and mouse `BANK1` (which carry `GO:0050731` `positive regulation of peptidyl-tyrosine phosphorylation` in `existing_annotations`), rat `Bank1` carries no more specific protein-metabolic regulation descendant in `existing_annotations`, and `ARBA:ARBA00028884` provides only generic rule-level evidence, so `KEEP_AS_NON_CORE` is used per the 2026-11-14 granularity ruling.
- **`TOO_GENERAL` (entailed by specific kept annotations on this record)**:
  - `GO:0007165` (`signal transduction`, `IEA` `InterPro:IPR000157`): entailed by `GO:0051898`.
  - `GO:0002682` (`regulation of immune system process`, `IEA` `ARBA:ARBA00027003`): entailed by `GO:0050869`.
