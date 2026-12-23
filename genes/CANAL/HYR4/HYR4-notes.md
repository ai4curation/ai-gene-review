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
- A PubMed search for `(Candida albicans) AND (HYR4 OR Hyr4 OR HYR8 OR
  IFF7 OR Iff7 OR "CaO19.10789" OR "CaO19.3279" OR "CR00760CA" OR
  "CAL0000179460" OR "Q5A849")` on 2026-12-09 returned PMID:21841123,
  PMID:31546294 and PMID:35311622. The extra Q5A849 UniProt reference set
  papers, PMID:12734798, PMID:16950924 and PMID:17371861, and Tao et
  al.'s refs 42/43, PMID:17189485 and PMID:21841123, were also checked.
  Together, these papers, the fetched GOA seed, the Q5A849 UniProt record
  and HYR4's HYR1/IFF-family signatures identify a likely mature Hyr4 wall
  location and a HYR4 mutant mutanocyclin-response phenotype, but they do
  not identify a direct Hyr4 ligand, catalytic activity or binding partner.
- Boisrame et al.'s abstract reports complete-protein linkage data for
  Iff3/Iff9, Iff5, Iff6 and Iff8, and reports Hyr4/Iff7 only in the
  C-terminal-Iff5 fusion list. The cached abstract therefore supports a
  beta-1,6-glucan wall signal in the C terminus of Hyr4/Iff7 but not a
  direct full-length Hyr4 linkage or cell-surface exposure assay. UniProt's
  full-text curation of the same PMID likewise records cell wall only, not
  cell surface.
- The Boisrame et al. Results section reports: "The four V5-fused
  Iff2/Hyr3, Iff3 (or Iff9), Iff5, and Iff6 proteins were detected on the
  cell surface by direct addition of an anti-V5–Cy3–coupled antibody
  without any cell permeabilization (Fig. 4A)." The next sentence says that
  only Iff8 showed a weak peripheral signal and suggests that Iff8's V5
  epitope was not accessible to the antibody from the surface; Hyr4/Iff7
  was absent from this positive cell-surface list.
- The DDR48 mutant wall-proteomics abstract identifies Hyr4 among
  wild-type C. albicans wall-proteome proteins; that is independent
  support for a wall compartment but not functional evidence about HYR4.
- Tao et al.'s full-text bibliography for PMC8942415 in Europe PMC resolves
  refs 42/43 behind the HYR4/IFF8 family statement to the Richard and Plaine
  GPI-anchored-protein review and the Boisrame HYR1/IFF localization paper,
  not a HYR4 wall-integrity, adhesion or biofilm mutant assay.
- Tao et al. are the only current process evidence for HYR4. They
  screened C. albicans cell-wall mutants and found that deletion of
  HYR4, SPR1 or IFF8 allowed obvious filamentous growth in the presence
  of mutanocyclin, supporting Hyr4 as a contributor to
  mutanocyclin-dependent repression of filamentous growth. The paper also
  detected mutanocyclin in the cytoplasm and found increased expression of
  HYR4, SPR1 and IFF8 in efg1/efg1 cells, so an uptake/permeability effect
  or downstream Efg1-regulated wall-effector role remains more plausible
  than Hyr4 acting as an upstream mutanocyclin sensor.
- The Tao et al. paper predates CGD's 2026 biological-process ND row, but a
  QuickGO query by reference for PMID:35311622 returned no CGD/GO annotations
  for the co-screened HYR4, SPR1 or IFF8 mutants, so this appears to be an
  uncurated same-species mutant phenotype rather than an intentional CGD
  decision to leave HYR4 process-dark.
