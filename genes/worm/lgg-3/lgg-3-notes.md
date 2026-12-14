# lgg-3 (Caenorhabditis elegans, UniProtKB:Q10931) curation notes

## 2026-12-13 Batch 45 PTHR13385 family-aligned review

- **Subfamily & architecture**: `Q10931` (`WB:WBGene00002982`, `B0336.8`, `118 aa`, `SV=1`) is the sole *C. elegans* member of `PANTHER:PTHR13385:SF0` (leaf `PANTHER:PTN000333064`). Verified programmatically in `interpro/panther/PTHR13385/PTHR13385-bioinformatics/RESULTS.md` and `lgg-3-uniprot.txt`: terminates at exposed `Gly118` (`115-PAYG-118`, `FT CROSSLNK 118`), conserves `ATG-5`-interface residues `Phe82` (`79-NKSFAPS-85`) and `Asp87` (`84-PSPDQFE-90`) plus continuous E3-patch residues `Ala37` and `Tyr117`, carries `Met47` at the position homologous to human `Trp73` alongside basic `Lys28`/`Lys46`, and contains a functionally characterized `LIR` motif `90-FETL-93` (`FT MOTIF 90..93`) that directly binds `LGG-2` (`PubMed:26687600`).
- **MOD description audit (`lgg-3-deep-research-wormbase.md`)**:
  - Generated verbatim via `ai_gene_review.etl.mod_description_deep_research worm lgg-3`.
  - Audited as `DISPUTED` with two `OUTDATED_STATEMENT` `source_defects` (`resource: WORMBASE`, `record: WB:WBGene00002982`, `slot: MOD_provided_gene_description`) because the legacy WormBase text presents `LGG-3` function solely as a homology prediction and states that large-scale RNAi caused no obvious abnormalities, whereas targeted worm RNAi studies established shortened adult lifespan (`PMID:17204841`), reduced seam-cell and intestinal `LGG-1::GFP` autophagosomes (`PMID:27875098`, `PMID:28758895`), and `Cry5B` pore-forming toxin sensitivity (`PMID:27875098`).
- **Key annotation decisions (all 28 GOA rows covered)**:
  - Noted that `PMID:24185444` (Zhang et al. 2013) directly mutates *atg-16.1*, *atg-16.2*, and *atg-5* (ComplexPortal/UniProtKB projected complex-level annotations onto `lgg-3`), while `PMID:28758895` and `PMID:27875098` directly knock down `lgg-3` in *C. elegans*.
  - `GO:0034045` (3 rows: `IBA`, `IEA`, `NAS`): `MODIFY` -> `GO:0061908` (`phagophore`).
  - `GO:0005737` (2 rows: `IEA`, `NAS`): `TOO_GENERAL`.
  - `GO:0034727` (`PMN`, `IBA`): `REMOVE` (`PROPAGATION_BAD`, `LINEAGE_OR_TAXON_MISMATCH`) with `GO_CENTRAL` `source_defects`.
  - `GO:0001778` (`plasma membrane repair`), `GO:0097237` (`cellular response to toxic substance`), `GO:0098792` (`xenophagy`, `PMID:27875098`), `GO:0008340` (`determination of adult lifespan`, `PMID:17204841`), `GO:0000422` (`mitophagy`), `GO:0061723` (`glycophagy`), and `GO:0097352` (`autophagosome maturation`): `KEEP_AS_NON_CORE`.
