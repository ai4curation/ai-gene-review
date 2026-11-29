# CCN2 review notes

## Scope

CCN2 is the next Batch E matricellular target after the DCN and TGFB1 reviews.
This review keeps the PR restricted to the new `genes/human/CCN2` files plus its
history record; publication and Reactome caches were used locally only.

## Evidence decisions

- `GO:0005178` integrin binding is retained for both the PAINT and Ensembl
  Compara rows. The most direct row for the CCN2 ortholog is the Fisp12/mouse
  CTGF platelet alpha(IIb)beta(3) solid-phase assay in PMID:10446209; human CCN2
  binding to fibronectin and alpha5beta1-dependent chondrocyte adhesion in
  PMID:16457822 supports the same extracellular adhesion biology but was not
  over-interpreted as a direct integrin-binding assay.
- The FN1 protein-binding row from PMID:16457822 is modified to `GO:0001968`
  fibronectin binding. The ESR1 and ESR2 rows from PMID:21629692 are modified to
  `GO:0016922` nuclear receptor binding because the paper reports CCN2
  interaction with the ER DNA-binding domain. The TSKU row from PMID:30232710 is
  removed under the generic protein-binding policy because no Tsukushi-specific
  binding term exists.
- The PMID:9927660 fibulin-1C row is a source-record defect: the paper's title
  and abstract are about NOVH/CCN3 binding fibulin 1C, not CCN2.
- The PMID:23825719 `GO:0140149` IDA row cites a CCN1/Cyr61 review. The paper
  contains only CCN2 family background, so the narrow interstitial-matrix
  component row was marked over-annotated and paired with a probable
  wrong-reference source defect.
- PMID:20008146 is abstract-only in the local cache even though the open full
  text is available elsewhere. Per issue #2055, the ERK/JNK/stress-fiber rows
  were not quoted from unseen Results text and were left undecided where the
  abstract alone does not show the positive-regulation or stress-fiber endpoint.
- The old PMID:10809757 TAS rows are also abstract-only. The extracellular
  matrix row is correct from other CCN2 evidence, but the plasma membrane,
  epidermis development, and response to wounding rows were not treated as
  verified by that abstract.
