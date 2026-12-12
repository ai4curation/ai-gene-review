# TEC1 manual curation notes

TEC1 is Q5ANJ4 / TEC1_CANAL, a reviewed Swiss-Prot TEA/ATTS-family
transcription factor. The GOA snapshot contained 42 rows covering nuclear
localization, chromatin association, DNA-binding transcription-factor activity,
biofilm formation, filamentous growth, a host-development NOT row, a white-cell
mating phenotype, and two heterologous adhesion rows.

## Row-review decisions

- The direct molecular-function evidence comes from two ChIP studies. Sahni et
  al. tagged TEC1 with GFP/myc and recovered WPRE-containing pheromone-response
  promoters by anti-myc ChIP in white cells. Nobile et al. used a custom Tec1
  antibody for whole-genome ChIP-chip in biofilm-grown cells and called 76
  Tec1-bound intergenic regions. The Sahni and Nobile/Mitchell `GO:0003700`
  rows with local activator evidence are refined to `GO:0001228`, the InterPro
  `GO:0003700` and PAINT Pol II transcription-factor rows are kept at their
  unsigned terms, and the broad `GO:0043565` row is refined to `GO:0000978`.
  The InterPro/local `GO:0003700` split intentionally leaves a standing
  `inconsistent_review_actions` warning because the generic TEA/ATTS signature
  supports DNA-binding transcription factor activity without the activator sign
  that the local IDA and IMP rows establish.
  The PAINT/local split on `GO:0006357` follows the same rule: PAINT transfers
  the unsigned Pol II transcription-regulation process, while local mutant
  expression evidence supports `GO:0045944`.
- The `GO:0001216` row from Wakade et al. is refined to the Pol II-specific
  activator term and supported with Wakade's in vivo target-expression analysis
  plus the Nobile biofilm ChIP-chip/direct-target analysis. Wakade et al.'s
  Figure 6 connects Tec1 to expression of filamentation-associated transcription
  factors and hypha-specific genes, so the CGD reference is retained.
- The PAINT `GO:0005667` transcription-regulator-complex row is marked
  over-annotated. The direct Candida papers identify Tec1 DNA binding and
  Tec1-dependent transcription, not a named stable Tec1-containing complex.
- The inanimate-substrate biofilm rows are either kept on `GO:0044011` as
  evidence for the positive-regulation core process or modified from
  `GO:1900231` to `GO:1900233`. Nobile and Mitchell placed BCR1 downstream of
  Tec1, Nobile et al. 2006 partially rescued a tec1/tec1 silicone biofilm
  defect with TEF1-BCR1, Sahni et al. showed a TEC1-dependent white-cell
  plastic biofilm response, Nobile et al. 2012 identified tec1/tec1 in a
  six-regulator biofilm screen, and Lin et al. independently reconstructed tec1
  mutants and found defects in conventional and pheromone-stimulated abiotic
  biofilms.
- The serum and in vivo hyphal rows are kept as non-core. TEC1 has a real role
  in specific hyphal-growth contexts, but Wakade et al. classify Tec1 as an
  auxiliary in vivo filament-initiation regulator, and the 2012 biofilm paper
  specifically notes that the tec1/tec1 biofilm defect is not caused by a
  general inability to form hyphae.
- The CGD `GO:0007617` glucose-depletion mating row is recorded as a wrong-term
  lateral/sign correction to negative regulation of conjugation with cellular
  fusion because Huang et al. found TEC1 deletion promotes white-cell mating and
  ectopic Tec1 expression represses it.
- The PMID:15039365 NOT row for `GO:0044114` is removed. Staib et al. support
  only Tec1-independent SAP5 promoter activation in two animal models; later
  mouse-ear imaging directly contradicts a broad claim that host development is
  Tec1-independent.
- The PMID:16321041 adhesion and host-adhesion rows are marked
  over-annotated. Li and Palecek expressed C. albicans genes in an
  adhesion-deficient S. cerevisiae flo8 strain and found that TEC1 induced
  endogenous S. cerevisiae adhesins, which is evidence for transcriptional
  regulatory capacity in a surrogate host but not native C. albicans adhesion
  to host tissue.

## Abstract-only or indirect references

- PMID:12581351 is abstract-only in the cache. The abstract describes a
  S. cerevisiae FLO11::lacZ screen for C. albicans morphogenesis regulators but
  does not expose the CaTEC1 table cell. I kept the broad filamentous-growth
  rows because the claim is strongly supported by the TEC1 deletion,
  overexpression, and in vivo imaging papers, and the Rottmann row is
  biologically consistent with those direct assays.
- PMID:20041210 is full text in the cache, but the extracted text does not
  expose the supplemental Dataset S2 cell for TEC1. I kept the row with support
  from the Results paragraph that names TEC1 as a known positive morphology
  regulator with high specificity in the Homann transcription-regulator
  knockout screen.
- PMID:22276126 focuses on Gat2 for most of the paper, but it is not a
  wrong-gene citation for TEC1: Figure S1 directly tested the TEC1
  overexpression strain from the transcription-factor overexpression library
  and found that TEC1 overexpression promoted filamentous growth at 30 degrees C.

## Next useful curation

- Consider host-biofilm child terms only after a host-surface assay directly
  distinguishes TEC1 from the broader six-regulator catheter and denture
  biofilm screens.
- Curation of the Biofilm FungiDB batch should keep this review consistent with
  BCR1, EFG1, NDT80, BRG1, and ROB1 on inanimate-substrate biofilm terms and
  with CPH1 on the pheromone-stimulated white-cell mating and biofilm branch.
