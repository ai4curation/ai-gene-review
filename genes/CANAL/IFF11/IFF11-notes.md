# IFF11 curation notes

- Target: *Candida albicans* SC5314 UniProt Q5A7R7; gene `IFF11`;
  ordered locus `CAALFM_C300600WA`; synonyms `CaO19.12854` and
  `CaO19.5399`.
- `just fetch-gene CANAL IFF11` on 2026-12-08 seeded five current GOA rows:
  a CGD molecular-function ND placeholder, a direct extracellular-region row
  from PMID:17371861, direct fungal-cell-wall and cell-surface rows from
  PMID:21841123, and a UniProt/ARBA fungal-cell-wall row.
- UniProt has no `DR   PANTHER` line for Q5A7R7, so IFF11 has no PAINT IBA
  rows.
- The 2026-12-08 IFF11 literature check read the fetched Q5A7R7 UniProt and
  GOA records, the cached PMID:17371861 and PMID:21841123 abstracts, the Bates
  et al. PMC full text, the Boisrame et al. ASM/PMC full text, local merged
  reviews for IFF3, IFF5, IFF8 and IFF9, and web full-text hits for IFF11,
  Iff11, Q5A7R7, CaO19.12854, CaO19.5399 and CAALFM_C300600WA. Bates et al.
  identified Iff11 as a secreted, O-glycosylated HYR1/IFF-family protein
  required for normal resistance to cell-wall stress and full virulence, but no
  checked primary paper identified a ligand, catalytic activity or binding
  partner for the secreted Iff11 protein.
- In the Bates et al. full text, V5-tagged Iff11 was detected in the
  concentrated culture medium and not in the cell pellet or in
  beta-1,6-glucanase, beta-1,3-glucanase or NaOH wall-extractable fractions,
  leading the authors to conclude that Iff11 is secreted and not associated
  with the cell wall.
- Boisrame et al. named Iff11 as the one C. albicans IFF-family protein not
  predicted to be C-terminally GPI modified. Boisrame et al.'s full-length
  V5-tagged constructs represented Iff2/Hyr3, Iff3/Iff9, Iff5, Iff6 and Iff8,
  and their C-terminal Iff5 fusion constructs represented Iff1/Rbr3, Iff2/Hyr3,
  Iff4, Iff7/Hyr4 and Iff10/Flo9. No IFF11 full-length or C-terminal construct
  was listed.
- Bates et al. assayed the iff11 null strain with API-ZYM, a BSA protease
  plate and a 4-methylumbelliferyl-beta-D-glucoside overlay, but did not detect
  a candidate enzyme activity that explained Iff11's wall-stress phenotype.
