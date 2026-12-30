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
  with the cell wall. The exact localization RESULTS sentences checked from the
  primary full text say that "No specific bands could be detected in a range of
  cell wall fractions, including nonconvalently attached proteins (whole-cell
  beta-mercaptoethanol- and SDS-treated cell wall extracts) and covalently
  attached proteins (mild alkali, HF-pyridine, and beta-1,3-glucanase
  extracts)" and that "In contrast, the secreted protein fraction contained a
  specific band at approximately 90 kDa."
- Boisrame et al. named Iff11 as the one C. albicans IFF-family protein not
  predicted to be C-terminally GPI modified. The PMID:21841123 abstract reports
  a family-wide V5-localization experiment, names Iff3/Iff9, Iff5, Iff6 and
  Iff8 as the complete-protein beta-1,6-glucan-linked positives, and says some
  IFF-family proteins were undetectable. The checked cell-surface result from
  the Boisrame et al. full text names Iff2/Hyr3, Iff3/Iff9, Iff5 and Iff6 as
  intact-cell immunofluorescence positives and treats Iff8 as embedded in
  glucan, but does not report a positive Iff11 surface-localization result.
  Together with the direct Bates et al. Iff11 secretion data, those results make
  the two CGD PMID:21841123 IFF11 rows probable family-batch
  over-propagations rather than row defects that can be confirmed from the
  abstract alone.
- A 2026-12-08 QuickGO reference query for CGD annotations to PMID:21841123 in
  C. albicans returned 21 rows: 11 fungal-type cell-wall IDA rows and 10
  cell-surface IDA rows assigned on 2014-06-25 across the HYR/IFF family,
  including both IFF11 rows.
- Extracellular space (`GO:0005615`) is not obsolete. The direct
  extracellular-region row is nevertheless kept because CGD uses
  `GO:0005576` for secreted *C. albicans* proteins, including Xog1, and a
  concentrated culture-medium fraction does not itself distinguish
  extracellular space from the broader extracellular region.
- The closest local fungal-type cell wall organization comparator is XOG1: like
  Iff11, Xog1 is secreted into the extracellular region, and CGD annotates it to
  `GO:0031505` by IMP from a mutant cell-wall phenotype. The IFF11 row is kept
  on the same loss-of-function basis, not because the secreted protein has been
  shown to be a mature wall structural constituent.
- Bates et al. assayed the iff11 null strain with API-ZYM, a BSA protease
  plate and a 4-methylumbelliferyl-beta-D-glucoside overlay, but did not detect
  a candidate enzyme activity that explained Iff11's wall-stress phenotype.
