# Pik3ap1 (Rattus norvegicus, UniProtKB:F1M784) — Curation Notes

## 1. Identity, Sequence & Orthology

- **Gene / UniProt**: *Pik3ap1* (`RGD:1307744`, synonym `LOC100361758`), `UniProtKB:F1M784` (`812` aa unreviewed TrEMBL, sequence version 4; `PE=1: Evidence at protein level` via multi-organ rat phosphoproteomics in `PMID:22673903`; `PANTHER:PTHR16267:SF12`).
- **Conserved domain & motif architecture** (`file:interpro/panther/PTHR16267/PTHR16267-bioinformatics/RESULTS.md`):
  - Preserves the full-length BCAP-L architecture: N-terminal cryptic **TIR domain** (`8–146`, retaining conserved core positions `S17`, `L101`, `L102`, and `D118` matching mouse `Q9EQ32`), **DBB homodimerization domain** (`182–318`), central **ankyrin-repeat tandem**, and **all four canonical `YxxM` class IA PI3K p85 SH2-docking motifs** at `264-YTDM-267`, `420-YESM-423`, `445-YESM-448`, and `460-YVEM-463`, plus the distal `570-YVSS-573` phosphotyrosine motif [source: file:interpro/panther/PTHR16267/PTHR16267-bioinformatics/RESULTS.md "264-YTDM-267, 420-YESM-423, 445-YESM-448, 460-YVEM-463 in rat F1M784"].
  - Note: UniProt's automated `PROSITE-ProRule:PRU00204` caution comment reflects divergence of the cryptic BCAP TIR fold from canonical MyD88/TLR BB-loop signatures rather than a sequence defect, as solved crystallographically for human BCAP in `PMID:27909057` [source: PMID:27909057 "Here, we present the structure of the N-terminal region of human BCAP and show that it possesses a canonical TIR fold."].

## 2. Harmonization Across Orthologs & Isoform-Projection Audit

- **Core functions (`ACCEPT`)**: Harmonized with read-only human `PIK3AP1` (`Q6ZUJ8`) and mouse `Pik3ap1` (`Q9EQ32`):
  - `GO:0036312` (`phosphatidylinositol 3-kinase regulatory subunit binding`, `IBA`/`IEA`/`ISO`)
  - `GO:0005102` (`signaling receptor binding`, `IBA`)
  - `GO:0042802` (`identical protein binding`, `IEA`/`ISO`)
  - `GO:0051897` (`positive regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction`, `IEA`/`ISO`)
  - `GO:0005829` (`cytosol`, `IBA` `is_active_in` and `IEA`/`ISO` `located_in`)
  - `GO:0005886` (`plasma membrane`, `IEA`/`ISO` `located_in`)
- **Broad parent terms (`TOO_GENERAL`)**: `GO:0005737` (`cytoplasm`), `GO:0016020` (`membrane`), and `GO:0007165` (`signal transduction`), each entailed by specific terms (`GO:0005829`, `GO:0005886`, `GO:0051897`) asserted on this record.
- **TLR2/4/7/9 & inflammatory regulation (`KEEP_AS_NON_CORE`)**: `GO:0034134`, `GO:0034142`, `GO:0034154`, `GO:0034162`, `GO:0050727`, and `GO:0034122` (`negative regulation of toll-like receptor signaling pathway`, `ISO` from full-length mouse `PR:Q9EQ32-1` BCAP-L, matching full-length `812`-aa TIR-containing `F1M784`) [source: PMID:20728433 "We propose that BCAP-(L) (but not BCAP-(S)) is a negative regulator of the TLR-mediated host defense system in macrophages."] [source: PMID:22187458 "BCAP-deficient macrophages and mice are hyperresponsive to TLR agonists and have reduced PI3K activation."].
- **Source defects audited (`REMOVE`)**:
  - `GO:0034123` (`positive regulation of toll-like receptor signaling pathway`, `ISO`, `supporting_entities: [MGI:MGI:1933177, PR:Q9EQ32-2]`, assigned by `RGD`): RGD projected an isoform-specific RNAi phenotype of N-terminally truncated TIR-less mouse **BCAP-S** (`PR:Q9EQ32-2`, lacking aa `1–179`) onto the un-isoform-resolved TrEMBL canonical entry `F1M784` (`812` aa, encoding full-length TIR-containing `BCAP-L` — note that TrEMBL entry status does not rule out biological expression of a short isoform in rat, which is captured in `suggested_questions`), creating a spurious opposite-sign claim alongside `GO:0034122`. Marked `REMOVE` with `source_defects` (`resource: RGD`, `defect_type: WRONG_GENE_PRODUCT`, `cause: OVER_PROPAGATION`).
  - `NOT involved_in GO:0043122` (`regulation of canonical NF-kappaB signal transduction`, `ISO`, `RGD`) and `NOT involved_in GO:0043408` (`regulation of MAPK cascade`, `ISO`, `RGD`): Projected from mouse `Pik3ap1` (`PMID:22187458`), where unchanged LPS-induced IκBα degradation and MAPK phosphorylation in one macrophage assay were overinterpreted into blanket negative annotations contradicted by companion macrophage and TIR-domain data in `PMID:22187460`. Marked `REMOVE` with `source_defects` (`resource: RGD`, `cause: OVERINTERPRETED_RESULT`).
