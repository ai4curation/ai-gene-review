# ASCL2 review notes

ASCL2 is the human Achaete-scute homolog 2 bHLH transcription factor in
PANTHER family PTHR13935, subfamily SF62. PTHR13935 has two reviewed human
Swiss-Prot members: ASCL1, already reviewed, and ASCL2.

Automated deep research was attempted with the configured providers, but the
local runner only exposed `claude_code`, so no provider file was produced. The
manual review below used the cached UniProt and GOA records, the PANTHER/PAINT
data, the generated PANTHER phylogeny slice, and the primary ASCL2 papers that
support the existing experimental rows.

## Literature checked

- PMID:14561729 is an abstract-only cache. Koide et al. used BeWo human
  placental cells to show that an E-box cluster in the PACE4 promoter is a
  negative regulatory element, that human Hash-2/ASCL2 binds the cluster by gel
  mobility-shift assay, and that Hash-2 overexpression markedly decreases PACE4
  expression. The same abstract also reports that low oxygen decreases Hash-2
  and increases PACE4 in BeWo cells; that supports oxygen-dependent regulation
  of ASCL2 abundance, not ASCL2 itself acting in the response to hypoxia. Its
  final rat-placenta sentence places rat Mash-2 RNA in the spongiotrophoblast
  layer, supporting a reference/term query for the human UniProt
  spongiotrophoblast-layer row.
- PMID:12917334 is an abstract-only cache. Jiang and Mendelson report that
  Mash-2/ASCL2 overexpression prevents syncytiotrophoblast differentiation and
  CYP19 expression in human trophoblasts, but the abstract says Mash-2 did not
  appear to bind the three CYP19 E boxes and instead implicates USF1/USF2 as
  mediators of the Mash-2/hypoxia effect on CYP19 expression. This supports the
  cytoplasmic ASCL2 localization row and trophoblast-context biology, not a
  direct CYP19 E-box binding annotation.
- PMID:11440538 is an abstract-only cache. Westerman et al. found that both
  ASCL2/HASH2 and HASAP eGFP fusion proteins expressed from their endogenous
  translation initiation sites are transported to the nucleus; HASH2 is
  distributed throughout the nucleus.
- PMID:9175731 and PMID:12099555 are abstract-only caches documenting cloning,
  mapping and expression of human ASCL2 in extravillous/intermediate
  trophoblasts and placenta.
- PMID:24463518 is full text. Liu et al. report that ASCL2 is expressed in
  human tonsil CXCR5hi PD1hi T follicular helper cells and use mouse CD4+ T-cell
  overexpression, deletion and ChIP assays to place Ascl2 upstream of Cxcr5,
  Cxcr4, Ccr7, Selplg and Tfh-cell migration/differentiation. The Th2 readout is
  mixed because Ascl2 increases Il4 while repressing Gata3, Il5 and Il13, but
  the authors and UniProt synthesize it as a suppressor of Th1-, Th2- and
  Th17-related differentiation and expression.
- PMID:28473536 is full text. Yin et al. report the large-scale methyl-HT-SELEX
  experiment behind the ARUK-UCL GO:1990837 IDA row; the cached article body
  documents the assay and result set but does not include the supplementary row
  naming ASCL2. The ASCL2-specific sequence-specific DNA-binding decision is
  instead anchored to the Koide et al. E-box gel-shift result.

## PAINT and paralogs

The PANTHER slice places ASCL2 in SF62 and ASCL1 in SF66; their Eutherian
subfamily roots are separate sister clades below the PTN002303446 duplication
node. The Eukaryota-root molecular-function PAINT calls for RNA polymerase II
DNA-binding transcription factor activity are broad but biologically sound for
the bHLH transcription-factor family. The PTN000358348 Bilateria process calls
are mixed:

- Positive regulation of transcription by RNA polymerase II is consistent with
  both ASCL1 and ASCL2. Mouse Ascl2 is a PAINT seed at this node.
- Regulation of neurogenesis is plausible but peripheral for the ASCL2 branch,
  and rat Ascl2 is itself one of the PAINT seeds, so this review keeps the row
  as non-core rather than requesting a prune.
- Neuron differentiation and sensory organ development are ASCL1/proneural
  outputs. The reviewed human ASCL2 member is a trophoblast/T follicular helper
  bHLH factor; the rat Ascl2 GO:0050767 seed and human neural expression data
  leave regulation of neurogenesis plausible. The human UniProt record reports
  fetal ASCL2 expression in retina, developing skin, brain and spinal-cord
  neuronal cells, but that expression alone does not establish direct
  sensory-organ-development or neuron-differentiation output. Those two rows are
  marked over-propagated for ASCL2, and the family review requests an ADD_IRD at
  the Eutherian ASCL2 node PTN000358356.

No human ASCL2 production GO-CAM appears in `gocams/index.tsv`, and the family
does not form a multi-protein module that merits a reusable module review.
