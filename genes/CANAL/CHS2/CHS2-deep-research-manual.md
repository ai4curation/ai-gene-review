# CHS2 Manual Deep Research

Automated Perplexity deep research was attempted for CHS2 on 2026-12-01, but
`deep-research-client` reported that only `claude_code` was available. This
manual note records the primary evidence used to review C. albicans CHS2.

## Primary C. albicans CHS2 evidence

- Gow et al. disrupted the C. albicans `CHS2` locus and showed that complete
  `chs2` null mutants were viable, formed morphologically normal germ tubes
  more slowly than the parent in serum medium, and had reduced chitin in
  germinating cells but not yeast-form cells. The cached record is
  abstract-only, so it was used for the claims reported directly in the
  abstract. [PMID:8016141]
- Munro et al. examined CHS expression and chitin synthesis during the yeast to
  hypha transition. Their abstract states that CHS2 and CHS3 transcript levels
  peaked after hyphal induction, that the `chs2` phenotype suggested CHS2 was
  the major in vitro activity and largely responsible for elevated microsomal
  chitin synthase activity in hyphal cells, and that CHS3 nevertheless made
  most chitin in both yeast and hyphae. The cached record is abstract-only.
  [PMID:9493376]
- Munro et al. identified and disrupted the related class I gene `CHS8`.
  `chs8` single mutants lost about 25% of measured chitin synthase activity,
  while `chs2 chs8` double mutants had less than 3% of the normal activity,
  showing that CHS2 and CHS8 account collectively for essentially all class I
  in vitro activity. The cached record is abstract-only. [PMID:14516767]
- Lenardon et al. used the full C. albicans chitin synthase mutant panel and
  shadow-cast TEM of chitin ghosts to assign the long microfibrils at bud scars
  and septa to CHS8 and the short rodlets through the wall to CHS3. Deleting
  CHS2 did not visibly change either chitin microfibril class. The same study
  showed that a heterozygous `CHS2/chs2` strain had about half the wild-type
  mixed-membrane activity, that Chs2-YFP was similarly functional in that
  background, and that Chs2-YFP localized to the septum in dividing yeast
  cells. [PMID:17971081]

## PAINT and topology evidence

- PANTHER PTHR22914 node `PTN001115588` asserts `GO:0004100` chitin synthase
  activity and `GO:0006031` chitin biosynthetic process across the broad chitin
  synthase family, with C. albicans CHS2 as a direct experimental seed.
- PANTHER PTHR22914 node `PTN001115700` asserts `GO:0005886` plasma membrane
  and `GO:0030428` cell septum across the fungal class I/II clade. C. albicans
  CHS2 is a direct seed for the cell-septum assertion at that node; the
  plasma-membrane assertion is propagated to CHS2 from other fungal class I/II
  chitin synthases.
- The UniProt record for CHS2 predicts six Phobius transmembrane helices in
  the C-terminal half of the 1009-amino-acid protein, consistent with the
  multipass topology expected for a processive plasma-membrane chitin synthase.
