# CHS8 notes

## Evidence synthesis

- CHS8 was identified by Munro et al. as the fourth *Candida albicans* chitin
  synthase gene and as a class I enzyme closest to CHS2. A homozygous `chs8`
  null mutant retained wild-type growth, morphology, and chitin content, but it
  lost about 25% of in vitro chitin synthase activity and became
  Calcofluor-White hypersensitive; the `chs2 chs8` double mutant retained less
  than 3% of normal in vitro activity, showing that CHS8 is a bona fide minor
  class I chitin synthase despite being non-essential under routine growth
  conditions. [PMID:14516767]
- Lenardon et al. used shadow-cast TEM of chitin ghosts from an isogenic chs
  mutant panel to assign CHS8 the synthesis of long chitin microfibrils: the
  long microfibril network was absent from the bud scars and septal plates of
  `chs8` and `chs2 chs8` cells, while `chs3` mutants specifically lacked short
  lateral-wall rodlets. The same paper tagged one native allele and observed
  Chs8-YFP at the mother-bud neck in dividing yeast and at septa in hyphae.
  [PMID:17971081]
- PANTHER PTHR22914 places CHS8 under PTN001115588 for chitin synthase activity
  and chitin biosynthetic process and under the fungal class I/II PTN001115700
  node for plasma-membrane and septal localization; the PAINT rows are
  concordant with the C. albicans mutant and localization papers rather than
  standing alone.

## GO decisions

- `GO:0004100` and `GO:0006031` are core annotations: both the membrane-fraction
  activity assays and the loss of long microfibrils in `chs8` mutants support
  CHS8 as a chitin synthase involved in chitin biosynthesis.
- The InterPro2GO `GO:0016758` row is correct in direction but too broad for a
  protein with direct and domain evidence for `GO:0004100`; the row is modified
  to chitin synthase activity.
- The PAINT and UniProt plasma-membrane rows are retained. CHS8 has six
  Phobius-predicted transmembrane helices, belongs to a chitin-synthase clade
  whose product must be extruded across the plasma membrane, and the
  experimentally observed bud-neck and septal pools fit that active site.
- The septal location is core. The existing IDA row captures the hyphal septum
  signal in Lenardon et al.; a new `GO:0005935` row records the direct
  mother-bud-neck localization in yeast cells.

## Deep-research provenance

`just deep-research CANAL CHS8 --provider perplexity` was attempted, but the
runtime reported that the `perplexity` provider was unavailable and only
`claude_code` was configured. This manual file summarizes the cached primary
literature and the existing PTHR22914 family review.
