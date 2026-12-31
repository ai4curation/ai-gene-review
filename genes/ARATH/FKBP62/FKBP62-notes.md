# FKBP62 (ROF1) review notes

## Session 1 (2026-10-26)

- Fetched with `just fetch-gene ARATH FKBP62`; UniProt Q38931 confirmed (FKB62_ARATH, At3g25230).
- No deep-research API keys; manual literature synthesis in FKBP62-deep-research-manual.md.
- Additional PMIDs cached: 17080288 (ROF1/ROF2 bind HSP90), 32967551 (NBR1 autophagy of ROF1),
  38250364 (rof proteomics), 22268595 (ROF2 pH homeostasis).

### Key reasoning
- Core: TPR-domain HSP90 co-chaperone [source: PMID:19366428 "ROF1 binds heat shock proteins HSP90.1 via its tetratricopeptide repeat domain"] sustaining HsfA2-dependent sHSP expression during long-term
  acquired thermotolerance; FKBD1 is the canonical PPIase domain [PMID:23133621].
- PPIase activity is by similarity only (no direct assay found); IBA placement in the FKBP4/5 clade is
  sound, accept.
- protein binding IPI rows: HSP90.1 row -> MODIFY to Hsp90 protein binding (GO:0051879).
  FKBP65 heterodimer and AGO1 copurification rows kept as non-core.
- cytoplasm rows -> MODIFY to cytosol (HDA support from two cytosol fractionation proteomics papers).
- response to heat -> MODIFY to cellular heat acclimation (GO:0070370 is_a heat acclimation, is_a
  cellular response to heat), which the gene already carries by IMP.
- Seed germination phenotype is only seen under salt/osmotic stress
  [source: PMID:23133621 "no difference was recorded on the germination rate of plants grown on media without NaCl"]
  -> non-core.
- PI(3)P / PI(3,5)P2 binding only by lipid overlay; physiological relevance unproven -> non-core.
- No NEW terms proposed. Considered "protein import into nucleus" style terms for heat-induced
  relocalization but ROF1 is cargo, not machinery; not proposed.

## PANTHER 19.0 IBA propagation audit (2026-12-23)

- Generated `FKBP62-phylo.yaml` (`PTHR10516`, `FKBP62` leaf `PTN000054563` in `PTHR10516:SF459`, 25 steps, 7 duplications, and 1 horizontal-transfer node `PTN008306997` below family root `PTN002471265`; path length 2.417).
- `GO:0003755` (`peptidyl-prolyl cis-trans isomerase activity`, `ACCEPT`, `NO_FAILURE_CORE`): 11/11 seeds resolved inside `PTN008306997` (`target_in_seed_clade: true`), including multidomain FKBP4/FKBP5 (`Q02790`, `Q13451`, 56–58% identity over 107 FKBD1 columns) and nearest SAR/HA FKBP-TPR `UniProtKB:Q8I4V8` (46% identity over 111 columns).
- `GO:0006457` (`protein folding`, `ACCEPT`, `NO_FAILURE_CORE`): 4/4 seeds resolved inside `PTN008306997` (`target_in_seed_clade: true`), including `Q02790`, `Q13451`, `Q8I4V8`, and `SGD:S000005079`.
