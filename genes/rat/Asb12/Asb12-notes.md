# Asb12 (Rattus norvegicus, UniProtKB:Q32Q00) Curation Notes

## Identity & Sequence Architecture
- **Gene / Accession**: Rat `Asb12` (`RGD:1561142`, `GeneID:503446`, X chromosome), `UniProtKB:Q32Q00` (`Q32Q00_RAT`, unreviewed TrEMBL, 308 aa, sequence version 1, `PE 3: Inferred from homology`).
- **Domain & repeat features (`Asb12-uniprot.txt`)**:
  - N-terminal ankyrin-repeat solenoid: three PROSITE-ProRule `FT REPEAT` spans (`66..95`, `96..121`, `175..199`) within five tandem repeats detected by SMART (`SM00248; ANK; 5`, matching the five repeats of human `Q8WXK4` and mouse `Q9D738`).
  - C-terminal `SOCS box` (`FT DOMAIN 257..308` by `PROSITE:PS50225`; `InterPro:IPR001496`, `InterPro:IPR036036`, `Pfam:PF07525`, `SMART:SM00969`):
    - Elongin B/C-binding BC box: `270-SLLSQARLVIRRS-282` with invariant **Leu271** and downstream **Cys284** (`283-LC-284`).
    - Cul5-Rbx2-selective Cul5 box: `295-LDIPPVLISYL-305` with conserved central **Pro298**.
- **Phylogenetic / PANTHER placement**:
  - 1:1 mammalian ortholog of human `ASB12` (`UniProtKB:Q8WXK4`) and mouse `Asb12` (`UniProtKB:Q9D738`) in `PANTHER:PTHR24120:SF8` (`ANKYRIN REPEAT AND SOCS BOX PROTEIN 12`, clade `PANTHER:PTN002791126`; `OrthoDB:539213at2759`, `GeneTree:ENSGT00940000153902`). Note that UniProt release 2026_01 shifted its `DR PANTHER` line to `PTHR24136:SF15`.

## Literature & Comparative Evidence
- **Direct rat studies**: PubMed searches (`"Asb12"[tiab] AND (rat OR Rattus)`, `"Q32Q00"`, `"RGD:1561142"`, `"503446"[uid]`) recover zero experimental studies on rat `Asb12` beyond genome assembly and Ensembl gene annotation (`Asb12-uniprot.txt` `RN [1]`–`[2]`).
- **Orthologous biochemical & cellular evidence**:
  - Human `ASB12` (`UniProtKB:Q8WXK4`, ~91% identical across 308 aa) binds `CUL5` and `RNF7`/`RBX2` (and neither `CUL2` nor `RBX1`) to assemble an active Cul5-RING E3 ubiquitin ligase complex (`PMID:16325183`), supporting refinement (`MODIFY`) of all three `GO:0000151` (`ubiquitin ligase complex`) orthology rows (`IBA`, `IEA`, `ISO`) to `GO:0031466` (`Cul5-RING ubiquitin ligase complex`) and retention (`ACCEPT`) of `GO:0061630` (`contributes_to` `ubiquitin protein ligase activity`) and `GO:0016567` (`protein ubiquitination`).
  - By sequence conservation with experimentally characterized ASB-family substrate receptors such as human `ASB2` (`UniProtKB:Q96Q27`; `PMID:15590664`, `PMID:21737450`) and human `ASB12` (`PMID:16325183`), `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`) is proposed as `NEW` (`ISS`, `GO_REF:0000024` from `UniProtKB:Q96Q27`).
  - Mouse `Asb12` (`UniProtKB:Q9D738`, ~96% identical) localizes to the spermatid/sperm acrosomal vesicle (`PMID:35280661`), noted in `description` as comparative context; Bgee in `Asb12-uniprot.txt` records rat `Asb12` expression in skeletal muscle and 5 other tissues without direct rat protein localization data.
- **InterPro2GO over-annotation (`GO:0035556` `intracellular signal transduction`, `InterPro:IPR036036`)**:
  - `rules/arba/_interpro2go.txt` maps `InterPro:IPR036036` (`SOCS box-like domain superfamily`) to `GO:0035556` (`intracellular signal transduction`), generalizing JAK/STAT cytokine-signaling inhibition from canonical SH2-SOCS proteins (`SOCS1`–`SOCS7`, `CISH`) to all SOCS-box E3 ligase adaptors. Marked `MARK_AS_OVER_ANNOTATED` with an upstream `INTERPRO` `source_defects` record on `InterPro:IPR036036`.
