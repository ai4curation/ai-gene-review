# CUL4A review notes

171 rows, the largest gene in this batch. The organising judgement is that CUL4A is a **shared scaffold**:
DDB1 at one end, RBX1 at the other, and one of ~30 interchangeable DCAF substrate receptors in between. Any
process credited to "CRL4" belongs to a particular DCAF-defined complex, not to the scaffold, so the
substrate-specific process rows are kept as non-core with that stated, while the scaffold, complex,
ubiquitination and catabolism rows are core.

## Source defects filed (5, all WRONG_REFERENCE)

**PMID:11027288 — three rows, cause SPECULATION_AS_ASSERTION, PROBABLE, requested_change CHECK.**
The paper is "The CUL1 C-terminal sequence and ROC1 are required for efficient nuclear accumulation, NEDD8
modification, and ubiquitin ligase activity of **CUL1**". The cached record contains **no occurrence of
CUL4 or cullin-4**; its only reach beyond CUL1 is the closing speculation that the pathway "may be commonly
utilized for the assembly of other cullin ligases". Three CUL4A IDA rows cite it: nucleus (is_active_in),
ubiquitin protein ligase binding, and positive regulation of protein catabolic process. All three claims
are independently supported for CUL4A (PMID:10585395, PMID:16964240, PMID:20870715), so the rows are kept
and the defect asks for the citation to be checked rather than the rows deleted. Only the abstract is
cached, hence PROBABLE rather than CONFIRMED.

**PMID:8681378 — two rows, cause SCOPE_OVER_REACH, PROBABLE, requested_change CHECK.**
"cul-1 is required for cell cycle exit in *C. elegans* and identifies a novel gene family." Two PINC TAS
rows for human CUL4A rest on it: GO:0000082 G1/S transition and GO:0097193 intrinsic apoptotic signaling.
The abstract describes *cul-1* null mutants in the nematode; the paper's human content is that the family
"has at least … six [members] in humans". Both rows are left **UNDECIDED** — the G1/S claim is probably
recoverable through CRL4(AMBRA1) cyclin D degradation (UniProt curates it from other work), and the
apoptosis claim has no human CRL4 support in this set.

## Calls worth flagging

- **GO:0061630 → GO:0160072 (MODIFY).** The one experimental ubiquitin-protein-ligase-activity row
  (PMID:20870715) was changed to the scaffold term. QuickGO confirms GO:0160072 is **not** a descendant of
  GO:0061630 (it sits outside that branch), so TOO_GENERAL was not available: they are alternatives. This is
  a lateral correction on an IDA row, which the 2026-11-14 ruling permits (that ruling bars MODIFY on
  IEA/IBA/ISS transfers only).
- **36 Reactome nucleoplasm rows accepted as a group.** Unlike the CD274 ER/Golgi Reactome rows, these are
  not transit annotations: every CRL4 reaction Reactome curates happens on chromatin in the nucleoplasm.
  Nucleus is accepted too, on the is_active_in rows; the pair generates no consistency warning because the
  ancestor rule fires only for negated rows.
- **GO:0080008 (Cul4-RING) marked TOO_GENERAL on four IDA rows** because GO:0031464 (Cul4A-RING) is a
  descendant and is accepted on 20 rows. The parent is the honest term when an experiment cannot separate
  CUL4A from CUL4B, which is common here — several PMID:16949367 interaction rows name CUL4B alongside
  CUL4A.
- **GO:0005737 cytoplasm kept as non-core, not TOO_GENERAL**, because no descendant of cytoplasm is
  asserted anywhere in this set (the nucleoplasm rows are in the nucleus branch), which is the condition
  the validator checks.
- **PMID:33869224** is a *review* and never names CUL4A; its ten CRL4 mentions summarise Cho et al. 2020
  (Drosophila Cul4/DCAF12 degrading Yki/Yap/Taz). The row it supports is kept as non-core with that
  provenance stated, not filed as a defect — the finding is real, just second-hand and in another species.
- **PMID:31452512** (NK-surveillance screen) is the sole basis of GO:0032814 regulation of natural killer
  cell activation. Kept as a screen-level association and relied on for nothing.
- **51 bare GO:0005515 rows removed** in 25 grouped calls. Partners resolved via UniProt REST: DDB1, DDB2,
  CAND1, UBXN7, VCP, HSP90AB1, ATXN1, WDTC1, DCUN1D1/2/3/5, COMMD1/3/4/5/6/8, and the PMID:16949367 DCAF
  panel (ERCC8, CUL4B, DCAF1, DCAF5, DCAF6, DCAF8, DCAF11, DCAF15, DCAF16, DCAF17, DDA1, DET1, DTL).
  Everything they encode is carried by the complex, scaffold and ligase-binding rows.

## Not checkable here

- PANTHER tree data is unreachable and `just phylo` fails, so the 8 IBA rows were not checked against the
  family tree; none is overruled and each reason says so.
- reactome.org is unreachable, so the 36 Reactome reactions could not be read; their titles are placeholders
  built from the stable identifiers and their reference_reviews are UNVERIFIED (the BTRC precedent).
- Full text is cached for 30 of 61 PMIDs; the rest were reviewed from abstracts, stated per reference.
  PMID:34595758 could not be fetched from PMC (HTTP 429) and is abstract-only.
- No CUL4A/CUL4B separation-of-function evidence exists in this set for most rows; this is the first
  suggested question.
