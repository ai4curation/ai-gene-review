# vha-19 review notes

## 2026-10-28 initial review

- Fetched Q9TYW1 (VAS1_CAEEL); 7 GOA rows (2 IBA, 1 IEA, 3 IMP from PMID:22768351, 1 HDA
  from PMID:21070894).
- Deep research providers unavailable; manual survey in vha-19-deep-research-manual.md.
- Key paper PMID:22768351 read in full. All three IMP rows derive from RNAi phenotypes:
  - GO:0090314 positive regulation of protein targeting to membrane: RME-2::GFP fails to
    reach the oocyte plasma membrane and accumulates in perinuclear Golgi-like aggregates
    [source: PMID:22768351 "the majority of RME-2::GFP aggregated around the nucleus of vha-19(RNAi) oocytes and did not reach the plasma membrane"]. Direct assay of a cargo
    trafficking step; kept as non-core because the most parsimonious mechanism is a
    general V-ATPase/secretory-pathway pH requirement rather than a dedicated targeting role.
  - GO:0060282 positive regulation of oocyte development: based on fewer and endomitotic
    oocytes. The "regulation" framing over-interprets a pleiotropic requirement;
    marked over-annotated, not removed.
  - GO:0009992 intracellular water homeostasis: embryos swell/shrink abnormally; the
    authors attribute this to a defective eggshell. Kept as non-core.
- No worm experiment shows VHA-19 binding the V-ATPase; complex membership rests on
  family membership (Ac45/ATP6AP1, PTHR12471) and the PAINT IBA, with strong mammalian
  structural evidence for the ortholog [source: PMID:33065002 "ATP6AP1 as a structural hub for Vo complex assembly"].
- No NEW terms proposed: the remaining process data are RNAi necessity phenotypes
  (embryo development, larval development, eggshell formation) that fail the NEW bar.
- Kanaki 2019 (PMID:30445613): vha-19 RNAi phenocopies the N-glycosylation enzyme
  algn-7, consistent with an ATP6AP1-CDG-like Golgi glycosylation role.


## 2026-12-28 PANTHER PTHR12471 family-level audit (Batch 67)

- Verified all 7 GOA rows against refreshed `vha-19-goa.tsv` and generated `vha-19-phylo.yaml` (`PTN007576952` Unikonts root, `PTHR12471:SF7`).
- Sequence conservation in `PTHR12471-bioinformatics/RESULTS.md` confirms that Q9TYW1 (451 aa) retains the N-terminal signal peptide (`sp_kd15 = 2.02`), the metazoan luminal beta-prism disulfide pair (`Cys349`–`Cys399`, equivalent to human ATP6AP1 `Cys371`–`Cys418`), and the V0 c-ring transmembrane packing motif (`Met409`/`Gly410` in TM helix `410-428`, equivalent to human `Met428`/`Gly429`), while lacking a canonical eutherian `RVAR` furin motif at the human `Arg231`-aligned column (`Thr162`).
- Audited `vha-19-deep-research-wormbase.md`: upgraded the rotor/c'-replacement defect to `CONFIRMED` against cryo-EM (`PMID:33065002`) and added a second `OUTDATED_STATEMENT` `source_defects` item for `"conversely, orthologs of Ac45 are only found in animals;"` because Ac45 functionally complements yeast Voa1 (`PMID:27231034`) and `PTHR12471` spans Unikonts including *Dictyostelium discoideum* (`Q557I5`).
- Linked `file:worm/vha-19/vha-19-deep-research-manual.md` in `references` and `GO:0016020` `supported_by`, resolving the deep-research reference warning and promoting `status` from `DRAFT` to `COMPLETE`.
