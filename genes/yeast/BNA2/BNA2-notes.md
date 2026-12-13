# BNA2 (YJR078W, P47125) notes

## Identity
- Heme indoleamine 2,3-dioxygenase family; first step of the kynurenine pathway (L-Trp -> N-formyl-L-kynurenine). S. cerevisiae has a single IDO and no TDO [PMID:21170645 "In fungi, the IDO homologue is thought to be expressed constitutively and supply NAD(+), as TDO is absent from their genomes."; "The yeast, Saccharomyces cerevisiae has only one IDO gene"].
- UniProt lists both RHEA:24536 (L-Trp) and RHEA:14189 (D-Trp) reactions.

## Ontology note (important for module)
- In current GO, GO:0033754 "indoleamine 2,3-dioxygenase activity" is defined on D-tryptophan (RHEA:14189), while GO:0004833 "L-tryptophan 2,3-dioxygenase activity" is the L-Trp reaction (RHEA:24536, EC 1.13.11.11). The physiological NAD-pathway reaction for Bna2 is the L-Trp one, so GO:0004833 is chosen as core MF despite the IDO protein family name. YeastPathways gives the L-Trp reaction (EC 1.13.11.11, 1.13.11.52) but maps it to GO:0033754.
- GO:0034354 obsolete; replaced_by GO:0034628.

## Pathway evidence
- Kynurenine pathway genes required for de novo NAD [PMID:12062417].
- Cytoplasm in the localization survey [PMID:11914276].


## 2026-12-13 Single-organism IBA distance review (Batch K)

- Promoted `BNA2-ai-review.yaml` (`UniProtKB:P47125`, `PTHR28657:SF5`) from `DRAFT` to `COMPLETE`, generated `BNA2-phylo.yaml` (`PANTHER 19.0`), and added `propagation_review` and tree summaries across all four GOA `IBA` rows (`GO:0005737`, `GO:0006569`, `GO:0033754`, `GO:0034354`).
- Updated both `GO:0005737` (`cytoplasm`) rows (`HDA` `PMID:11914276` and `R2` Tier 5 `IBA` at Opisthokonts `PTN002009580` from mouse `Ido1`/`Ido2`) from `ACCEPT` to `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`), since `GO:0005829` (`cytosol`) is already accepted on four YeastPathways `RCA` rows and in `core_functions` (`cytoplasm_policy`).
- Recorded structured `SGD` `WRONG_TERM` (`requested_change: CHECK`, `cause: LABEL_WITHOUT_DEFINITION`) `source_defects` and restored `Reaction=L-tryptophan + O2 = N-formyl-L-kynurenine;` quotes on the four YeastPathways `RCA` rows on `GO:0033754` (`indoleamine 2,3-dioxygenase activity`), while keeping the gene-level `action` as `KEEP_AS_NON_CORE` across all `GO:0033754` rows (avoiding `inconsistent_review_actions` in `validator.py:884` and stale `consistency_exception` warnings in `action_consistency.py:801`) and citing `CC:BIOPHYSICOCHEMICAL PROPERTIES` (`KM = 9.2 mM` for `D-Trp` vs `412 uM` for `L-Trp`) directly from `BNA2-uniprot.txt`.
