# FBXL7 re-review notes (2026-12)

Second look at `FBXL7-ai-review.yaml`, which had no `history/` record. The review was
treated as unverified and every row rechecked against the cited paper, the refreshed
UniProt record and `just phylo` output.

## Data refresh

`just fetch-gene human FBXL7 --force` added three GOA rows that the cached file predated:
a second IntAct `GO:0005515` row (TBC1D5, PMID:32296183) and two PAINT rows,
`GO:0019005` and `GO:0031146` (IBA, `GO_REF:0000033`, node `PTN002547163`). UniProt
Q9UJT9 is live (entry version 187, 04-NOV-2026) and dropped its `GO:0051301` cell-division
keyword line, which was never in the review.

## Phylogeny (`FBXL7-phylo.yaml`)

Both IBA rows come from the family-root node `PTN002547163`, a duplication before
Eukaryota with 1694 leaves. FBXL7 is itself one of the seeds:

> FBXL7 is itself a seed: its own experimental annotation is among the evidence for the node.

Per CLAUDE.md that is a marker of experimental grounding on the target, not circularity,
so both rows are ACCEPT. Nearest seed is mouse Fbxl7 (MGI:3052506) at 98% identity.

## Substantive changes

- **AURKA axis re-grounded on primary human work.** UniProt records the AURKA role only as
  "By similarity" (ECO:0000250 from mouse Q5BJ29), and the earlier review's G2/M and
  centrosome rows quoted that by-similarity text. PMID:22306998 (Coon et al., cached with
  full text) is the primary human study: ectopic FBXL7 polyubiquitinates and degrades
  Aurora A, arrests cells at G2/M, and YFP-FBXL7 colocalizes with Aurora A at the
  centrosome [source: PMID:22306998 "Interestingly, FBXL7 colocalizes with Aurora A throughout the cell cycle but only binds and ubiquitinates Aurora A during mitosis."]. Those rows now
  cite it. Caveat recorded in the reference review: the experiments use overexpressed
  FBXL7, not the endogenous protein.
- **Falcon leads resolved to PubMed.** The third core function previously rested on the
  Falcon report alone for c-SRC, SNAI1 and PFKFB4. The author-year/DOI leads were resolved
  and fetched: PMID:32839549 (c-SRC, EMT/metastasis), PMID:34249081 (Snail1 in pancreatic
  cancer), PMID:37179372 (EZH2/PFKFB4, correlative). No new GO terms were proposed from
  them. Note that SNAI1 is also the defining substrate of the paralog FBXL14.
- **Protein binding policy.** The four bare `GO:0005515` rows were KEEP_AS_NON_CORE, which
  `protein_binding_policy` does not sanction. Migrated: the two BIRC5/survivin rows
  (PMID:25778398, PMID:28218735) are MODIFY to `GO:1990756`, because the same papers show
  FBXL7 holds BIRC5 for SCF-mediated polyubiquitination; the two interactome rows (FCHO1,
  TBC1D5 from PMID:32296183) are REMOVE as uninformative.
- **Terms entailed by more specific ones** moved from KEEP_AS_NON_CORE to TOO_GENERAL:
  `GO:0000278` mitotic cell cycle (×2, entailed by `GO:0000086`), `GO:0016567` protein
  ubiquitination (×2, entailed by `GO:0000209`), `GO:0000151` ubiquitin ligase complex and
  `GO:0006511` ubiquitin-dependent protein catabolic process (entailed by `GO:0019005` and
  `GO:0031146`). This matches how the reviewed relative FBXL4 treats the same rows.
- **Cytosol locations dropped from core functions.** `GO:0005829` came only from generic
  Reactome CRL-pathway rows kept as non-core; the centrosome core function keeps its
  location.

## Unchanged and why

The SCF complex, SCF-dependent catabolism, polyubiquitination and apoptosis-regulation
rows were rechecked and left as they were: each traces to IDA/IMP evidence in
PMID:25778398 or PMID:28218735, and the FBXL18-FBXL7 axis (PMID:25654763, full text
cached) supports the proapoptotic framing. The fifteen Reactome `GO:0005829` TAS rows stay
KEEP_AS_NON_CORE - cytosol is not cytoplasm, so the eukaryote cytoplasm policy does not
apply, but they are generic CRL-pathway rows rather than FBXL7-specific evidence.

## Open

Whether the AURKA and BIRC5 substrate pools are the same FBXL7 population; whether
endogenous FBXL7 is centrosomal (all localization data are from tagged, overexpressed
protein).
