# HYR4 notes

## 2026-12-08 review

- Target: *Candida albicans* SC5314 UniProt Q5A849; gene `HYR4`;
  synonyms `HYR8` and `IFF7`; ordered locus `CAALFM_CR00760CA`;
  ORFNames `CaO19.10789` and `CaO19.3279`.
- `just fetch-gene CANAL HYR4` on 2026-12-08 seeded seven current GOA
  rows: CGD molecular-function and biological-process ND placeholders,
  direct and electronic fungal-cell-wall rows, direct and electronic
  cell-surface rows, and a UniProtKB-SubCell membrane IEA.
- UniProt has no `DR   PANTHER` line for Q5A849, so HYR4 has no PAINT
  IBA rows.
- A PubMed title/abstract search for `(Candida albicans[Title/Abstract])
  AND (HYR4[Title/Abstract] OR Hyr4[Title/Abstract] OR
  IFF7[Title/Abstract] OR Iff7[Title/Abstract])` on 2026-12-08 returned
  PMID:21841123, PMID:31546294 and PMID:35311622. The fetched GOA seed,
  the Q5A849 UniProt record, Boisrame et al., Tao et al., the abstract of
  the DDR48 wall-proteomics paper and the local merged IFF8 review
  identify a likely mature Hyr4 wall location and a HYR4 mutant
  mutanocyclin-response phenotype, but they do not identify a direct
  Hyr4 ligand, catalytic activity or binding partner.
- Boisrame et al. could not detect V5-tagged full-length Hyr4/Iff7 by
  their fractionation or immunofluorescence workflows. They therefore
  assayed an Iff5 chimera carrying the final 66 amino acids of Hyr4/Iff7,
  and that chimera partitioned mainly into the beta-1,6-glucanase wall
  fraction. In the conclusion, they caution that the exact linkages of
  Iff1/Rbr3, Iff4 and Iff7/Hyr4 are difficult to extrapolate from
  chimeras that contain only the C-terminal localization signal.
- Tao et al. are the only current process evidence for HYR4. They
  screened C. albicans cell-wall mutants and found that deletion of
  HYR4, SPR1 or IFF8 allowed obvious filamentous growth in the presence
  of mutanocyclin, supporting Hyr4 as a contributor to
  mutanocyclin-dependent repression of filamentous growth.
- The Tao et al. paper predates CGD's 2026 biological-process ND row, but
  the HYR4 GOA seed contains no CGD annotation from PMID:35311622, so
  this appears to be an uncurated same-species mutant phenotype rather
  than an intentional CGD decision to leave HYR4 process-dark.
