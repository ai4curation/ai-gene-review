# ahcY review notes

2026-11-07: Reviewed all 6 seeded annotations, preserving their payloads/order and adding no rows. Read full17603473 and the source-scoped literature consultation. Direct SAH and SIH hydrolysis are both supported. A proposed SIH-specific molecular-function term is linked to the core; no extra annotation row was created. Cytosol and cycle participation remain explicitly inferred; native MtaD-linked flux remains unresolved.

Actual configured Falcon research attempt failed with HTTP403 authentication failure; no provider report was fabricated. Manual primary-source review supplied the evidence. PAINT-loss command completed and found no applicable loss; source-node reasoning uses phylogeny, not donor counts. Fresh QuickGO definitions/queries and exact logs are archived under the thema consultation. Raw UniProt, GOA, publication caches and seed receipts remain immutable.

## PR6196 evidence follow-up, 2026-11-07

- Repair malformed PMID references in authored prose; source payloads, quotations and fetched titles remain unchanged.

Source adjudication and additive receipt: analysis/module_audits/bacterial_methionine_cycle/review-followup/. Original rows, qualifiers and prior audit artifacts are preserved.


## PR 6196 review 5812380406 follow-up (2026-11-07)

Extended the primary quotation through the explicit approximately equal SIH/SAH clause, including both core functions. No activity or process judgment changed.

Original ordered annotation payloads, qualifiers, evidence codes and historical NEW lifecycle are preserved. No sources refreshed; only lightweight preservation/quotation checks were run under disk constraints. Root will coordinate focused schema/reference/history checks and rendering.


## 2026-12-13 — High-Phylogenetic-Distance IBA Audit (Batch N)

- Generated `ahcY-phylo.yaml` (`PTHR23420`, LUCA root `PTN000602759`, 255 leaves across 12 subfamilies).
- `ahcY` (`O51933`, `TM_0172`, `PTN000602912`, `PTHR23420:SF0`) lies 2 steps below `PTN000602759` via `Eubacteria` node `PTN000602910` across 0 duplications (path length 0.715), outside the metazoan `AHCYL` `IKR` loss subtree (`PTN001158976`).
- Added `propagation_review` (`NO_FAILURE_CORE`) across all 3 `IBA` rows (`GO:0004013` `adenosylhomocysteinase activity`, `GO:0005829` `cytosol`, and `GO:0033353` `L-methionine cycle`), noting 1-to-1 bacterial ortholog *M. tuberculosis* Rv3248c (`UniProtKB:P9WGV3`, 39.8% identity over 402/404 residues) and canonical eukaryotic SAHH seeds (`SGD:S000000845`, `FB:FBgn0014455`, `MGI:MGI:87968`, `UniProtKB:P23526`, 39.6–42.3% identity) on `PTN000602910`, alongside `UNRESOLVED` status on `FB:FBgn0035371` (*Drosophila* `AhcyL1`, ortholog across 1 later duplication in `PTHR23420:SF0` on sister branch `PTN000602760` below the `PTN001158976` `GO:0004013` `IKR` node, consistent with `PTHR23420-review.yaml` family-wide `UNRESOLVED` assessment of `PTN000602759` `GO:0033353` while direct SAH hydrolysis in `PMID:17603473` supports the recycling step for `TM_0172`); backfilled `CC:SUBCELLULAR LOCATION` `record_section` on `ahcY-uniprot.txt` quotes.
