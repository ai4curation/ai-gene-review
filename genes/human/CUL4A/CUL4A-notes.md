# CUL4A review notes

171 rows, the largest gene in this batch. The organising judgement is that CUL4A is a **shared scaffold**:
DDB1 at one end, RBX1 at the other, and one of ~30 interchangeable DCAF substrate receptors in between. Any
process credited to "CRL4" belongs to a particular DCAF-defined complex, not to the scaffold, so the
substrate-specific process rows are kept as non-core with that stated, while the scaffold, complex,
ubiquitination and catabolism rows are core.

## Source defects filed (4, all WRONG_REFERENCE)

**PMID:11027288 — two rows, cause SPECULATION_AS_ASSERTION, PROBABLE, requested_change CHECK.**
The paper is "The CUL1 C-terminal sequence and ROC1 are required for efficient nuclear accumulation, NEDD8
modification, and ubiquitin ligase activity of **CUL1**". Its full text is cached and was read. Every ROC1
binding, neddylation and ligase experiment uses CUL1. The one CUL4A experiment is a localization assay on
**mouse** CUL4A (mCUL4A L739A/I740A): wild-type mCUL4A is predominantly nuclear and the C-terminal mutant
accumulates there less (data not shown). Three CUL4A IDA rows cite the paper. The nucleus (is_active_in) row
is supported by that experiment, with a species caveat, so it carries no defect (an earlier draft filed one
on the wrong premise that only the abstract was cached). The ubiquitin protein ligase binding and positive
regulation of protein catabolic process rows have no CUL4A experiment behind them; their reach beyond CUL1 is
a cited background remark that ROC1/ROC2 bind all cullins and the closing speculation that the pathway "may
be commonly utilized for the assembly of other cullin ligases". Both claims are independently supported for
CUL4A (PMID:16964240, PMID:20870715), so the rows are kept and the defects ask for the citation to be checked.
PROBABLE rather than CONFIRMED because the data-not-shown panels could not be inspected.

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
- The 36 Reactome reactions are in the repository's Reactome cache, which gives event summaries only, with no
  compartment or participant data. 17 of them name CUL4, CRL4, DDB1 or DDB2. Their titles are the repository's
  placeholders, and their reference_reviews stay UNVERIFIED because the cache cannot confirm the location.
- The repository cache holds full text for 22 of 61 PMIDs; the others rest on abstracts, stated per
  reference. (An earlier draft labelled three full-text papers abstract-only and nine abstract-only
  papers full text; the per-reference labels now match each file's full_text_available.)
- No CUL4A/CUL4B separation-of-function evidence exists in this set for most rows; this is the first
  suggested question.
