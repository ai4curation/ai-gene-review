# CHP1 review notes

## 2026-12-01 family review

CHP1 was reviewed with CHP2 as the human PTHR46002 family. The direct human literature supports three
substantive molecular roles:

- SLC9/NHE accessory activation at the plasma membrane. `PMID:11350981` reports that CHP co-localizes and
  co-immunoprecipitates with NHE1, NHE2 and NHE3, and that CHP-binding-defective exchanger mutants or
  competitive CHP depletion caused a dramatic loss of Na+/H+ exchange activity. `PMID:15035633` directly
  characterized the CHP1/SLC9A1/NHE1 EF-hand complex. `PMID:35613257` resolved the human NHE3-CHP1
  structure and tested CHP1-dependent NHE3 stabilization, trafficking and activity.
- Calcineurin/NFAT inhibition. `PMID:10593895` reports that recombinant CHP inhibited purified calcineurin
  activity in a reconstituted assay.
- GPAT4 activation at the ER. `PMID:30846317` reports that CHP1 binds and activates GPAT4, which catalyzes
  the initial rate-limiting step in glycerolipid synthesis.

## Ortholog-transfer rows

The rat and chicken UniProt flatfiles were retained under `CHP1-bioinformatics/` because legacy UniProt ISS
rows use those records as the immediate GO_REF:0000024 sources. The rat record exposes CC FUNCTION and
SUBCELLULAR LOCATION text for the microtubule/early secretory annotations, but not all specific child rows
can be verified from the flatfile text alone. Those unsupported specific rows were left `UNDECIDED`.

## UBF1/ribosomal RNA transcription

The human CHP1 UniProt record cites PubMed:20720019 and summarizes a nuclear function in which CHP1 represses
nucleolar UBF1 transcriptional activity and associates with the rDNA promoter. The PMID was not cached during
this PR, so no new GO:0016479 row was proposed from it; the claim is confined to `suggested_questions` for
follow-up rather than stated as a settled function in the top-level description.

No provider deep-research artifact was present for this review; the notes above capture the evidence checked
while repairing the AI review.
