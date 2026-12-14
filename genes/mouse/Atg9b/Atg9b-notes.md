# Curation Notes for Mouse Atg9b (UniProtKB:Q6EBV9)

## Identity & Family Placement
- **Gene symbol**: `Atg9b` (`MGI:MGI:2685420`; synonyms `Apg9l2`, `Nos3as`)
- **UniProtKB**: `Q6EBV9` (`SV=2`, `922 aa`)
- **PANTHER 19.0**: `PANTHER:PTHR13038` (`APG9 AUTOPHAGY 9`), subfamily `PTHR13038:SF14` (`AUTOPHAGY-RELATED PROTEIN 9B`), tree leaf `PTN000315601` (PAINT seed for `GO:0000407` and `GO:0005776`). Vertebrate-specific tissue-restricted paralog of `Atg9a` arising at gnathostome duplication node `PTN000315586`, enriched in placenta/trophoblast, pituitary, testis, and hepatocytes (`PMID:15755735`, `PMID:28740555`, `PMID:37938170`).

## Conserved Architecture & Residue Mapping (`Q6EBV9`, `SV=2`)
- **Extended N-terminal disordered region (`1–184`) + AP-4 sorting motif**: `150-YERLE-154` (`Tyr150`, matching human `ATG9B` `151-YERLE-155` and human/mouse `ATG9A` `8-YQRLE-12`).
- **Homotrimeric scramblase core (`ATG9` domain)**: 4 transmembrane helices (`TM1`–`TM4`) + 2 membrane-reentrant helices (`RMH1`/`H1` and `RMH2`/`H2`), matching the 4.2 A cryo-EM homotrimer of human `ATG9B` (`PMID:37938170`).
- **TM4 pore-lining & lateral-groove signature**: `557-VLTTMTALGVTATVARSF-574` (`Thr562`, `Gly565`, `Thr569`, `Arg572`), conserving all pore-lining positions characterized in human `ATG9A` (`Q7Z3C6`: `T412`, `G415`, `T419`, `R422`) and human `ATG9B` (`Q674R7`: `T563`, `G566`, `T570`, `R573`).
- **C-terminal platform ER-to-Golgi export motif**: `665-GVGDI-669` (`Gly667`, equivalent to human `ATG9A` `Gly516`).

## Literature Search for Direct Biochemical Assay on Mouse `Atg9b` (`ND` `GO:0003674` Verification)
- Targeted literature searches of PubMed and cached corpus publications for mouse `Atg9b` / `Apg9l2` / `Nos3as` (` Mus musculus ` `Q6EBV9`, `MGI:2685420`) covering `("Atg9b" OR "Apg9l2" OR "Nos3as") AND (mouse OR murine) AND (scramblase OR liposome OR biochemical OR activity)` identified primary studies on mouse `Atg9b` transcript/expression (`PMID:15234981`, `PMID:15755735`) and hepatocyte RNAi macroautophagy phenotypes (`PMID:28740555`), whereas direct purified proteoliposome phospholipid scramblase reconstitution and cryo-EM determination were performed on human `ATG9B` (`UniProtKB:Q674R7`, `PMID:37938170`), human `ATG9A` (`UniProtKB:Q7Z3C6`, `PMID:33106659`, `PMID:32610138`), and yeast `Atg9` (`UniProtKB:Q12142`, `PMID:33106658`).
- Consequently, no primary publication experimentally assays a molecular function directly on mouse `Atg9b` (`Q6EBV9`) protein itself, making the MGI `ND` annotation on `GO:0003674` (`GO_REF:0000015`) valid under `nd_case: INFERABLE` (since `GO:0017128` `phospholipid scramblase activity` is soundly inferred by `IBA` from `PANTHER:PTN000315580` and `ISS` from `UniProtKB:Q7Z3C6`, and directly demonstrated on 1:1 human ortholog `ATG9B` in `PMID:37938170`).

## Upstream Curation Defects Identified (`PMID:28740555`, MGI)
- **`GO:0061684` (`chaperone-mediated autophagy`, `IMP`, `PMID:28740555`) -> `REMOVE` (`WRONG_TERM` in `MGI`)**:
  - Wang et al. (`PMID:28740555`) silenced `Atg9b` in murine AML12 hepatocytes and assayed macroautophagic LC3 lipidation, EGFP-mCherry-LC3 autophagosome-lysosome flux, and p62/SQSTM1 recruitment to Atg5-Atg12-LC3 phagophores. In Figure 3e they noted transcriptomic up-regulation of `Hspa8`/`Lamp1`/`Hsp90aa1` in tumor-bearing livers as a secondary response to accumulated ubiquitinated proteins, and explicitly showed that `Atg9b` knockdown had minimal effect on LAMP-2 expression or localization. Chaperone-mediated autophagy (direct HSC70/LAMP-2A translocation across the lysosomal membrane without phagophores) was neither assayed nor shown to require `Atg9b`; macroautophagy (`GO:0006914`) and autophagosome organization (`GO:1905037`) from `PMID:28740555` are already annotated on `Atg9b`.
- **`GO:0045184` (`establishment of protein localization`, `IMP`, `PMID:28740555`) -> `MARK_AS_OVER_ANNOTATED`**:
  - Curated from failure of p62/SQSTM1-ubiquitinated cargo complexes to dock onto LC3-positive phagophore membranes in `Atg9b`-knockdown AML12 cells (`PMID:28740555`), which is a downstream readout of defective phagophore biogenesis rather than a general protein-localization activity.
- **`GO:0060349` (`bone morphogenesis`, `ISS` `WITH UniProtKB:Q68FE2`) & `GO:0097300` (`programmed necrotic cell death`, `ISS` `WITH UniProtKB:Q68FE2`) -> `MARK_AS_OVER_ANNOTATED`**:
  - Cross-paralog `ISS` transfer from mouse `Atg9a` (`Q68FE2`, `PMID:27811852`); harmonized with `human/ATG9B` (`Q674R7`), since `Atg9b` was not implicated in embryonic bone-surface necrosis and exhibits tissue-restricted expression.
