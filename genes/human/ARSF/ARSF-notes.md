# ARSF Curation Notes (`UniProtKB:P54793`, `PANTHER:PTHR42693:SF2`)

## Summary & Key Findings

- **Genomic Origin & Biochemical Activity**: `ARSF` is the fourth member of the Xp22.3 arylsulfatase cluster (`STS`/`ARSC`, `ARSD`, `ARSL`/`ARSE`, `ARSF`), sharing identical splice-site architecture across the cluster while being absent from murid rodent genomes ([PMID:9192838], [PMID:16174644], [PMID:28257906]).
- **Catalytic Mechanism**: Human `ARSF` (`P54793`, `sv=4`, 590 aa) carries an N-terminal signal peptide (`1..22`), the conserved `78-CSPSR-82` sulfatase motif (`Cys78` oxidized to C-alpha-formylglycine), catalytic `His139`, and divalent-metal-coordinating residues (`Asp38`, `Asp39`, `Lys137`, `His293`, `Asp345`, `His346`, `Lys370`). Puca et al. ([PMID:9192838], `"Expression of the ARSF cDNA in COS cells resulted in a heat-labile arylsulfatase activity that is not inhibited by warfarin"`) demonstrated active arylsulfatase catalysis against synthetic aryl sulfates (`4-methylumbelliferyl sulfate`, confirmed in [PMID:11177574]), and Zito et al. ([PMID:15962010]) co-expressed `ARSF` with `SUMF1` and `SUMF2` in COS-7 cells during analysis of ER formylglycine activation.
- **Knowledge Gap**: No endogenous physiological substrate or human Mendelian deficiency phenotype has been identified for `ARSF` (`BP_DARK` / `RESIDUAL_SUBGAP`).

## GOA Annotation Audit (`8` existing rows)

1. `GO:0004065` (`arylsulfatase activity` — `IBA`, `IDA PMID:9192838`, `IEA`, `TAS PMID:9192838`) -> **`ACCEPT`**. Directly demonstrated in COS cells ([PMID:9192838], [PMID:11177574]); because no distinct physiological substrate is yet known, `GO:0004065` represents the most specific experimentally established molecular function of `ARSF`.
2. `GO:0005576` (`extracellular region`, `IEA`, `GO_REF:0000044`, `UniProtKB-SubCell:SL-0243`) -> **`KEEP_AS_NON_CORE`**. Supported by the cleavable N-terminal signal peptide (`1..22`), absence of transmembrane helices or lysosomal/ER retention motifs, and UniProt subcellular location (`CC -!- SUBCELLULAR LOCATION: Secreted {ECO:0000305}.`), though direct endogenous human localization remains uncharacterized.
3. `GO:0005788` (`endoplasmic reticulum lumen` — `IEA ARBA:ARBA00028691`, `TAS Reactome:R-HSA-1614362`) -> **`KEEP_AS_NON_CORE`**. Transient maturation compartment where ER-resident `SUMF1` oxidizes `Cys78` to formylglycine during secretory transit ([PMID:15962010], `Reactome:R-HSA-1614362`), matching `ARSA` and `ARSL`.
4. `GO:0070062` (`extracellular exosome`, `HDA`, `PMID:19056867`) -> **`MARK_AS_OVER_ANNOTATED`**. High-throughput LC-MS/MS urinary exosome survey (`PMID:19056867`) without functional validation, matching `ARSA`, `ARSL`, and `GALNS`.

## Affinage Evaluation (`ARSF-deep-research-affinage.md`)

- **Record**: `https://affinage.wi.mit.edu/api/gene/ARSF` (`self_evaluation_pairwise: win`, `faith_pct: 66.7%`, `citation_count: 3`).
- **Assessment**: `LOW_QUALITY` (`relevance: HIGH`). Accurately cites `PMID:9192838` and `PMID:11177574` for in vitro arylsulfatase activity, but commits species conflation in its human narrative (`"ARSF protein localizes to the acrosome region of sperm, and a reduced proportion of acrosome-positive sperm in subfertile stallions with impaired acrosomal exocytosis links ARSF to acrosomal function [PMID:38816557]."`, importing equine *Equus caballus* sperm proteomics into the human mechanism summary without human evidence), grounds `molecular_activity` only to coarse `GO:0016787` (`hydrolase activity`) rather than `GO:0004065`, and falls below faithfulness threshold (`faith_pct = 66.7%`). Recorded under `source_defects` (`SPECIES_CONFLATION`); not cited in `core_functions`.
