# ARSH Curation Notes (`UniProtKB:Q5FYA8`, `PANTHER:PTHR42693:SF16`)

## Summary & Key Findings

- **Genomic Identification & Domain Architecture**: `ARSH` was identified on human Xp22.3 by Sardiello et al. ([PMID:16174644]) as one of four novel human sulfatases (`ARSH`, `ARSI`, `ARSJ`, `ARSK`) absent in murid rodents. Comparative mammalian analyses by Holmes ([PMID:28257906]) showed that `ARSH` belongs to the X-linked sulfatase gene complex, lacks an N-terminal signal peptide sequence in primates, and retains conserved Ca2+-binding, active-site (`55-CTPSR-59`, `Cys55`, `His117`, `Asp15`, `Asp16`, `Lys115`, `His271`, `Asp323`, `Asn324`, `Lys348`), and two predicted transmembrane helices (`167..187` and `189..209` in `Q5FYA8`, homologous to the antiparallel membrane-anchoring stem of `STS`).
- **Biochemical Activity & Knowledge Gap**: Sardiello et al. ([PMID:16174644]) demonstrated `SUMF1`-dependent arylsulfatase activity (`GO:0004065`) for human `ARSH` against synthetic aryl-sulfate substrates, whereas its endogenous physiological substrate, exact membrane compartment, and in vivo biological role remain uncharacterized (`BP_DARK` / `RESIDUAL_SUBGAP`). A colorectal cancer cell-line study ([PMID:38844922]) reported transcriptional/expression modulation of `ARSH` downstream of `SULF1` knockdown without biochemical characterization of `ARSH` itself.

## GOA Annotation Audit (`5` existing rows)

1. `GO:0004065` (`arylsulfatase activity` — `IBA GO_REF:0000033`, `TAS PMID:16174644`) -> **`ACCEPT`**. `ARSH` retains the intact catalytic machinery (`Cys55` in `55-CTPSR-59`, `His117`, `Asp15`/`Asp16`) and was identified and functionally validated as an active `SUMF1`-dependent arylsulfatase in [PMID:16174644].
2. `GO:0005788` (`endoplasmic reticulum lumen` — `IEA ARBA:ARBA00028691`, `TAS Reactome:R-HSA-1614362`) -> **`KEEP_AS_NON_CORE`**. Reflects luminal exposure of the `Cys55` sulfatase domain to ER-resident `SUMF1` for formylglycine generation ([PMID:16174644], `Reactome:R-HSA-1614362`).
3. `GO:0016020` (`membrane`, `IEA`, `GO_REF:0000044`, `UniProtKB-SubCell:SL-0162`) -> **`KEEP_AS_NON_CORE`**. Supported by two conserved hydrophobic transmembrane helices (`167..187` and `189..209` in `Q5FYA8`, `file:human/ARSH/ARSH-uniprot.txt`, [PMID:28257906]); because the specific cellular membrane has not been experimentally resolved, `GO:0016020` is as precise as current evidence allows.

## Affinage Evaluation (`ARSH-deep-research-affinage.md`)

- **Record**: `https://affinage.wi.mit.edu/api/gene/ARSH` (`self_evaluation_pairwise: blank`, `faith_pct: 100.0%`, `citation_count: 1`).
- **Assessment**: `LOW_QUALITY` (`relevance: LOW`). Cites only a single 2024 colorectal cancer `SULF1`-knockdown paper (`PMID:38844922`), leaves all mechanism-profile slots empty, and falsely asserts in its narrative that `"the enzymatic activity, substrates, localization, and direct molecular mechanism of ARSH have not been characterized in the available corpus"` — completely missing the foundational identification and `SUMF1`-dependent arylsulfatase characterization by Sardiello et al. ([PMID:16174644]) and comparative domain/transmembrane analysis by Holmes ([PMID:28257906]). Recorded as `WRONG_STATEMENT` under `source_defects`; not cited in `core_functions`.
