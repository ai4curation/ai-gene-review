# CD274 (PD-L1) review notes

Decisions worth a second look.

## References that do not support their rows

- `GO:0035666` TRIF-dependent toll-like receptor signaling pathway, IDA, **PMID:36232715** (UniProt).
  **Removed.** The paper's full text is cached and was read: it concludes that PAUF-TLR4 signalling runs
  through MyD88 "without the involvement of the TLR4/TRIF pathway", and CD274 appears only as an output
  (TLR4 knockout lowered its expression; PAUF did not change surface CD274). A `WRONG_TERM` /
  `DELETE_ROW` defect is filed at `PROBABLE`.
- `GO:0046006` and `GO:0070232`, IMP, **PMID:25310899** (UniProt). **Left UNDECIDED.** That paper's own
  conclusion is "no evidence for the involvement of PD-L1 in our system"; an IMP asserts the opposite. One
  `WRONG_REFERENCE` `CHECK` query covers both rows. Only the abstract is cached, hence UNDECIDED rather
  than REMOVE. Note the resulting split on `GO:0046006`: the PMID:24187568 row is MODIFYed to
  `GO:0046007`, this one is UNDECIDED — different papers showing different things, as the reasons say.
- `GO:0034097` response to cytokine, IDA, **PMID:17489864** (AgBase). **Left UNDECIDED** with a
  `WRONG_GENE_PRODUCT` `CHECK` query: the abstract states the cloned and assayed molecule is *porcine*
  PD-L1 (GenBank AY837780) tested on human T cells, and describes no cytokine-response experiment.
- `GO:1905399` regulation of activated CD4+ αβ T cell apoptotic process, IDA, **PMID:24187568**.
  **MARK_AS_OVER_ANNOTATED.** The cached full text reports a significant drop in early apoptotic *CD8* T
  cells after PD-L1 blocking and explicitly no significant difference for CD4 T cells; the CD8 row
  (`GO:1905404`) carries the positive finding and is accepted.

## Secretory-pathway and cytosol rows

The 17 Reactome ER membrane rows, 4 Golgi membrane rows and 7 cytosol rows are all marked as
over-annotations. The repository's Reactome cache gives event summaries only, with no compartment data, and several of the cited
entries are not cached, so they were judged on the biology: CD274 is a single-pass
type I membrane protein, so ER and Golgi membranes are transit (the organelle policy marks an ER row of
that kind as over-annotation absent direct evidence of residence), and only its short tail faces the
cytosol. The 7 Reactome plasma membrane rows from the same source are accepted.

## Opposite-sign cytokine and proliferation rows

`GO:0032733` (positive regulation of IL-10 production) and `GO:0042102` (positive regulation of T cell
proliferation) come from the original B7-H1 paper (PMID:10581077), whose costimulatory receptor was never
identified; `GO:0032693`, `GO:0032689` and the negative proliferation rows come from PD-L1 blockade
studies. Both directions are kept as non-core with the conflict stated in each reason, rather than
asserting either is false.

## Nuclear rows

`GO:0003713`, `GO:0005634`, `GO:0005654` and `GO:0016607` are all KEEP_AS_NON_CORE. The hypoxia/pSTAT3
nuclear translocation and GSDMC coactivation rest on one primary study (PMID:32929201); the nucleoplasm and
nuclear speck rows rest on Human Protein Atlas antibody staining alone, and the speckle pattern in
particular is not what the functional study describes.

## Deliberate call on GO:0048018

Receptor ligand activity is **accepted** for CD274, unlike for ITPRIPL1 in the same batch, where it was
MODIFYed to `GO:0030547` signaling receptor inhibitor activity. The difference is stated in both reviews:
CD274 switches PD-1 signalling on (the receptor's own output is inhibitory), whereas ITPRIPL1 blocks CD3ε
from recruiting ZAP70.
