# Asb1 (mouse, UniProtKB:Q9WV74) — Research & Curation Notes

## Architecture and Orthology (`PANTHER:PTHR24173:SF27`)
- Mouse `Asb1` (`UniProtKB:Q9WV74`, 336 aa, sequence version 1) is the 1:1 mammalian ortholog of human `ASB1` (`UniProtKB:Q9Y576`, 335 aa, >94% sequence identity) in `PANTHER:PTHR24173:SF27`.
- Verified SOCS-box coordinates in `UniProtKB:Q9WV74` (`sv=1`): BC-box hydrophobic anchor `Leu301` (`301-LSLCRVAVRRAL-312`) and canonical `Cul5`-box proline `Pro326` (`323-LPLP-326`), matching human `ASB1` `Leu300` and `Pro325`.

## In Vivo Mouse Genetic & Biochemical Evidence
1. **Spermatogenesis / Spermiogenesis and `SQOR` Degradation (`PMID:11509662`, `PMID:39733518`)**:
   - Kile et al. (2001) (`PMID:11509662`) generated germline `Asb1-/-` mice: external male genitalia, organ weights, and hematopoiesis were normal, whereas testes displayed diminished spermatogenesis with incomplete filling of seminiferous tubules. Thus MGI's annotation of `GO:0030539` (`male genitalia development`) overstates anatomical genital morphogenesis where the primary defect is `GO:0007283` (`spermatogenesis`).
   - Lv et al. (2025) (`PMID:39733518`) independently generated `Asb1-KO` mice, demonstrating step-10 spermatid enrichment, severe oligoasthenoteratozoospermia, testicular `SQOR` accumulation, depleted `H2S`, and sperm DNA oxidative damage rescued by `NaHS`, establishing `GO:0007286` (`spermatid development`) and `GO:0043161` (`proteasome-mediated ubiquitin-dependent protein catabolic process`).
2. **Pro-inflammatory `TAB2` Stabilization in Macrophages & Colitis (`PMID:33431678`)**:
   - Hou et al. (2021) (`PMID:33431678`) showed that `Asb1-/-` mice are protected from `Salmonella typhimurium`- or `LPS`-induced septic shock and `DSS`-induced colitis due to attenuated `TAB2` stability and reduced `NF-κB`/`MAPK` activation in bone-marrow-derived macrophages and intestinal tissue. Because stabilizing `TAB2` by inhibiting its K48-linked polyubiquitylation is the opposite of `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`), `core_functions[1]` uses `proposed_molecular_function: protein stabilization by ubiquitylation shielding activity` (`proposed_parent: GO:0098772`).
3. **Subcellular Localization & `projects/CYTOPLASM.md` Contrast**:
   - Unlike human `ASB1` (which carries direct/curated `GO:0005829` `cytosol` rows, rendering `GO:0005737` `TOO_GENERAL`), mouse `Asb1` carries only `GO:0005737` (`cytoplasm`, `ISO`) and mouse-specific subcellular resolution beyond `cytoplasm` is not yet established experimentally; per `projects/CYTOPLASM.md` rule 1, `GO:0005737` is kept as `KEEP_AS_NON_CORE` and `core_functions[].locations` is intentionally omitted.
4. **UniProt `CC:FUNCTION` Paralog Misattribution (`UniProtKB:Q9WV74`)**:
   - `Asb1-uniprot.txt` propagates `"Mediates Notch-induced ubiquitination and degradation of TCF3/E2A and JAK2 (By similarity)."` from `UniProtKB:Q9Y576`, which itself misattributed `Asb2` (`PMID:21119685`) to `ASB1`. Filed `WRONG_STATEMENT` `source_defects` on `file:mouse/Asb1/Asb1-uniprot.txt`.
